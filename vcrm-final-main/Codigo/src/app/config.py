from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple, Union

from dotenv import load_dotenv
from pydantic import BaseModel, Field, ValidationError


class CameraConfig(BaseModel):
    """Configuration for input video sources."""

    source: str = Field(
        "0",
        description="OpenCV-compatible source (device index, file path, or URL).",
    )
    reconnect_attempts: int = Field(
        3, ge=0, description="Number of times to attempt reconnection before failing."
    )
    reconnect_backoff: float = Field(
        2.0, ge=0.0, description="Seconds to wait between reconnection attempts."
    )
    width: Optional[int] = Field(None, description="Optional force width for frames.")
    height: Optional[int] = Field(None, description="Optional force height for frames.")
    fps: Optional[float] = Field(None, description="Target capture FPS.")


class DetectionConfig(BaseModel):
    """YOLO detection parameters."""

    weights_path: Path = Field(
        Path("models/fire_smoke_dfire.pt"), description="Path to YOLOv8 weights."
    )
    confidence: float = Field(0.4, ge=0.0, le=1.0)
    iou: float = Field(0.5, ge=0.0, le=1.0)
    classes: Optional[List[int]] = Field(
        default=None, description="Optional subset of class IDs to evaluate."
    )
    min_area: int = Field(
        2000, ge=0, description="Minimum bounding-box area to consider as valid pixels."
    )
    persistence: int = Field(
        3,
        ge=1,
        description="Number of consecutive frames required to confirm an event.",
    )


class AlertConfig(BaseModel):
    """Alerting configuration."""

    enabled: bool = True
    telegram_bot_token: Optional[str] = None
    telegram_chat_id: Optional[str] = None
    cooldown_seconds: int = Field(30, ge=0)
    persist_events: bool = True
    event_dir: Path = Field(Path("events"), description="Folder to store alert media.")


class StorageConfig(BaseModel):
    """Where to store auxiliary data like logs."""

    log_dir: Path = Field(Path("logs"), description="Directory to place log files.")
    retain_days: int = Field(7, ge=1, description="How long to keep logs on disk.")


class AppConfig(BaseModel):
    """Root configuration object."""

    camera: CameraConfig = CameraConfig()
    detection: DetectionConfig = DetectionConfig()
    alerts: AlertConfig = AlertConfig()
    storage: StorageConfig = StorageConfig()


@dataclass(frozen=True)
class ConfigResult:
    """Wrapper returned by load_config with metadata."""

    config: AppConfig
    source: Path


def load_config(env_path: Union[str, Path] = ".env") -> ConfigResult:
    """
    Load configuration from environment variables defined in `.env`.

    Raises:
        RuntimeError: If configuration validation fails.
    """

    env_file = Path(env_path)
    if env_file.exists():
        load_dotenv(env_file)

    raw_data = _build_data_dict()
    try:
        config = AppConfig.model_validate(raw_data)
    except ValidationError as exc:
        raise RuntimeError(f"Invalid configuration: {exc}") from exc

    return ConfigResult(config=config, source=env_file)


def _build_data_dict() -> Dict[str, Any]:
    """Construct nested dictionaries from environment variables."""

    env = os.environ

    def pick(prefix: str, schema: Dict[str, Tuple[str, Callable]]) -> Dict[str, Any]:
        data: Dict[str, Any] = {}
        for field, (env_name, caster) in schema.items():
            value = env.get(env_name)
            if value in (None, ""):
                continue
            try:
                data[field] = caster(value)
            except ValueError as exc:
                raise RuntimeError(f"Invalid value for {env_name}: {value}") from exc
        return data

    camera = pick(
        "CAMERA",
        {
            "source": ("CAMERA_SOURCE", str),
            "width": ("CAMERA_WIDTH", int),
            "height": ("CAMERA_HEIGHT", int),
            "fps": ("CAMERA_FPS", float),
            "reconnect_attempts": ("CAMERA_RECONNECT_ATTEMPTS", int),
            "reconnect_backoff": ("CAMERA_RECONNECT_BACKOFF", float),
        },
    )

    detection = pick(
        "DETECTION",
        {
            "weights_path": ("DETECTION_WEIGHTS_PATH", Path),
            "confidence": ("DETECTION_CONFIDENCE", float),
            "iou": ("DETECTION_IOU", float),
            "min_area": ("DETECTION_MIN_AREA", int),
            "persistence": ("DETECTION_PERSISTENCE", int),
        },
    )

    alerts = pick(
        "ALERTS",
        {
            "enabled": ("ALERTS_ENABLED", _to_bool),
            "telegram_bot_token": ("TELEGRAM_BOT_TOKEN", str),
            "telegram_chat_id": ("TELEGRAM_CHAT_ID", str),
            "cooldown_seconds": ("ALERTS_COOLDOWN_SECONDS", int),
            "persist_events": ("ALERTS_PERSIST_EVENTS", _to_bool),
            "event_dir": ("ALERTS_EVENT_DIR", Path),
        },
    )

    storage = pick(
        "STORAGE",
        {
            "log_dir": ("STORAGE_LOG_DIR", Path),
            "retain_days": ("STORAGE_RETAIN_DAYS", int),
        },
    )

    data: Dict[str, Any] = {}
    if camera:
        data["camera"] = camera
    if detection:
        data["detection"] = detection
    if alerts:
        data["alerts"] = alerts
    if storage:
        data["storage"] = storage
    return data


def _to_bool(value: str) -> bool:
    if value.lower() in {"1", "true", "yes", "on"}:
        return True
    if value.lower() in {"0", "false", "no", "off"}:
        return False
    raise ValueError(f"Cannot cast '{value}' to bool")

