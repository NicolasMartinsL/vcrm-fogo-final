"""Janela de visualização ao vivo (opção --show)."""
from __future__ import annotations

import cv2
import numpy as np

from .annotator import draw_detections

TITLE = "Fire & Smoke Monitor"
MAX_WIDTH, MAX_HEIGHT = 1280, 720


class LiveWindow:
    """Mostra cada quadro com as caixas detectadas."""

    def __init__(self, source: str) -> None:
        self.source = source
        self._opened = False

    def update(self, frame: np.ndarray, detections: list) -> bool:
        """Desenha o quadro. Retorna False quando o usuário pede para sair."""
        scale = min(1.0, MAX_WIDTH / frame.shape[1], MAX_HEIGHT / frame.shape[0])
        view = cv2.resize(frame, None, fx=scale, fy=scale) if scale < 1.0 else frame
        scaled = [
            type(d)(
                label=d.label,
                confidence=d.confidence,
                bbox=tuple(int(v * scale) for v in d.bbox),
                area=d.area,
            )
            for d in detections
        ]
        view = draw_detections(view, scaled)
        cv2.rectangle(view, (0, 0), (view.shape[1], 34), (30, 30, 30), -1)
        cv2.putText(view, f"Fonte: {self.source}   |   Q para sair", (10, 23),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1, cv2.LINE_AA)

        if not self._opened:
            cv2.namedWindow(TITLE, cv2.WINDOW_AUTOSIZE)
            self._opened = True
        cv2.imshow(TITLE, view)
        key = cv2.waitKey(1) & 0xFF
        closed = cv2.getWindowProperty(TITLE, cv2.WND_PROP_VISIBLE) < 1
        return not (closed or key in (27, ord("q"), ord("Q")))

    def close(self) -> None:
        if self._opened:
            cv2.destroyAllWindows()
