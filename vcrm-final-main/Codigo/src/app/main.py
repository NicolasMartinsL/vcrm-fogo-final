from __future__ import annotations

import argparse
from pathlib import Path
from typing import Dict, List, Optional

from loguru import logger

from .alerts import AlertManager
from .cli import build_parser, parse_cli_overrides
from .config import AppConfig, load_config
from .detector import YOLODetector
from .live_window import LiveWindow
from .logging_utils import configure_logging
from .pipeline import DetectionPipeline
from .video_source import build_video_source


def bootstrap(argv: Optional[List[str]] = None) -> None:
    """CLI entry point."""

    parser = build_parser()
    args = parser.parse_args(argv)

    conf_result = load_config(args.env)
    config = _apply_overrides(conf_result.config, parse_cli_overrides(args))

    configure_logging(config.storage.log_dir, config.storage.retain_days)
    logger.info("Config loaded from {}", conf_result.source)
    logger.info("Video source configured as {}", config.camera.source)

    video_source = build_video_source(config.camera)
    detector = YOLODetector(config.detection)
    window = LiveWindow(str(config.camera.source)) if args.show else None
    pipeline = DetectionPipeline(
        config, video_source, detector, on_frame=window.update if window else None
    )
    alert_manager = AlertManager(config.alerts)

    logger.info("Monitoring started. Press Ctrl+C to stop.")

    try:
        for event in pipeline.stream_events():
            alert_manager.handle_event(event)
    except KeyboardInterrupt:
        logger.info("Execution interrupted by user")
    finally:
        if window:
            window.close()


def _apply_overrides(config: AppConfig, overrides: Dict) -> AppConfig:
    if not overrides:
        return config
    # Mescla campo a campo: substituir a seção inteira por um dicionário
    # quebraria o acesso a config.camera.source, config.detection.* etc.
    data = config.model_dump()
    for section, values in overrides.items():
        data[section].update(values)
    return AppConfig.model_validate(data)


if __name__ == "__main__":
    bootstrap()

