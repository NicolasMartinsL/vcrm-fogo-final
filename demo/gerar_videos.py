"""Gera os vídeos (sem áudio) usados na gravação da demonstração.

- abertura.mp4 e resultados.mp4: slides da apresentação com transição suave;
- video_dataset_teste.mp4: imagens do conjunto de TESTE do D-Fire em sequência,
  para o aplicativo processar como se fosse um vídeo.

Uso (na raiz do trabalho):
    .venv/Scripts/python demo/gerar_videos.py
"""
from __future__ import annotations

import random
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "demo"
SLIDES = DEMO / "slides"
TEST = ROOT / "datasets" / "unified" / "B_dfire"
FPS = 30


def read(path: Path) -> np.ndarray:
    return cv2.imdecode(np.fromfile(str(path), dtype=np.uint8), cv2.IMREAD_COLOR)


def fit(img: np.ndarray, w: int, h: int) -> np.ndarray:
    """Redimensiona mantendo a proporção, com bordas pretas."""
    s = min(w / img.shape[1], h / img.shape[0])
    r = cv2.resize(img, (round(img.shape[1] * s), round(img.shape[0] * s)))
    out = np.zeros((h, w, 3), np.uint8)
    y, x = (h - r.shape[0]) // 2, (w - r.shape[1]) // 2
    out[y:y + r.shape[0], x:x + r.shape[1]] = r
    return out


def writer(name: str, w: int, h: int) -> cv2.VideoWriter:
    out = cv2.VideoWriter(str(DEMO / name), cv2.VideoWriter_fourcc(*"mp4v"), FPS, (w, h))
    if not out.isOpened():
        raise SystemExit(f"não foi possível criar {name}")
    return out


def slides_video(name: str, items: list[tuple[int, float]]) -> None:
    """items = [(número do slide, segundos na tela)]."""
    out = writer(name, 1920, 1080)
    previous = np.zeros((1080, 1920, 3), np.uint8)
    fade = FPS // 2
    for number, seconds in items:
        img = fit(read(SLIDES / f"slide_{number:02d}.png"), 1920, 1080)
        for i in range(fade):
            a = (i + 1) / fade
            out.write(cv2.addWeighted(img, a, previous, 1 - a, 0))
        for _ in range(int(seconds * FPS)):
            out.write(img)
        previous = img
    out.release()
    print(name, f"{sum(s + 0.5 for _, s in items):.0f}s")


def conclusions_slide(number: int = 11) -> None:
    """Slide final (não existe na apresentação), nas mesmas cores dos demais."""
    base = Image.open(SLIDES / "slide_07.png").convert("RGB")
    img = Image.new("RGB", (1920, 1080), base.getpixel((8, 8)))
    draw = ImageDraw.Draw(img)

    def font(name: str, size: int):
        return ImageFont.truetype(f"C:/Windows/Fonts/{name}.ttf", size)

    yellow, white, grey = (249, 237, 70), (255, 255, 255), (200, 196, 220)
    draw.text((96, 90), "CONCLUSÕES", font=font("consola", 28), fill=yellow)
    draw.text((96, 135), "O ambiente de treino define onde o modelo funciona",
              font=font("segoeuib", 56), fill=yellow)
    sections = [
        ("O que os resultados mostram", [
            "No próprio dataset: mAP@50 de 0,78 a 0,88. Fora dele: no máximo 0,31.",
            "O D-Fire, maior e mais variado, foi o que melhor generalizou.",
        ]),
        ("Limitações", [
            "48% a 67% das imagens de teste têm outra quase idêntica no treino.",
            "O teste do fire-wrpgm tem só 55 imagens; uma execução por modelo.",
            "Câmera USB ou IP ao vivo não foi testada.",
        ]),
        ("Próximos passos", [
            "Treinar com os três datasets juntos e ajustar com imagens da câmera real.",
            "Medir a taxa de falsos alarmes em vídeos sem fogo.",
        ]),
    ]
    y = 270
    for title, items in sections:
        draw.text((96, y), title, font=font("segoeuib", 38), fill=white)
        y += 66
        for item in items:
            draw.text((120, y), "•  " + item, font=font("segoeui", 32), fill=grey)
            y += 52
        y += 34
    img.save(SLIDES / f"slide_{number:02d}.png")


def dataset_video(name: str, count: int = 12, seconds: float = 2.5) -> None:
    """Sorteio com semente fixa entre as imagens de teste que têm fogo ou fumaça.

    A escolha não olha o resultado do modelo, para a demonstração não mostrar
    apenas os acertos.
    """
    labelled = sorted(
        p for p in (TEST / "images" / "test").iterdir()
        if (TEST / "labels" / "test" / f"{p.stem}.txt").read_text().strip()
    )
    chosen = random.Random(0).sample(labelled, count)
    out = writer(name, 1280, 720)
    for path in chosen:
        frame = fit(read(path), 1280, 720)
        for _ in range(int(seconds * FPS)):
            out.write(frame)
    out.release()
    print(name, f"{count * seconds:.0f}s", [p.name for p in chosen])


if __name__ == "__main__":
    conclusions_slide()
    slides_video("abertura.mp4",
                 [(1, 4), (2, 7), (3, 6), (4, 8), (5, 7), (6, 6), (10, 10)])
    slides_video("resultados.mp4", [(7, 10), (8, 8), (9, 7), (11, 14)])
    dataset_video("video_dataset_teste.mp4")
