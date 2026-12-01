"""Demonstração em sequência: vários vídeos na mesma janela, com alertas reais.

Usa o detector, os filtros e o gerenciador de alertas do aplicativo. Cada trecho
é tratado como uma câmera diferente, por isso o intervalo entre alertas recomeça
a cada trecho.

Uso (na raiz do trabalho):
    .venv/Scripts/python demo/sequencia.py                  # envia ao Telegram
    .venv/Scripts/python demo/sequencia.py --no-telegram    # só ensaio
    opções: --completo (slides antes e depois)  --salvar previa.mp4  --sem-janela

Teclas na janela: Q ou Esc encerra; N pula o trecho; Espaço continua depois da
pausa para mostrar o Telegram (modo --completo).
"""
from __future__ import annotations

import argparse
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

DEMO = Path(__file__).resolve().parent
APP = DEMO.parent / "vcrm-final-main" / "Codigo"
sys.path.insert(0, str(APP))

from src.app.alerts import AlertManager  # noqa: E402
from src.app.config import load_config  # noqa: E402
from src.app.detector import DetectionTracker, YOLODetector  # noqa: E402
from src.app.logging_utils import configure_logging  # noqa: E402
from src.app.types import DetectionEvent  # noqa: E402

W, H, TOP, BOTTOM = 1280, 720, 44, 30
TITLE = "Fire & Smoke Monitor - demonstracao"


@dataclass
class Segment:
    title: str
    camera: str          # nome que aparece na mensagem do Telegram
    video: Path
    seconds: float
    weights: str = "fire_smoke_dfire.pt"
    model: str = "D-Fire"
    credit: str = ""
    note: str = ""       # informação mostrada no cartão do trecho


SEGMENTS = [
    Segment("1. Vídeo com fogo", "Demonstracao fogo",
            APP / "data" / "samples" / "fire1.mp4", 10,
            credit="Vídeo de amostra do repositório (já contém uma caixa desenhada)",
            note="Filtros: confiança 0,4, área mínima e 3 quadros seguidos"),
    Segment("2. Vídeo com fumaça", "Demonstracao fumaca",
            DEMO / "externos" / "changsha" / "changsha_1080p.webm", 10,
            credit="Vídeo: Huangdan2060, CC BY 3.0, Wikimedia Commons",
            note="Vídeo do Wikimedia Commons: incêndio em armazém em Changsha"),
    Segment("3. Imagens de teste do D-Fire", "Demonstracao dataset",
            DEMO / "video_dataset_teste.mp4", 20,
            note="mAP@50 no teste do D-Fire: 0,78. Nos outros datasets: cerca de 0,30"),
    Segment("4. Vídeo próprio (ambiente interno)", "Demonstracao ambiente interno",
            DEMO / "video_externo" / "video_teste.mp4", 12,
            weights="fire_smoke_indoor.pt", model="Indoor Fire Smoke",
            note="Neste vídeo, o modelo do D-Fire não detectou a chama"),
]


def text(img, value, org, scale=0.7, color=(255, 255, 255)):
    cv2.putText(img, value, org, cv2.FONT_HERSHEY_SIMPLEX, scale, color, 1, cv2.LINE_AA)


def draw_text(img, items):
    """Escreve textos com acentos. items = [(texto, (x, y), tamanho, cor BGR, centralizar)]."""
    pil = Image.fromarray(img)
    draw = ImageDraw.Draw(pil)
    for value, (x, y), size, color, centered in items:
        font = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", size)
        if centered:
            x -= draw.textlength(value, font=font) / 2
        draw.text((x, y), value, font=font, fill=color)
    return np.array(pil)


def frame_background(segment):
    """Fundo com o cabeçalho e o rodapé do trecho."""
    canvas = np.full((H, W, 3), 25, np.uint8)
    return draw_text(canvas, [
        (f"{segment.title}   |   modelo: {segment.model}", (14, 8), 21, (255, 255, 255), False),
        (segment.credit, (14, H - 26), 15, (200, 200, 200), False),
    ])


def compose(background, frame, detections, status):
    """Quadro 1280x720 com cabeçalho, vídeo centralizado e caixas."""
    canvas = background.copy()
    area_h = H - TOP - BOTTOM
    s = min(W / frame.shape[1], area_h / frame.shape[0])
    view = cv2.resize(frame, (round(frame.shape[1] * s), round(frame.shape[0] * s)))
    x0, y0 = (W - view.shape[1]) // 2, TOP + (area_h - view.shape[0]) // 2
    canvas[y0:y0 + view.shape[0], x0:x0 + view.shape[1]] = view
    for d in detections:
        x1, y1, x2, y2 = (int(v * s) for v in d.bbox)
        color = (0, 140, 255) if "fire" in d.label.lower() else (255, 140, 0)
        cv2.rectangle(canvas, (x0 + x1, y0 + y1), (x0 + x2, y0 + y2), color, 3)
        label = f"{d.label} {d.confidence:.2f}"
        (tw, th), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)
        ly = max(y0 + y1, TOP + th + 8)
        cv2.rectangle(canvas, (x0 + x1, ly - th - 8), (x0 + x1 + tw + 8, ly), color, -1)
        cv2.putText(canvas, label, (x0 + x1 + 4, ly - 5), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (0, 0, 0), 2, cv2.LINE_AA)
    if status:
        text(canvas, status, (W - 270, 29), color=(120, 255, 160))
    return canvas


def title_card(segment):
    return message_card([
        (segment.title, 46, (80, 235, 250)),
        (f"Modelo: YOLOv8s treinado em {segment.model}", 28, (255, 255, 255)),
        (segment.note, 24, (200, 200, 200)),
    ])


