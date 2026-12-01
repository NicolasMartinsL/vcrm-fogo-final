from __future__ import annotations

from pathlib import Path

from loguru import logger


def configure_logging(log_dir: Path, retain_days: int = 7) -> None:
    """Configure Loguru sinks for console and rotating file logs."""

    log_dir.mkdir(parents=True, exist_ok=True)
    logger.remove()  # remove default logger
    logger.add(
        sink=lambda msg: print(msg, end=""),
        level="INFO",
        colorize=True,
        enqueue=True,
    )
    logger.add(
        log_dir / "app.log",
        rotation="10 MB",
        retention=f"{retain_days} days",
        enqueue=True,
        level="INFO",
        encoding="utf-8",
    )

