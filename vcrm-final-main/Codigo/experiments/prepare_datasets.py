"""Converte os datasets brutos para um formato YOLO único (0=fire, 1=smoke).

As imagens não são copiadas: são criados hardlinks (sem gastar disco). Só os
arquivos de rótulo são reescritos, com as classes remapeadas.

Uso:
    python experiments/prepare_datasets.py            # todos os disponíveis
    python experiments/prepare_datasets.py A B        # apenas alguns
"""
from __future__ import annotations

import argparse
import os
import random
import shutil
from collections import Counter
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

import cv2
import numpy as np
import yaml

from common import CLASS_NAMES, DATASETS, RAW_DIR, UNIFIED_DIR

IMG_EXTS = {".jpg", ".jpeg", ".png", ".bmp"}
VAL_FRACTION_DFIRE = 0.10
SEED = 0
# Distância de Hamming máxima entre dHashes para considerar duas imagens iguais.
DUPLICATE_MAX_BITS = 4

# (imagem, rótulo) por split
Pairs = List[Tuple[Path, Path]]


def list_pairs(img_dir: Path, lbl_dir: Path) -> Pairs:
    pairs = []
    for img in sorted(img_dir.iterdir()):
        if img.suffix.lower() in IMG_EXTS:
            pairs.append((img, lbl_dir / f"{img.stem}.txt"))
    return pairs


def source_a() -> Tuple[Dict[str, Pairs], Dict[int, int]]:
    """fire-wrpgm (Roboflow v8), como distribuído no repositório de referência.

    Classes originais: 0=Fire, 1=default, 2=smoke. "default" é uma caixa que
    cobre o quadro inteiro em imagens SEM fogo/fumaça; ela é descartada e a
    imagem vira exemplo negativo (fundo).
    """
    base = RAW_DIR / "A_ref_repo" / "datasets" / "fire-8"
    splits = {
        out: list_pairs(base / src / "images", base / src / "labels")
        for out, src in (("train", "train"), ("val", "valid"), ("test", "test"))
    }
    return splits, {0: 0, 2: 1}


def source_b() -> Tuple[Dict[str, Pairs], Dict[int, int]]:
    """D-Fire. Classes originais: 0=smoke, 1=fire.

    O dataset oficial traz apenas train/test; a validação é separada de forma
    determinística (10% do treino, semente fixa). O teste oficial é mantido.
    """
    base = RAW_DIR / "B_dfire"
    train = list_pairs(base / "train" / "images", base / "train" / "labels")
    random.Random(SEED).shuffle(train)
    n_val = int(len(train) * VAL_FRACTION_DFIRE)
    splits = {
        "train": sorted(train[n_val:]),
        "val": sorted(train[:n_val]),
        "test": list_pairs(base / "test" / "images", base / "test" / "labels"),
    }
    return splits, {1: 0, 0: 1}


def source_c() -> Tuple[Dict[str, Pairs], Dict[int, int]]:
    """Indoor Fire Smoke Dataset (Zenodo, DOI 10.5281/zenodo.15826133).

    Substitui o IFS-DETR previsto na proposta, cujos links de download
    expiraram. Classes originais: 0=fire, 1=smoke (o data.yaml original traz
    apenas os nomes "0" e "1"; a ordem foi conferida visualmente).

    Cerca de 5% das imagens são os mesmos quadros de CCTV presentes no
    fire-wrpgm (dataset A). Elas são removidas de todos os splits para que os
    cenários A <-> C não avaliem em imagens vistas no treino.
    """
    base = RAW_DIR / "C_indoor"
    a_splits, _ = source_a()
    a_hashes = np.array([dhash(img) for pairs in a_splits.values() for img, _ in pairs])
    splits = {}
    for out, src in (("train", "train"), ("val", "valid"), ("test", "test")):
        pairs = list_pairs(base / src / "images", base / src / "labels")
        kept = [p for p in pairs if not is_near_duplicate(dhash(p[0]), a_hashes)]
        print(f"    {out}: {len(pairs) - len(kept)} imagens removidas por duplicarem o dataset A")
        splits[out] = kept
    return splits, {0: 0, 1: 1}


