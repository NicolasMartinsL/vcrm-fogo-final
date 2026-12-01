from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

import numpy as np


@dataclass
class DetectionEvent:
    """Represents a confirmed fire/smoke detection."""

    label: str
    confidence: float
    bbox: Tuple[int, int, int, int]
    frame: np.ndarray
    timestamp: datetime
    area: int
    metadata: Dict[str, Any]
    snapshot_path: Optional[Path] = None

