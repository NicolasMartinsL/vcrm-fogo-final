"""Reúne as figuras do relatório em relatorio/figuras.

- copia (reduzindo) os gráficos gerados pelo treino e pela avaliação;
- transforma trechos reais dos logs em imagens no estilo de terminal.

Uso (na raiz do trabalho):
    .venv/Scripts/python relatorio/gerar_figuras.py
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "relatorio" / "figuras"
RUNS = ROOT / "runs"
RES = ROOT / "resultados"
APP = ROOT / "vcrm-final-main" / "Codigo"

ANSI = re.compile(r"\x1b\[[0-9;]*m")
FONT = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 20)


def clean_lines(path: Path) -> list[str]:
    """Linhas do log sem códigos de cor e sem as barras de progresso."""
    text = path.read_text(encoding="utf-8", errors="replace").replace("\r", "\n")
    lines = [ANSI.sub("", ln).rstrip() for ln in text.split("\n")]
    return [ln for ln in lines if ln.strip() and "it/s" not in ln and "s/it" not in ln]


def terminal(name: str, title: str, lines: list[str], width: int = 150) -> None:
    lines = [ln[:width] for ln in lines]
    cols = max(len(ln) for ln in lines + [title])
    cw, ch = FONT.getbbox("M")[2], 27
    img = Image.new("RGB", (cols * cw + 40, (len(lines) + 2) * ch + 30), (18, 18, 22))
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, img.width, ch + 14], fill=(45, 45, 54))
    draw.text((20, 9), title, font=FONT, fill=(170, 200, 255))
    for i, ln in enumerate(lines):
        color = (230, 230, 230)
        if "EarlyStopping" in ln or "WARNING" in ln:
            color = (255, 205, 100)
        elif ln.lstrip().startswith(("all ", "fire ", "smoke ")) or "Event stored" in ln:
            color = (140, 230, 150)
        draw.text((20, (i + 1) * ch + 22), ln, font=FONT, fill=color)
    img.save(OUT / name, optimize=True)


def copy(src: Path, name: str, max_side: int = 1600) -> None:
    img = Image.open(src).convert("RGB")
    img.thumbnail((max_side, max_side))
    if name.endswith(".jpg"):
        img.save(OUT / name, quality=85)
    else:
        img.save(OUT / name, optimize=True)


def short(ln: str) -> str:
    """Encurta os caminhos absolutos para caber na imagem."""
    return ln.replace(str(ROOT) + "\\", "")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    for key in "ABC":
        run = RUNS / "train" / f"train_{key}"
        copy(run / "results.png", f"curvas_{key}.png")
        copy(run / "BoxPR_curve.png", f"pr_{key}.png", 1100)
        copy(run / "val_batch0_pred.jpg", f"val_pred_{key}.jpg", 1300)
        copy(run / "val_batch0_labels.jpg", f"val_real_{key}.jpg", 1300)
        lines = [short(ln) for ln in clean_lines(RUNS / f"train_{key}.log")]
        terminal(f"print_treino_{key}.png", f"runs/train_{key}.log  (final do treinamento)", lines[-16:])
        for target in "ABC":
            copy(RES / "confusao" / f"{key}_para_{target}.png", f"confusao_{key}_{target}.png", 800)

    for metric in ("map50", "map50_95", "precision", "recall", "inferencia_ms"):
        copy(RES / f"matriz_{metric}.png", f"matriz_{metric}.png", 1000)

    # início do treino B: ambiente e modelo
    head = [short(ln) for ln in clean_lines(RUNS / "train_B.log")]
    start = next(i for i, ln in enumerate(head) if ln.startswith("Ultralytics"))
    keep = [ln for ln in head[start:start + 60] if ln.startswith(("Ultralytics", "Model summary", "train:", "val:", "optimizer:", "Image sizes", "Using", "Starting", "AMP:", "Transferred")) and "corrupt" not in ln]
    terminal("print_ambiente.png", "runs/train_B.log  (início do treinamento no D-Fire)", keep[:12], 140)

    # tabela final da avaliação cruzada (colunas até o tempo de inferência)
    ev = clean_lines(RUNS / "eval.log")
    start = max(i for i, ln in enumerate(ev) if ln.lstrip().startswith("cenario"))
    terminal("print_avaliacao.png", "runs/eval.log  (tabela final da avaliação cruzada)", [short(ln)[:99] for ln in ev[start:start + 11]], 130)

    # aplicativo dentro do contêiner
    dk = [ln for ln in clean_lines(RUNS / "docker_run.log") if "Confirmed detection" not in ln]
    dk = [re.sub(r"\s*\|\s*", " | ", ln) for ln in dk if ln.startswith("2026")]
    first = [ln for ln in clean_lines(RUNS / "docker_run.log") if "Confirmed detection" in ln][:3]
    first = [re.sub(r"\s*\|\s*", " | ", ln) for ln in first]
    terminal("print_docker_app.png", "docker run fire-monitor:latest  (runs/docker_run.log)", sorted(dk[:11] + first), 150)

    imgs = subprocess.run(["docker", "images", "fire-monitor"], capture_output=True, text=True).stdout.splitlines()
    events = sorted(p.name for p in (APP / "events").iterdir())[-6:]
    terminal("print_docker_imagem.png", "docker images / pasta events", ["$ docker images fire-monitor"] + imgs + ["", "$ ls events | tail -6"] + events, 100)

    snap = sorted((APP / "events").glob("*_fire.jpg"))
    copy(snap[min(2, len(snap) - 1)], "evento_app.jpg", 1300)
    print("figuras em", OUT, "->", len(list(OUT.iterdir())), "arquivos")


if __name__ == "__main__":
    main()
