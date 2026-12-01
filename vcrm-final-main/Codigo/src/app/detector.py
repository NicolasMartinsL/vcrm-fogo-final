from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

import numpy as np
from loguru import logger
from ultralytics import YOLO

from .config import DetectionConfig


@dataclass
class RawDetection:
    label: str
    confidence: float
    bbox: Tuple[int, int, int, int]  # x1, y1, x2, y2
    area: int

    @property
    def key(self) -> Tuple[str, int, int]:
        x1, y1, x2, y2 = self.bbox
        cx = int((x1 + x2) / 2)
        cy = int((y1 + y2) / 2)
        return (self.label, cx // 50, cy // 50)


class YOLODetector:
    """Thin wrapper around Ultralytics YOLOv8 for fire/smoke classes."""

    def __init__(self, config: DetectionConfig) -> None:
        self.config = config
        self.model = self._load_model(config.weights_path)

    @staticmethod
    def _load_model(weights_path: Path) -> YOLO:
        if not weights_path.exists():
            raise FileNotFoundError(
                f"YOLO weights not found at {weights_path}. "
                "Download a trained checkpoint and place it under models/."
            )

        logger.info("Loading YOLOv8 weights from {}", weights_path)
        return YOLO(weights_path)

    def infer(self, frame: np.ndarray) -> List[RawDetection]:
        """Run inference and return raw detections (only fire and smoke)."""

        results = self.model(
            frame,
            conf=self.config.confidence,
            iou=self.config.iou,
            classes=self.config.classes,
            verbose=False,
        )

        detections: List[RawDetection] = []
        # Classes válidas: apenas fogo e fumaça
        valid_labels = {"fire", "smoke", "flame", "fogo", "fumaça"}
        
        for result in results:
            boxes = result.boxes
            if boxes is None:
                continue

            for box in boxes:
                x1, y1, x2, y2 = box.xyxy[0].tolist()
                conf = float(box.conf.cpu().item())
                cls_idx = int(box.cls.cpu().item())
                label = result.names.get(cls_idx, f"class_{cls_idx}")
                
                # Filtrar apenas fogo e fumaça (case-insensitive)
                label_lower = label.lower()
                if not any(valid in label_lower for valid in valid_labels):
                    continue
                
                bbox = (int(x1), int(y1), int(x2), int(y2))
                area = (bbox[2] - bbox[0]) * (bbox[3] - bbox[1])
                if area < self.config.min_area:
                    continue
                detections.append(
                    RawDetection(
                        label=label,
                        confidence=conf,
                        bbox=bbox,
                        area=area,
                    )
                )

        return detections


class DetectionTracker:
    """Counts consecutive hits to reduce false positives."""

    def __init__(self, persistence: int) -> None:
        self.persistence = persistence
        self._counts: Dict[Tuple[str, int, int], int] = {}

    def update(self, detections: Iterable[RawDetection]) -> List[RawDetection]:
        confirmed: List[RawDetection] = []
        seen_keys: set[Tuple[str, int, int]] = set()

        for det in detections:
            key = det.key
            seen_keys.add(key)
            self._counts[key] = self._counts.get(key, 0) + 1
            if self._counts[key] >= self.persistence:
                confirmed.append(det)

        stale_keys = set(self._counts) - seen_keys
        for key in stale_keys:
            self._counts[key] -= 1
            if self._counts[key] <= 0:
                del self._counts[key]

        return confirmed

