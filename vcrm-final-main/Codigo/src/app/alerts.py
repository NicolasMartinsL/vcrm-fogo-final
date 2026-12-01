from __future__ import annotations

import asyncio
import json
import time
from datetime import datetime
from pathlib import Path
from typing import Optional

import cv2
from loguru import logger
from telegram import Bot

from .config import AlertConfig
from .types import DetectionEvent


class EventStorage:
    """Persist snapshots and metadata for confirmed alerts."""

    def __init__(self, directory: Path, persist: bool = True) -> None:
        self.directory = directory
        self.persist = persist
        if persist:
            self.directory.mkdir(parents=True, exist_ok=True)

    def save(self, event: DetectionEvent) -> Optional[Path]:
        if not self.persist:
            return None

        timestamp = event.timestamp.strftime("%Y%m%d_%H%M%S")
        slug = event.label.lower().replace(" ", "_")
        image_path = self.directory / f"{timestamp}_{slug}.jpg"
        meta_path = image_path.with_suffix(".json")

        frame = event.frame.copy()
        x1, y1, x2, y2 = event.bbox
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)
        label = f"{event.label}:{event.confidence:.2f}"
        cv2.putText(
            frame,
            label,
            (x1, max(20, y1 - 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 0, 255),
            2,
            cv2.LINE_AA,
        )

        success = cv2.imwrite(str(image_path), frame)
        if not success:
            logger.warning("Failed to store event snapshot at {}", image_path)
            return None

        meta = {
            "label": event.label,
            "confidence": event.confidence,
            "bbox": event.bbox,
            "timestamp": event.timestamp.isoformat(),
            "area": event.area,
            "metadata": event.metadata,
        }
        meta_path.write_text(json.dumps(meta, indent=2), encoding="utf-8")
        logger.info("Event stored at {}", image_path)
        return image_path


class TelegramNotifier:
    """Send alerts via Telegram Bot API."""

    def __init__(self, token: str, chat_id: str) -> None:
        self.bot = Bot(token)
        self.chat_id = str(chat_id)  # Garantir que é string

    def _get_camera_name(self, source: str) -> str:
        """Extrai nome amigável da câmera a partir da URL ou índice."""
        source_lower = source.lower()
        
        # URLs conhecidas
        if "droidcam" in source_lower or "4747" in source:
            return "DroidCam Video Feed"
        elif "ip webcam" in source_lower:
            return "IP Webcam"
        elif source.startswith("rtsp://"):
            return "Camera IP RTSP"
        elif source.startswith("http://"):
            # Tentar extrair da URL
            if ":" in source:
                return "Camera IP HTTP"
            return "Camera IP"
        elif source.isdigit():
            return f"Camera USB {source}"
        else:
            # Nome genérico baseado no source
            return source.split("/")[-1] if "/" in source else source

    def _format_label_pt(self, label: str) -> str:
        """Traduz label para português."""
        label_lower = label.lower()
        if "fire" in label_lower or "flame" in label_lower or "fogo" in label_lower:
            return "Fogo"
        elif "smoke" in label_lower or "fumaça" in label_lower or "fumaca" in label_lower:
            return "Fumaça"
        else:
            # Fallback: capitalizar primeira letra
            return label.capitalize()

    def send(self, event: DetectionEvent, snapshot_path: Optional[Path]) -> None:
        """Send alert synchronously using asyncio."""
        # Formatar data/hora no formato brasileiro
        hora = event.timestamp.strftime("%H:%M:%S")
        dia = event.timestamp.strftime("%d/%m/%Y")
        
        # Traduzir label
        label_pt = self._format_label_pt(event.label)
        
        # Obter nome da câmera
        camera_source = event.metadata.get("source", "Camera Desconhecida")
        camera_name = self._get_camera_name(camera_source)
        
        # Formatar mensagem no formato solicitado
        caption = (
            f"{label_pt} Detectado as {hora} dia {dia} "
            f"pela Camera {camera_name}"
        )
        
        try:
            # Tentar usar loop existente, senão criar novo
            try:
                loop = asyncio.get_event_loop()
                if loop.is_closed():
                    raise RuntimeError("Loop is closed")
            except RuntimeError:
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
            
            if snapshot_path and snapshot_path.exists():
                loop.run_until_complete(
                    self._send_photo_async(snapshot_path, caption)
                )
            else:
                loop.run_until_complete(
                    self._send_message_async(caption)
                )
        except Exception as exc:
            logger.error("Error sending Telegram message: {}", exc)
            logger.exception("Full traceback:")
            raise

    async def _send_photo_async(self, snapshot_path: Path, caption: str) -> None:
        """Async helper to send photo."""
        with snapshot_path.open("rb") as img:
            await self.bot.send_photo(chat_id=self.chat_id, photo=img, caption=caption)

    async def _send_message_async(self, text: str) -> None:
        """Async helper to send message."""
        await self.bot.send_message(chat_id=self.chat_id, text=text)


class AlertManager:
    """Handle filtering, cooldown, persistence, and notifications."""

    def __init__(self, config: AlertConfig) -> None:
        self.config = config
        self.storage = EventStorage(
            directory=config.event_dir, persist=config.persist_events
        )
        self.notifier: Optional[TelegramNotifier] = None
        if config.telegram_bot_token and config.telegram_chat_id:
            self.notifier = TelegramNotifier(
                config.telegram_bot_token, config.telegram_chat_id
            )
        self._last_alert_ts: float = 0.0

    def handle_event(self, event: DetectionEvent) -> bool:
        if not self.config.enabled:
            return False
        if not self._cooldown_elapsed():
            logger.debug("Skipping alert due to cooldown window")
            return False

        snapshot_path = self.storage.save(event)
        if snapshot_path:
            event.snapshot_path = snapshot_path

        if self.notifier:
            try:
                self.notifier.send(event, snapshot_path)
                logger.info("Telegram alert delivered")
            except Exception as exc:  # pragma: no cover
                logger.exception("Failed to send Telegram alert: {}", exc)
        else:
            logger.warning("Alert triggered but Telegram credentials are missing")

        self._last_alert_ts = time.time()
        return True

    def _cooldown_elapsed(self) -> bool:
        delta = time.time() - self._last_alert_ts
        return delta >= self.config.cooldown_seconds