def dhash(path: Path) -> np.ndarray:
    """Difference hash de 64 bits (robusto a redimensionamento e recompressão)."""
    gray = cv2.imdecode(np.fromfile(str(path), dtype=np.uint8), cv2.IMREAD_GRAYSCALE)
    small = cv2.resize(gray, (9, 8), interpolation=cv2.INTER_AREA)
    return (small[:, 1:] > small[:, :-1]).flatten()


def is_near_duplicate(h: np.ndarray, reference: np.ndarray) -> bool:
    return bool(((reference != h).sum(axis=1) <= DUPLICATE_MAX_BITS).any())


SOURCES = {"A": source_a, "B": source_b, "C": source_c}
RAW_MARKERS = {
    "A": RAW_DIR / "A_ref_repo" / "datasets" / "fire-8",
    "B": RAW_DIR / "B_dfire",
    "C": RAW_DIR / "C_indoor",
}


def link_or_copy(src: Path, dst: Path) -> None:
    try:
        os.link(src, dst)
    except OSError:
        shutil.copy2(src, dst)


def remap_label(src: Path, mapping: Dict[int, int], counter: Counter) -> str:
    if not src.exists():
        return ""
    out = []
    for line in src.read_text().splitlines():
        parts = line.split()
        if len(parts) != 5:
            if parts:
                counter["linhas_invalidas"] += 1
            continue
        cls = int(float(parts[0]))
        if cls not in mapping:
            counter["caixas_descartadas"] += 1
            continue
        new = mapping[cls]
        counter[CLASS_NAMES[new]] += 1
        out.append(" ".join([str(new)] + parts[1:]))
    return "\n".join(out) + ("\n" if out else "")


def build(key: str) -> Optional[Path]:
    folder, pretty = DATASETS[key]
    if not RAW_MARKERS[key].exists():
        print(f"[{key}] {pretty}: dados brutos não encontrados em {RAW_MARKERS[key]} - pulando")
        return None

    splits, mapping = SOURCES[key]()
    out_root = UNIFIED_DIR / folder
    if out_root.exists():
        shutil.rmtree(out_root)

    print(f"[{key}] {pretty}  (mapa de classes {mapping})")
    for split, pairs in splits.items():
        img_out = out_root / "images" / split
        lbl_out = out_root / "labels" / split
        img_out.mkdir(parents=True)
        lbl_out.mkdir(parents=True)
        counter: Counter = Counter()
        background = 0
        for img, lbl in pairs:
            link_or_copy(img, img_out / img.name)
            text = remap_label(lbl, mapping, counter)
            if not text:
                background += 1
            (lbl_out / f"{img.stem}.txt").write_text(text)
        print(
            f"    {split:5s} imagens={len(pairs):6d}  fire={counter['fire']:6d}  "
            f"smoke={counter['smoke']:6d}  sem_objeto={background:5d}  "
            f"descartadas={counter['caixas_descartadas']}  invalidas={counter['linhas_invalidas']}"
        )

    yaml_path = out_root / "data.yaml"
    yaml_path.write_text(
        yaml.safe_dump(
            {
                "path": out_root.as_posix(),
                "train": "images/train",
                "val": "images/val",
                "test": "images/test",
                "names": CLASS_NAMES,
            },
            sort_keys=False,
        )
    )
    return yaml_path


def main(keys: Iterable[str]) -> None:
    for key in keys:
        build(key)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("datasets", nargs="*", metavar="DATASET", help="A, B e/ou C (padrão: todos)")
    selected = parser.parse_args().datasets or list(DATASETS)
    unknown = [k for k in selected if k not in DATASETS]
    if unknown:
        parser.error(f"dataset desconhecido: {unknown}")
    main(selected)
