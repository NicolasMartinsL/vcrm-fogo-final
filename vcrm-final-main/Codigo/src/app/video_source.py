from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Generator, Iterable, Optional, Union

import cv2
from loguru import logger


@dataclass
class Frame:
    """A single captured frame."""

    data: "cv2.Mat"
    timestamp: float


class VideoSourceError(RuntimeError):
    """Raised when the video source cannot be read."""


class VideoSource:
    """Abstraction over OpenCV capture with reconnection logic."""

    def __init__(
        self,
        source: str,
        width: Optional[int] = None,
        height: Optional[int] = None,
        fps: Optional[float] = None,
        reconnect_attempts: int = 3,
        reconnect_backoff: float = 2.0,
    ) -> None:
        self.source = source
        self.width = width
        self.height = height
        self.fps = fps
        self.reconnect_attempts = reconnect_attempts
        self.reconnect_backoff = reconnect_backoff
        self._capture: Optional[cv2.VideoCapture] = None

    def open(self) -> None:
        """Open the capture device or stream."""

        if self._capture:
            return

        source = self._parse_source()
        cap = None
        
        # Try different approaches for network streams
        if isinstance(source, str) and (source.startswith("rtsp://") or source.startswith("http://")):
            logger.info("Attempting to open network stream: {}", source)
            
            # Try with FFMPEG backend first (better for RTSP)
            if source.startswith("rtsp://"):
                cap = cv2.VideoCapture(source, cv2.CAP_FFMPEG)
                if not cap.isOpened():
                    logger.warning("FFMPEG backend failed, trying default backend")
                    cap = cv2.VideoCapture(source)
            else:
                # For HTTP streams, try default first
                cap = cv2.VideoCapture(source)
                if not cap.isOpened():
                    logger.warning("Default backend failed, trying FFMPEG backend")
                    cap = cv2.VideoCapture(source, cv2.CAP_FFMPEG)
            
            if cap and cap.isOpened():
                # Configure for network streams
                cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # Reduce latency
                # Try to set timeouts (may not work on all OpenCV versions)
                try:
                    cap.set(cv2.CAP_PROP_OPEN_TIMEOUT_MSEC, 10000)
                    cap.set(cv2.CAP_PROP_READ_TIMEOUT_MSEC, 10000)
                except AttributeError:
                    # Older OpenCV versions don't support these
                    pass
        else:
            # USB camera or file
            cap = cv2.VideoCapture(source)
        
        if not cap or not cap.isOpened():
            error_msg = (
                f"Unable to open source: {self.source}\n"
                f"Possible causes:\n"
                f"  - Incorrect URL (try http:// instead of rtsp:// or vice versa)\n"
                f"  - Camera not accessible on network (check IP: {source if isinstance(source, str) else 'N/A'})\n"
                f"  - Firewall blocking the connection\n"
                f"  - Camera requires authentication (add user:pass@ before IP)\n"
                f"  - Wrong port number"
            )
            raise VideoSourceError(error_msg)

        if self.width:
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        if self.height:
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        if self.fps:
            cap.set(cv2.CAP_PROP_FPS, self.fps)

        self._capture = cap
        logger.info("Video source {} opened successfully", self.source)

    def _parse_source(self) -> Union[int, str]:
        """Convert numeric strings to int device indices."""

        if self.source.isdigit():
            return int(self.source)
        return self.source

    def close(self) -> None:
        if self._capture:
            self._capture.release()
            logger.info("Video source {} released", self.source)
            self._capture = None

    def __enter__(self) -> "VideoSource":
        self.open()
        return self

    def __exit__(self, exc_type, exc, tb) -> None:  # type: ignore[override]
        self.close()

    def iter_frames(self) -> Generator[Frame, None, None]:
        """Yield frames continuously, handling reconnection if needed."""

        if not self._capture:
            self.open()

        attempts_left = self.reconnect_attempts
        assert self._capture  # guarded by open()

        while True:
            success, frame = self._capture.read()
            timestamp = time.time()
            if success and frame is not None:
                attempts_left = self.reconnect_attempts
                yield Frame(data=frame, timestamp=timestamp)
                continue

            logger.warning("Frame grab failed from {}. Attempts left {}", self.source, attempts_left)
            attempts_left -= 1
            if attempts_left < 0:
                raise VideoSourceError("Maximum reconnection attempts exceeded")

            self._reconnect(attempts_left)

    def _reconnect(self, attempts_left: int) -> None:
        """Try to reopen the capture after a failure."""

        self.close()
        backoff = (self.reconnect_attempts - attempts_left) * self.reconnect_backoff
        time.sleep(max(self.reconnect_backoff, backoff))
        logger.info("Reconnecting to video source {}", self.source)
        self.open()


def build_video_source(config: "CameraConfig") -> VideoSource:
    """Factory to build from CameraConfig (avoids circular import)."""

    from .config import CameraConfig

    if not isinstance(config, CameraConfig):
        raise TypeError("config must be CameraConfig")

    return VideoSource(
        source=str(config.source),
        width=config.width,
        height=config.height,
        fps=config.fps,
        reconnect_attempts=config.reconnect_attempts,
        reconnect_backoff=config.reconnect_backoff,
    )

