"""Treina um YOLOv8 em um dos datasets (A, B ou C) com hiperparâmetros fixos.

Os mesmos hiperparâmetros são usados nos três treinamentos para que a única
variável entre os cenários seja o dataset de treino.

Uso:
    python experiments/train.py A
    python experiments/train.py B --epochs 50
"""
from __future__ import annotations

import argparse

from ultralytics import YOLO

from common import DATASETS, RUNS_DIR, data_yaml


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("dataset", choices=list(DATASETS))
    parser.add_argument("--model", default="yolov8s.pt", help="pesos iniciais (pré-treino COCO)")
    parser.add_argument("--epochs", type=int, default=50)
    parser.add_argument("--patience", type=int, default=10)
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--batch", type=int, default=16)
    # No Windows cada worker carrega as DLLs do CUDA; mais que 2 estoura a
    # memória virtual em máquinas com 16 GB (WinError 1455).
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--device", default="0")
    parser.add_argument("--resume", action="store_true", help="retoma um treino interrompido")
    args = parser.parse_args()

    name = f"train_{args.dataset}"
    if args.resume:
        last = RUNS_DIR / "train" / name / "weights" / "last.pt"
        YOLO(str(last)).train(resume=True)
        return

    yaml_path = data_yaml(args.dataset)
    if not yaml_path.exists():
        raise SystemExit(f"{yaml_path} não existe - rode prepare_datasets.py primeiro")

    YOLO(args.model).train(
        data=str(yaml_path),
        epochs=args.epochs,
        patience=args.patience,
        imgsz=args.imgsz,
        batch=args.batch,
        workers=args.workers,
        device=args.device,
        seed=0,
        project=str(RUNS_DIR / "train"),
        name=name,
        exist_ok=True,
    )


if __name__ == "__main__":
    main()