def message_card(lines):
    card = np.full((H, W, 3), 25, np.uint8)
    items, y = [], 250
    for value, size, color in lines:
        items.append((value, (W // 2, y), size, color, True))
        y += size + 34
    return draw_text(card, items)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--no-telegram", action="store_true")
    parser.add_argument("--salvar", type=Path, help="grava o que aparece na janela")
    parser.add_argument("--sem-janela", action="store_true")
    parser.add_argument("--completo", action="store_true",
                        help="mostra abertura.mp4 antes e resultados.mp4 depois")
    args = parser.parse_args()
    output = args.salvar.resolve() if args.salvar else None

    missing = [str(s.video) for s in SEGMENTS if not s.video.exists()]
    if missing:
        raise SystemExit("vídeos não encontrados:\n" + "\n".join(missing))

    os.chdir(APP)  # eventos e caminhos relativos iguais aos do aplicativo
    config = load_config(".env").config
    configure_logging(config.storage.log_dir, config.storage.retain_days)
    if args.no_telegram:
        config.alerts.telegram_bot_token = None

    writer = (cv2.VideoWriter(str(output), cv2.VideoWriter_fourcc(*"mp4v"), 30, (W, H))
              if output else None)
    written = 0.0
    opened = False

    def play_slides(name: str) -> bool:
        """Toca um vídeo de slides. Retorna False se o usuário pedir para sair."""
        cap = cv2.VideoCapture(str(DEMO / name))
        fps = cap.get(cv2.CAP_PROP_FPS) or 30
        start, count = time.time(), 0
        while True:
            ok, frame = cap.read()
            if not ok:
                return True
            count += 1
            key = show(cv2.resize(frame, (W, H), interpolation=cv2.INTER_AREA), 1 / fps)
            if key in (27, ord("q")):
                return False
            if key == ord("n"):
                return True
            if not args.sem_janela:
                time.sleep(max(0.0, start + count / fps - time.time()))

    def show(canvas, duration) -> int:
        nonlocal written
        if writer:
            written += duration * 30
            while written >= 1:
                writer.write(canvas)
                written -= 1
        if args.sem_janela:
            return 0
        nonlocal opened
        if not opened:  # janela redimensionável, para poder maximizar
            cv2.namedWindow(TITLE, cv2.WINDOW_NORMAL | cv2.WINDOW_KEEPRATIO)
            cv2.resizeWindow(TITLE, W, H)
            opened = True
        cv2.imshow(TITLE, canvas)
        key = cv2.waitKey(1) & 0xFF
        if cv2.getWindowProperty(TITLE, cv2.WND_PROP_VISIBLE) < 1:
            return ord("q")
        return key

    detectors: dict[str, YOLODetector] = {}
    for segment in SEGMENTS:
        if segment.weights not in detectors:
            det_config = config.detection.model_copy(
                update={"weights_path": Path("models") / segment.weights})
            detector = YOLODetector(det_config)
            detector.infer(np.zeros((640, 640, 3), np.uint8))  # aquecimento
            detectors[segment.weights] = detector

    sender = ThreadPoolExecutor(max_workers=1)  # envio não congela o vídeo
    finished = True
    try:
        if args.completo:
            finished = play_slides("abertura.mp4")
        for segment in SEGMENTS if finished else []:
            card = title_card(segment)
            start = time.time()
            show(card, 2)
            while not args.sem_janela and time.time() - start < 2:
                cv2.waitKey(30)

            detector = detectors[segment.weights]
            background = frame_background(segment)
            tracker = DetectionTracker(config.detection.persistence)
            alerts = AlertManager(config.alerts)
            cap = cv2.VideoCapture(str(segment.video))
            fps = cap.get(cv2.CAP_PROP_FPS) or 30
            index, previous, pending = -1, 0.0, None
            counts: dict[str, int] = {}
            start = time.time()
            key = 0
            while True:
                # Com janela, acompanha o relógio (como uma câmera ao vivo).
                target = index + 1
                if not args.sem_janela:
                    target = max(target, int((time.time() - start) * fps))
                frame = None
                while index < target:
                    ok, frame = cap.read()
                    if not ok:
                        frame = None
                        break
                    index += 1
                if frame is None or index / fps >= segment.seconds:
                    break

                detections = detector.infer(frame)
                for det in tracker.update(detections):
                    counts[det.label] = counts.get(det.label, 0) + 1
                    if pending is None:
                        event = DetectionEvent(
                            label=det.label, confidence=det.confidence, bbox=det.bbox,
                            frame=frame.copy(), timestamp=datetime.now(), area=det.area,
                            metadata={"source": segment.camera, "confidence": det.confidence},
                        )
                        pending = sender.submit(alerts.handle_event, event)
                status = ""
                if pending is not None and pending.done():
                    status = "ALERTA REGISTRADO"
                now = index / fps
                key = show(compose(background, frame, detections, status), now - previous)
                previous = now
                if key in (27, ord("q"), ord("n")):
                    break
            cap.release()
            if pending is not None:
                pending.result()
            print(f"== {segment.title}: confirmações {counts or 'nenhuma'}", flush=True)
            if key in (27, ord("q")):
                finished = False
                break
        if args.completo and finished:
            pause = message_card([
                ("Alertas no Telegram", 46, (80, 235, 250)),
                ("Cada evento gera uma foto, um registro local e uma mensagem", 26, (255, 255, 255)),
                ("Pressione Espaço para ver os resultados", 22, (170, 170, 170)),
            ])
            key = show(pause, 4)
            while not args.sem_janela and key not in (32, 27, ord("q")):
                key = show(pause, 0)
                time.sleep(0.03)
            if key not in (27, ord("q")):
                play_slides("resultados.mp4")
    finally:
        sender.shutdown(wait=True)
        if writer:
            writer.release()
        if not args.sem_janela:
            cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
