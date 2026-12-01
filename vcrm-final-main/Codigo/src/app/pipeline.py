from __future__ import annotations

from datetime import datetime
from typing import Callable, Generator, Iterable, Optional

import cv2
import numpy as np
from loguru import logger

from .config import AppConfig
from .detector import DetectionTracker, RawDetection, YOLODetector
from .types import DetectionEvent
from .video_source import VideoSource


class DetectionPipeline:
    """High-level orchestrator that converts frames into DetectionEvents."""

    def __init__(
        self,
        config: AppConfig,
        video_source: VideoSource,
        detector: YOLODetector,
        on_frame: Optional[Callable[[np.ndarray, list], bool]] = None,
    ) -> None:
        self.config = config
        self.video_source = video_source
        self.detector = detector
        self.on_frame = on_frame
        self.tracker = DetectionTracker(config.detection.persistence)

    def stream_events(self) -> Generator[DetectionEvent, None, None]:
        """Yield confirmed detection events indefinitely."""

        with self.video_source as source:
            for frame in source.iter_frames():
                detections = self.detector.infer(frame.data)
                confirmed = self.tracker.update(detections)
                # Visualização opcional; retornar False encerra o monitoramento.
                if self.on_frame and not self.on_frame(frame.data, detections):
                    return
                if not confirmed:
                    continue

                for det in confirmed:
                    event = DetectionEvent(
                        label=det.label,
                        confidence=det.confidence,
                        bbox=det.bbox,
                        frame=frame.data.copy(),
                        timestamp=datetime.fromtimestamp(frame.timestamp),
                        area=det.area,
                        metadata={
                            "source": self.config.camera.source,
                            "confidence": det.confidence,
                        },
                    )
                    logger.info(
                        "Confirmed detection {} conf {:.2f} area {}",
                        det.label,
                        det.confidence,
                        det.area,
                    )
                    yield event

