"""Avaliação cruzada: cada modelo treinado (A, B, C) no conjunto de TESTE de cada dataset.

Para cada cenário X -> Y registra Precision, Recall, mAP@50, mAP@50-95,
AP por classe, tempo de inferência por imagem e a matriz de confusão.
Cenários cujo modelo ou dataset ainda não existe são pulados.

Saídas em resultados/:
    resultados.csv / resultados.md   tabela com os cenários avaliados
    matriz_<metrica>.png             mapas de calor treino x teste
    confusao/<X>_para_<Y>.csv|png    matriz de confusão de cada cenário

Uso:
    python experiments/evaluate_cross.py
"""
from __future__ import annotations

import argparse
import shutil

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from ultralytics import YOLO

from common import CLASS_NAMES, DATASETS, RESULTS_DIR, RUNS_DIR, data_yaml, weights_path

HEATMAPS = {
    "precision": "Precision",
    "recall": "Recall",
    "map50": "mAP@50",
    "map50_95": "mAP@50-95",
    "inferencia_ms": "Tempo de inferência (ms/imagem)",
}


def evaluate(train_key: str, test_key: str, imgsz: int, device: str) -> dict:
    name = f"{train_key}_para_{test_key}"
    model = YOLO(str(weights_path(train_key)))
    # batch=1 para que o tempo de inferência seja por imagem, como na aplicação.
    metrics = model.val(
        data=str(data_yaml(test_key)),
        split="test",
        imgsz=imgsz,
        batch=1,
        device=device,
        plots=True,
        project=str(RUNS_DIR / "eval"),
        name=name,
        exist_ok=True,
        verbose=False,
    )

    row = {
        "cenario": f"{train_key} -> {test_key}",
        "treino": DATASETS[train_key][1],
        "teste": DATASETS[test_key][1],
        "precision": float(metrics.box.mp),
        "recall": float(metrics.box.mr),
        "map50": float(metrics.box.map50),
        "map50_95": float(metrics.box.map),
        "inferencia_ms": float(metrics.speed["inference"]),
        "pre_ms": float(metrics.speed["preprocess"]),
        "pos_ms": float(metrics.speed["postprocess"]),
    }
    for cls_id, cls_name in CLASS_NAMES.items():
        row[f"ap50_{cls_name}"] = float("nan")
        row[f"ap50_95_{cls_name}"] = float("nan")
    for i, cls_id in enumerate(metrics.box.ap_class_index):
        cls_name = CLASS_NAMES[int(cls_id)]
        row[f"ap50_{cls_name}"] = float(metrics.box.ap50[i])
        row[f"ap50_95_{cls_name}"] = float(metrics.box.ap[i])

    conf_dir = RESULTS_DIR / "confusao"
    conf_dir.mkdir(parents=True, exist_ok=True)
    labels = list(CLASS_NAMES.values()) + ["background"]
    matrix = pd.DataFrame(
        np.asarray(metrics.confusion_matrix.matrix, dtype=int),
        index=[f"pred_{n}" for n in labels],
        columns=[f"real_{n}" for n in labels],
    )
    matrix.to_csv(conf_dir / f"{name}.csv")
    png = RUNS_DIR / "eval" / name / "confusion_matrix.png"
    if png.exists():
        shutil.copy2(png, conf_dir / f"{name}.png")
    return row


def save_heatmaps(df: pd.DataFrame) -> None:
    order = [DATASETS[k][1] for k in DATASETS]
    for column, title in HEATMAPS.items():
        table = df.pivot(index="treino", columns="teste", values=column)
        table = table.reindex(index=order, columns=order)
        plt.figure(figsize=(5.2, 4.2))
        sns.heatmap(
            table,
            annot=True,
            fmt=".2f" if column == "inferencia_ms" else ".3f",
            cmap="viridis",
            vmin=None if column == "inferencia_ms" else 0,
            vmax=None if column == "inferencia_ms" else 1,
            cbar=False,
            linewidths=1,
        )
        plt.title(title)
        plt.xlabel("Dataset de teste")
        plt.ylabel("Dataset de treino")
        plt.tight_layout()
        plt.savefig(RESULTS_DIR / f"matriz_{column}.png", dpi=160)
        plt.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--device", default="0")
    args = parser.parse_args()

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    rows = []
    for train_key in DATASETS:
        if not weights_path(train_key).exists():
            print(f"[pulado] modelo treinado em {train_key} não encontrado")
            continue
        for test_key in DATASETS:
            if not data_yaml(test_key).exists():
                print(f"[pulado] {train_key} -> {test_key}: dataset {test_key} não preparado")
                continue
            print(f"=== {train_key} -> {test_key} ===")
            rows.append(evaluate(train_key, test_key, args.imgsz, args.device))

    if not rows:
        raise SystemExit("Nenhum cenário avaliado.")

    df = pd.DataFrame(rows)
    df.to_csv(RESULTS_DIR / "resultados.csv", index=False)
    (RESULTS_DIR / "resultados.md").write_text(
        df.round(4).to_markdown(index=False), encoding="utf-8"
    )
    save_heatmaps(df)
    print(df.round(3).to_string(index=False))
    print(f"\nResultados salvos em {RESULTS_DIR}")


if __name__ == "__main__":
    main()
