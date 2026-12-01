"""Caminhos e constantes compartilhados pelos scripts de experimento."""
from __future__ import annotations

import os
from pathlib import Path

# Raiz do trabalho (pasta que contém datasets/ e runs/). Pode ser trocada
# definindo a variável de ambiente FIRE_EXP_ROOT.
ROOT = Path(os.environ.get("FIRE_EXP_ROOT", Path(__file__).resolve().parents[3]))

RAW_DIR = ROOT / "datasets" / "raw"
UNIFIED_DIR = ROOT / "datasets" / "unified"
RUNS_DIR = ROOT / "runs"
RESULTS_DIR = ROOT / "resultados"

# Esquema de classes único usado em todos os experimentos.
CLASS_NAMES = {0: "fire", 1: "smoke"}

# chave -> (pasta em datasets/unified, nome legível)
DATASETS = {
    "A": ("A_fire-wrpgm", "fire-wrpgm"),
    "B": ("B_dfire", "D-Fire"),
    "C": ("C_indoor-fire-smoke", "Indoor Fire Smoke"),
}


def data_yaml(key: str) -> Path:
    return UNIFIED_DIR / DATASETS[key][0] / "data.yaml"


def weights_path(key: str) -> Path:
    return RUNS_DIR / "train" / f"train_{key}" / "weights" / "best.pt"
