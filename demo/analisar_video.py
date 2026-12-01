"""Roda o detector do aplicativo em um vídeo e salva a versão anotada.

Usa o mesmo modelo e os mesmos filtros (confiança, área mínima e persistência)
configurados no .env. Não envia alertas.

Uso (na raiz do trabalho):
    .venv/Scripts/python demo/analisar_video.py "caminho/do/video.mp4" [pesos.pt]

O segundo argumento troca o modelo (ex.: runs/train/train_C/weights/best.pt) e
acrescenta o nome do treino aos arquivos de saída.
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "vcrm-final-main" / "Codigo"
sys.path.insert(0, str(APP))

from src.app.annotator import draw_detections  # noqa: E402
from src.app.config import load_config  # noqa: E402
from src.app.detector import DetectionTracker, YOLODetector  # noqa: E402


def main(source: Path, weights: Path | None = None) -> None:
    config = load_config(APP / ".env").config.detection
    config.weights_path = weights or APP / config.weights_path
    suffix = f"_{weights.resolve().parents[1].name}" if weights else ""
    detector, tracker = YOLODetector(config), DetectionTracker(config.persistence)

    cap = cv2.VideoCapture(str(source))
    if not cap.isOpened():
        raise SystemExit(f"não foi possível abrir {source}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    out_dir = ROOT / "demo" / "video_externo"
    out_dir.mkdir(exist_ok=True)
    writer = None
    frames = 0
    seen, confirmed_frames = Counter(), Counter()
    best: dict[str, tuple[float, int, np.ndarray]] = {}
    samples = []
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    while True:
        ok, frame = cap.read()
        if not ok:
            break
        detections = detector.infer(frame)
        confirmed = tracker.update(detections)
        view = draw_detections(frame, detections)
        if writer is None:
            h, w = view.shape[:2]
            writer = cv2.VideoWriter(str(out_dir / f"resultado{suffix}.mp4"),
                                     cv2.VideoWriter_fourcc(*"mp4v"), fps, (w, h))
        writer.write(view)
        for label in {d.label for d in detections}:
            seen[label] += 1
        for label in {d.label for d in confirmed}:
            confirmed_frames[label] += 1
        for d in detections:
            if d.label not in best or d.confidence > best[d.label][0]:
                best[d.label] = (d.confidence, frames, view)
        if total and frames % max(1, total // 9) == 0 and len(samples) < 9:
            samples.append(view)
        frames += 1

    cap.release()
    if writer is None:
        raise SystemExit("o vídeo não tem quadros legíveis")
    writer.release()

    print(f"vídeo: {w}x{h}, {fps:.1f} fps, {frames} quadros ({frames / fps:.1f} s)")
    for label in sorted(seen):
        conf, index, _ = best[label]
        print(f"{label}: detectado em {seen[label]} quadros, confirmado em "
              f"{confirmed_frames[label]}, confiança máxima {conf:.2f} (t={index / fps:.1f} s)")
    if not seen:
        print("nenhuma detecção")

    thumbs = [cv2.resize(s, (round(s.shape[1] * 480 / s.shape[0]), 480)) for s in samples]
    while len(thumbs) % 3:
        thumbs.append(np.zeros_like(thumbs[0]))
    sheet = np.vstack([np.hstack(thumbs[i:i + 3]) for i in range(0, len(thumbs), 3)])
    cv2.imwrite(str(out_dir / f"amostras{suffix}.jpg"), sheet)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]) if len(sys.argv) > 2 else None)
