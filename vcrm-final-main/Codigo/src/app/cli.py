from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any, Dict


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Fire & Smoke Monitor powered by YOLOv8",
    )
    parser.add_argument(
        "--env",
        default=".env",
        help="Arquivo .env com configurações (default: .env)",
    )
    parser.add_argument(
        "--source",
        help="Sobrescreve CAMERA_SOURCE (índice USB, caminho ou URL)",
    )
    parser.add_argument(
        "--weights",
        help="Sobrescreve DETECTION_WEIGHTS_PATH",
    )
    parser.add_argument(
        "--min-area",
        type=int,
        help="Sobrescreve DETECTION_MIN_AREA",
    )
    parser.add_argument(
        "--confidence",
        type=float,
        help="Sobrescreve DETECTION_CONFIDENCE",
    )
    parser.add_argument(
        "--cooldown",
        type=int,
        help="Sobrescreve ALERTS_COOLDOWN_SECONDS",
    )
    parser.add_argument(
        "--show",
        action="store_true",
        help="Abre uma janela com o vídeo e as detecções (Q ou Esc para sair)",
    )
    parser.add_argument(
        "--no-telegram",
        action="store_true",
        help="Não envia mensagens ao Telegram (só registra os eventos)",
    )
    return parser


def parse_cli_overrides(args: argparse.Namespace) -> Dict[str, Any]:
    """Translate CLI args into nested config overrides."""

    overrides: Dict[str, Any] = {}
    if args.source:
        overrides.setdefault("camera", {})["source"] = args.source
    if args.weights:
        overrides.setdefault("detection", {})["weights_path"] = Path(args.weights)
    if args.min_area is not None:
        overrides.setdefault("detection", {})["min_area"] = args.min_area
    if args.confidence is not None:
        overrides.setdefault("detection", {})["confidence"] = args.confidence
    if args.cooldown is not None:
        overrides.setdefault("alerts", {})["cooldown_seconds"] = args.cooldown
    if args.no_telegram:
        overrides.setdefault("alerts", {})["telegram_bot_token"] = None
    return overrides

