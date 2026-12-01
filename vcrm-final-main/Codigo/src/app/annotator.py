from __future__ import annotations

from pathlib import Path
from typing import Iterable

import cv2
import numpy as np

from .detector import RawDetection


def draw_detections(frame: np.ndarray, detections: Iterable[RawDetection]) -> np.ndarray:
    """Return a copy of frame with bounding boxes and labels."""

    annotated = frame.copy()
    for det in detections:
        x1, y1, x2, y2 = det.bbox
        color = (0, 140, 255) if "fire" in det.label.lower() else (255, 140, 0)
        cv2.rectangle(annotated, (x1, y1), (x2, y2), color, 2)
        label = f"{det.label}:{det.confidence:.2f}"
        cv2.putText(
            annotated,
            label,
            (x1, max(20, y1 - 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            color,
            2,
            cv2.LINE_AA,
        )
    return annotated

