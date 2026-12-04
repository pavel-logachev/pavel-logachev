"""Генератор картинок GitHub-аккаунта pavel-logachev: баннеры, карточки профиля, соцпревью, схемы.

Запуск (из любого каталога; пути к шаблонам, шрифтам и скриншотам — относительно этого файла):
    python design/generator/build.py                         # 33 PNG в design/generator/out/
    python design/generator/build.py --out ../assets          # другой каталог вывода
    python design/generator/build.py --only pora             # только файлы, в имени которых есть «pora»
    python design/generator/build.py --preview               # + превью README (см. ниже)

Что нужно: Python 3.10+ с Pillow и PyYAML; Playwright CLI с именованными сессиями
(`<cli> -s=<сессия> run-code --filename=<js>`). Путь к CLI: --playwright, иначе переменная
окружения PLAYWRIGHT_CLI, иначе обёртка DeepSeek Harness (DEFAULT_PW). Сессия: --session (ghdesign).
Для --preview дополнительно нужен `gh` с авторизацией (рендер через GitHub Markdown API).

Входы: texts.yaml — все строки на картинках; templates/*.css — оформление; sources/*.png —
реальные скриншоты приложений; fonts/ — Onest и JetBrains Mono (SIL OFL 1.1, тексты лицензий
лежат рядом: fonts/*-OFL.txt; шрифты встраиваются в HTML на время рендера, в PNG попадают растром).

Выход: <out>/<репозиторий>/... повторяет пути в репозиториях: pavel-logachev/assets/*.png,
<repo>/docs/assets/*.png. Десктопные картинки рендерятся в 2×, мобильные (*-mobile.png,
для <picture media="(max-width: 767px)">) — в 1,5× от ширины 720, соцпревью — 1280×640.
Сборка падает (код 1), если текст обрезан, вылез за рамку, зоны наложились или кегль при показе
меньше 11 px (моно — 10 px). PNG > 500 КБ квантуются Pillow.

Превью (--preview): для каждого <out>/<repo>/README.md, если он есть, рендер через
`gh api markdown` в обёртке github-markdown-css (templates/github-markdown-*.css, MIT) при ширине
1012 px (профиль) или 830 px (репозиторий) и 390 px, светлая и тёмная тема -> --preview-dir
(по умолчанию design/generator/preview/), плюс нарезка tiles/ по 1800 px.
"""
from __future__ import annotations

import argparse
import base64
import html
import json
import math
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml
from PIL import Image

GEN = Path(__file__).resolve().parent
SRC = GEN / "sources"
TPL = GEN / "templates"
DEFAULT_PW = r"C:\Users\pavel\Documents\DeepSeekHarness\tools\playwright\playwright-dsh.cmd"
# Заполняются в main() из аргументов командной строки.
OUT = GEN / "out"
PREVIEW = GEN / "preview"
BUILD: Path = Path()
PW = DEFAULT_PW
SESSION = "ghdesign"
MAX_BYTES = 500 * 1024
DESK_CHECK = 760                            # минимальная ширина показа десктопного варианта
MOB_CHECK = 340                             # ширина колонки README на телефоне 390 px
MIN_PX = 11.0                               # минимальный кегль текста на экране, CSS px
MIN_PX_MONO = 10.0                          # для моноширинных капс-меток

T = yaml.safe_load((GEN / "texts.yaml").read_text(encoding="utf-8"))
OWNER = T["owner"]
REPOS = ["ai-tender-radar", "stock-configurator", "dsh-mobile", "voice-input", "pora"]


def e(s: str) -> str:
    return html.escape(str(s), quote=True)


def furl(p: Path) -> str:
    return p.resolve().as_uri()


# ---------------------------------------------------------------- общие фрагменты
ARROW_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
             'stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg>')


# Знак бренда: лигатура «ИИ» с аватара канала @neirogazeta и логотипа logachev.net (путь из favicon.svg сайта).
MARK = ('<span class="mark"><svg viewBox="2 6 27.738 18.43"><path fill="currentColor" d="M2 24.43L2 6L5.738 6L5.738 18.112'
        'L14.561 6L17.738 6L17.738 18.112L26.561 6L29.738 6L29.738 24.43L26 24.43L26 12.43L17.178 24.43L14 24.43'
        'L14 12.43L5.178 24.43Z"/></svg></span>')

# Знак перехода в верхней строке десктопной карточки: стоит рядом с адресом и не перекрывает скриншот.
GO = f'<span class="go">{ARROW_SVG}</span>'


def top_slug(repo: str, go: bool = False) -> str:
    return (f'<div class="top" data-zone="top">{MARK}'
            f'<span class="slug">{e(OWNER)} / <b>{e(repo)}</b></span>{GO if go else ""}</div>')


def meta_line(text: str) -> str:
    """Нижняя строка карточки: платформа, стек и лицензия (или статус закрытого проекта)."""
    return f'<div class="cmeta" data-zone="meta">{e(text)}</div>'


def synth_tag(key: str = "synthetic_label") -> str:
    return f'<div class="synth-tag" data-zone="synth">{e(T[key])}</div>'


def card_text(c: dict) -> str:
    """Заголовок карточки и плашка с типом решения."""
    return (f'<div class="txt" data-zone="txt"><p class="line">{e(c["line"])}</p>'
            f'<div class="kind"><span class="dot"></span>{e(c["kind"])}</div></div>')


def byline() -> str:
    """Подпись автора на баннерах и соцпревью репозиториев."""
    return f'<div class="byline" data-zone="by">{e(T["byline"])}</div>'


def top_url(url: str, go: bool = False) -> str:
    """Верхняя строка карточки проекта без репозитория: адрес сайта вместо «владелец / репозиторий»."""
    host, _, rest = url.partition("/")
    inner = f'{e(host)}/<b>{e(rest)}</b>' if rest else f'<b>{e(host)}</b>'
    return (f'<div class="top" data-zone="top">{MARK}<span class="slug">{inner}</span>'
            f'{GO if go else ""}</div>')


def phone(src: str, left: float, top: float, width: float, rot: float = 0, z: int = 1, extra: str = "") -> str:
    return (f'<div class="phone" style="left:{left}px;top:{top}px;width:{width}px;'
            f'transform:rotate({rot}deg);z-index:{z};{extra}"><img src="{furl(SRC / src)}"></div>')


def window(src: str, left: float, top: float, width: float, z: int = 1) -> str:
    return (f'<div class="window" style="left:{left}px;top:{top}px;width:{width}px;z-index:{z}">'
            f'<img src="{furl(SRC / src)}"></div>')


FADE_PAD = 100                              # место для собственной тени окна (0 30px 60px) внутри слоя с маской
WINDOW_RE = re.compile(r'<div class="window" style="left:(?P<left>-?[\d.]+)px;top:(?P<top>-?[\d.]+)px;'
                       r'width:(?P<width>[\d.]+)px;z-index:(?P<z>\d+)"><img src="[^"]*/(?P<src>[^"/]+)"></div>')


def fade_bottom(win: str, fade_from_px: float) -> str:
    """Окно выше рамки, которую ему даёт зона, показывается верхней частью: ниже fade_from_px (пиксели
    снимка) окно вместе с тенью плавно исчезает к нижнему краю снимка. win — разметка window(...).
    Так показано окно настроек Voice Input 1.2: sources/voice-settings.png — верх снимка UiPreview
    (docs/assets/product/settings.png, 200 %) в пропорциях окна 1.1, 238 × 313 зоны; растворяется ниже
    блока «Распознавание». Если разметка уже с маской (её так же оборачивает tools/render-banners.py
    репозитория voice-input), она остаётся как есть, чтобы маска не легла дважды."""
    if "mask-image" in win:
        return win
    m = WINDOW_RE.fullmatch(win)
    if not m:
        raise ValueError("fade_bottom ждёт разметку window(...)")
    left, top, width = (float(m[k]) for k in ("left", "top", "width"))
    with Image.open(SRC / m["src"]) as im:
        width_px, height_px = im.size
    if fade_from_px >= height_px:
        raise ValueError(f"{m['src']}: растворение ниже края снимка")
    height = width * height_px / width_px
    solid = FADE_PAD + width * fade_from_px / width_px
    gone = FADE_PAD + height
    stops = ", ".join(
        f"rgba(0,0,0,{(1 - t) ** 1.6:.3f}) {solid + (gone - solid) * t:.1f}px" for t in (0, .25, .5, .75, 1))
    mask = f"linear-gradient(to bottom, #000 0px, {stops})"
    inner = window(m["src"], FADE_PAD, FADE_PAD, int(width) if width.is_integer() else width, int(m["z"]))
    return (f'<div style="position:absolute;left:{left - FADE_PAD:g}px;top:{top - FADE_PAD:g}px;'
            f'width:{width + 2 * FADE_PAD:g}px;height:{height + 2 * FADE_PAD:.1f}px;z-index:{m["z"]};'
            f'-webkit-mask-image:{mask};mask-image:{mask}">' + inner + '</div>')


def tg_bubble(c: dict, kb: bool) -> str:
    q = "".join(f"<p>• {e(x)}</p>" for x in c["questions"])
    out = f"""
<div class="tg-bubble">
  <p><b>{e(c['grade'])}</b> · {e(c['customer'])}</p>
  <p>{e(c['one_line'])}</p>
  <div class="gap"></div>
  <p><b>{e(c['what_label'])}</b> {e(c['what'])}</p>
  <p><b>{e(c['deadline_label'])}</b> {e(c['deadline'])}</p>
  <p><b>{e(c['economics_label'])}</b> {e(c['economics'])}</p>
  <div class="gap"></div>
  <p><b>{e(c['contacts_label'])}</b></p>
  <p>• {e(c['contact_name'])}, {e(c['contact_role'])}</p>
  <p class="ind">☎ {e(c['contact_phone'])}</p>
  <div class="gap"></div>
  <p><b>{e(c['opening_label'])}</b> {e(c['opening'])}</p>
  <div class="gap"></div>
  <p><b>{e(c['questions_label'])}</b></p>
  {q}
  <div class="gap"></div>
  <p><a>{e(c['link'])}</a></p>
  <div class="tg-time">{e(c['time'])}</div>
</div>"""
    if kb:
        out += '<div class="tg-kb">' + "".join(f"<div>{e(b)}</div>" for b in c["buttons"]) + "</div>"
    return out


def xl_sheet(s: dict) -> str:
    cols = len(s["headers"])
    letters = "".join(f"<td>{chr(65 + i)}</td>" for i in range(cols))
    spans = [3, 3, 2]
    meta_l = "".join(f'<td colspan="{spans[i]}">{e(k)}</td>' for i, (k, _) in enumerate(s["meta"]))
    meta_v = "".join(f'<td colspan="{spans[i]}">{e(v)}</td>' for i, (_, v) in enumerate(s["meta"]))
    head = "".join(f"<td>{e(h)}</td>" for h in s["headers"])
    num_cols = {3, 4, 6}
    rows = "".join("<tr>" + "".join(
        f'<td class="{"num" if i in num_cols else ""}">{e(v)}</td>' for i, v in enumerate(r)) + "</tr>" for r in s["rows"])
    checks = "".join(f'<tr class="check"><td colspan="{cols}">□ {e(x)}</td></tr>' for x in s["checks"])
    tabs = "".join(f'<div class="{"on" if i == 0 else ""}">{e(t)}</div>' for i, t in enumerate(s["tabs"]))
    return f"""
<div class="xl" style="position:absolute;left:0;top:22px;width:820px;zoom:.7317">
  <div class="xl-bar"><i></i><i></i><i></i><span>{e(s['file'])}</span></div>
  <table>
    <tr class="colh">{letters}</tr>
    <tr class="title"><td colspan="{cols}">{e(s['title'])}</td></tr>
    <tr class="meta">{meta_l}</tr>
    <tr class="metav">{meta_v}</tr>
    <tr class="total"><td colspan="{cols - 2}">{e(s['total_label'])}</td><td colspan="2" class="num">{e(s['total'])}</td></tr>
    <tr class="sect"><td colspan="{cols}">{e(s['section'])}</td></tr>
    <tr class="head">{head}</tr>
    {rows}
    <tr class="review"><td colspan="{cols}">{e(s['checks_label'])}</td></tr>
    {checks}
  </table>
  <div class="xl-tabs">{tabs}</div>
</div>"""


PILL_UNITS = 320                            # ширина капсулы оверлея с индикатором, в единицах окна Windows
PILL_SHOT = 4                               # снимки оверлея сняты в 384 dpi: 4 px на единицу


def pill(src: str, left: float, top: float, width: float, z: int) -> str:
    # Снимки — прозрачное окно оверлея с капсулой и её настоящей тенью:
    #   dotnet run --project tests/VoiceInput.UiPreview -c Release -- <каталог> --dpi=384 --transparent
    # width — ширина показа капсулы с индикатором («Слушаю», «Распознаю»). Капсула уже («Готово»)
    # получает тот же масштаб; left/top — левый верхний угол самой капсулы, её рамку находим по альфа-каналу.
    with Image.open(SRC / src) as im:
        x0, y0, _, _ = im.getchannel("A").point(lambda v: 255 if v >= 250 else 0).getbbox()
        shot_w = im.width
    k = width / (PILL_UNITS * PILL_SHOT)
    return (f'<img src="{furl(SRC / src)}" style="position:absolute;left:{left - x0 * k:.1f}px;'
            f'top:{top - y0 * k:.1f}px;width:{shot_w * k:.1f}px;max-width:none;z-index:{z};'
            f'filter:drop-shadow(0 16px 28px rgba(0,0,0,.5))">')


def vis(repo: str, card: bool = False) -> str:
    """Визуальная зона 600×420 с реальными скриншотами (или синтетическим макетом).
    card=True — вариант для карточки профиля, если он отличается от баннера репозитория."""
    glow = {"ai-tender-radar": "#6ab3f3", "stock-configurator": "#3fae6a", "dsh-mobile": "#c3f451",
            "voice-input": "#8b7cff", "pora": "#2f8f6b", "resnichki": "#d6a66a", "fund-portal": "#3b6fd1"}[repo]
    g = f'<div class="vglow" style="background:{glow}"></div>'
    if repo == "ai-tender-radar":
        body = (f'<div class="tg" style="position:absolute;left:64px;top:16px;width:476px;height:560px;'
                f'border-radius:16px;box-shadow:0 0 0 1px rgba(233,238,242,.16),0 30px 60px rgba(0,0,0,.55)">'
                f'{tg_bubble(T["tender_card"], kb=False)}</div>')
    elif repo == "stock-configurator":
        body = xl_sheet(T["stock_sheet"])
    elif repo == "dsh-mobile":
        s = T["dsh_screens"]
        body = (phone(s[1]["file"], 30, 70, 186, -7, 1) + phone(s[2]["file"], 384, 70, 186, 7, 1)
                + phone(s[0]["file"], 196, 22, 208, 0, 2))
    elif repo == "voice-input" and card:
        # в карточке — только оверлей в трёх состояниях, крупно; окно настроек остаётся в баннере репозитория
        body = (pill("voice-listening.png", 30, 52, 460, 3)
                + pill("voice-processing.png", 100, 162, 460, 3)
                + pill("voice-success.png", 170, 272, 460, 3))
    elif repo == "voice-input":
        # три состояния оверлея слева, окно настроек справа; ничего не перекрывается.
        # Окно 1.2 выше рамки: видны карточка движка и блок «Распознавание» (до 1014 px снимка), ниже — растворение
        body = (fade_bottom(window("voice-settings.png", 362, 12, 238, 1), 1030)
                + pill("voice-listening.png", 0, 74, 336, 3)
                + pill("voice-processing.png", 0, 162, 336, 3)
                + pill("voice-success.png", 0, 250, 336, 3))
    elif repo == "pora":
        body = (phone("pora-history.png", 30, 70, 186, -7, 1) + phone("pora-today-dark.png", 384, 70, 186, 7, 1)
                + phone("pora-today.png", 196, 22, 208, 0, 2))
    elif repo == "resnichki":
        # главная студии (десктоп) и страница курса (телефон), снимки resnichki.moscow
        body = (window("resnichki-home.jpg", 0, 34, 470, 1)
                + phone("resnichki-kurs-mobile.jpg", 398, 64, 178, 5, 2))
    elif repo == "fund-portal":
        # кабинет оргкомитета (пилот) и кабинет предприятия (прототип), демонстрационные данные
        body = (window("fund-orgcommittee-dashboard.png", 0, 16, 470, 1)
                + window("fund-enterprise-work.png", 124, 148, 470, 2))
    else:
        raise KeyError(repo)
    return g + body


def viswrap(repo: str, left: float, top: float, z: float, flow: bool = False, crop_h: float | None = None,
            card: bool = False) -> str:
    w, h = 600 * z, (crop_h if crop_h else 420 * z)
    pos = "" if flow else f"left:{left}px;top:{top}px;"
    ov = "overflow:hidden;" if flow else ""
    return (f'<div class="viswrap" data-zone="vis" style="{pos}width:{w:.1f}px;height:{h:.1f}px;{ov}">'
            f'<div class="vis" data-illus="1" style="zoom:{z}">{vis(repo, card)}</div></div>')


def product_text(repo: str, mobile: bool = False) -> str:
    p = T["products"][repo]
    sub = "".join(f'<span class="ln">{e(x)}</span>' for x in p["subtitle"])
    sec = ""
    if p.get("labels"):
        sec = '<div class="sec chips">' + "".join(
            f'<span class="chip"><span class="dot"></span>{e(x)}</span>' for x in p["labels"]) + "</div>"
    elif p.get("pipeline"):
        parts = []
        for i, x in enumerate(p["pipeline"]):
            if i:
                parts.append('<span class="arrow">→</span>')
            parts.append(f'<span class="step">{e(x)}</span>')
        sec = '<div class="sec pipe">' + "".join(parts) + "</div>"
    elif p.get("note"):
        sec = f'<div class="sec note-line">{e(p["note"])}</div>'
    elif p.get("hint"):
        hint = e(p["hint"])
        for k in ("Ctrl", "Shift", "Space"):
            hint = re.sub(rf"\b{k}\b", f"<kbd>{k}</kbd>", hint, count=1)
        sec = f'<div class="sec hint">{hint}</div>'
    return (f'<div class="txt" data-zone="txt"><h1 class="h title">{e(p["name"])}</h1>'
            f'<p class="sub">{sub}</p>{sec}</div>')


SYNTH = {"ai-tender-radar", "stock-configurator"}


# ---------------------------------------------------------------- мотив профиля
# Формы решения — контурные значки 24×24 (сайт, кабинет, бот, приложение, автоматизация).
FORM_ICONS = [
    '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 8.5h18"/><path d="M6.5 12.5h8"/><path d="M6.5 16h5"/>',
    '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M8.5 4v16"/><path d="M11.5 9h6"/><path d="M11.5 12.5h6"/><path d="M11.5 16h4"/>',
    '<path d="M4.5 4.5h15a1.5 1.5 0 0 1 1.5 1.5v9a1.5 1.5 0 0 1-1.5 1.5H10l-4.5 3.5v-3.5h-1A1.5 1.5 0 0 1 3 15V6a1.5 1.5 0 0 1 1.5-1.5z"/>'
    '<path d="M8 10.5h.01"/><path d="M12 10.5h.01"/><path d="M16 10.5h.01"/>',
    '<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M10.5 18.5h3"/>',
    '<path d="M20.5 11a8.5 8.5 0 0 0-14.8-4.7L3.5 8.5"/><path d="M3.5 3.5v5h5"/>'
    '<path d="M3.5 13a8.5 8.5 0 0 0 14.8 4.7l2.2-2.2"/><path d="M20.5 20.5v-5h-5"/>',
]


def motif(w: int, h: int, seed: int = 7) -> str:
    """Разбор (steel-точки сходятся) -> одна задача (lime, знак бренда) -> пять форм решения:
    сайт, кабинет, бот, приложение, автоматизация. Лаймовая точка на форме — запущено."""
    rnd = random.Random(seed)
    cy = h / 2
    ts = min(h * 0.3, 76)                       # задача
    tx = w * 0.30
    n = len(FORM_ICONS)
    pitch = (h - 4) / n
    s = min(pitch * 0.8, 52)                    # плитка формы
    xr = w - s / 2 - 6
    bulge = min(w * 0.07, 34)
    dots = []
    for _ in range(int(w * 0.16)):
        t = rnd.random() ** 0.8
        x = t * (tx - ts / 2 - 12)
        spread = (1 - t) * (h / 2 - 6) + ts * 0.28 * t
        y = cy + rnd.uniform(-1, 1) * spread
        r = rnd.uniform(1.0, 2.2)
        op = 0.16 + 0.6 * t * rnd.uniform(0.6, 1)
        dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#7f99ad" opacity="{op:.2f}"/>')
    links, tiles = [], []
    x0 = tx + ts / 2 + 6
    for i, icon in enumerate(FORM_ICONS):
        k = (i - (n - 1) / 2) / ((n - 1) / 2)
        fx = xr - bulge * k * k
        fy = 2 + pitch * (i + 0.5)
        x1 = fx - s / 2 - 8
        mx = x0 + (x1 - x0) * 0.5
        links.append(f'<path d="M{x0:.1f} {cy:.1f} C{mx:.1f} {cy:.1f} {mx:.1f} {fy:.1f} {x1:.1f} {fy:.1f}" fill="none" '
                     f'stroke="url(#ln)" stroke-width="2" stroke-dasharray="2 7" stroke-linecap="round"/>')
        sc = s * 0.56 / 24
        tiles.append(
            f'<rect x="{fx - s / 2:.1f}" y="{fy - s / 2:.1f}" width="{s:.1f}" height="{s:.1f}" rx="{s * 0.24:.1f}" '
            f'fill="#0a0f14" stroke="#e9eef2" stroke-opacity=".24" stroke-width="1.5"/>'
            f'<g transform="translate({fx - 12 * sc:.2f} {fy - 12 * sc:.2f}) scale({sc:.3f})" fill="none" stroke="#e9eef2" '
            f'stroke-width="{1.7 / sc * s / 44:.2f}" stroke-linecap="round" stroke-linejoin="round" opacity=".92">{icon}</g>'
            f'<circle cx="{fx + s / 2 - s * 0.02:.1f}" cy="{fy - s / 2 + s * 0.02:.1f}" r="{max(3.0, s * 0.075):.1f}" '
            f'fill="#c3f451" stroke="#05070a" stroke-width="2.5"/>')
    return f"""<svg class="motif" width="{w}" height="{h}" viewBox="0 0 {w} {h}" data-illus="1" data-zone="vis">
  <defs>
    <radialGradient id="lg"><stop offset="0" stop-color="#c3f451" stop-opacity=".28"/><stop offset="1" stop-color="#c3f451" stop-opacity="0"/></radialGradient>
    <linearGradient id="ln" gradientUnits="userSpaceOnUse" x1="{x0:.1f}" x2="{xr - bulge:.1f}" y1="0" y2="0"><stop offset="0" stop-color="#c3f451"/><stop offset="1" stop-color="#e9eef2" stop-opacity=".7"/></linearGradient>
  </defs>
  {''.join(dots)}
  {''.join(links)}
  <circle cx="{tx:.1f}" cy="{cy:.1f}" r="{ts * 1.1:.1f}" fill="url(#lg)"/>
  <rect x="{tx - ts / 2:.1f}" y="{cy - ts / 2:.1f}" width="{ts:.1f}" height="{ts:.1f}" rx="{ts * 0.26:.1f}" fill="#0b1008" stroke="#c3f451" stroke-width="2.5"/>
  <rect x="{tx - ts * 0.14:.1f}" y="{cy - ts * 0.14:.1f}" width="{ts * 0.28:.1f}" height="{ts * 0.28:.1f}" rx="2" fill="#c3f451"/>
  {''.join(tiles)}
</svg>"""


# ---------------------------------------------------------------- регистрация ассетов
JOBS: list[dict] = []


NBSP_RE = re.compile(r"(?<![\w-])([а-яёА-ЯЁ]{1,2}|[—–]) (?=\S)")


def typo(body: str) -> str:
    """Типографика картинок: неразрывный пробел после коротких предлогов/союзов и после тире.
    Слова не меняются, меняется только перенос строк."""
    def fix(m):
        txt = m.group(1)
        txt = NBSP_RE.sub(lambda k: k.group(1) + "\u00a0", txt)
        txt = re.sub(r" (?=[—–][ \u00a0])", "\u00a0", txt)
        txt = re.sub(r"(\d) (?=(?:[а-яё]{1,4}|₽|ГБ|ТБ)\b)", "\\1\u00a0", txt)
        return ">" + txt + "<"
    return re.sub(r">([^<>]+)<", fix, body)


def add(out: Path, cls: str, body: str, w: int, h: int | None, dpr: float, display: int | None,
        square: bool = False, photo: bool = False):
    name = out.stem
    body = typo(body)
    BUILD.joinpath("html").mkdir(parents=True, exist_ok=True)
    hp = BUILD / "html" / f"{out.parent.parts[-3] if 'docs' in out.parts else out.parent.parts[-2]}__{name}.html"
    size = f"width:{w}px;" + (f"height:{h}px;" if h else "")
    flow = " flow" if h is None else ""
    sq = " square" if square else ""
    doc = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8">
<link rel="stylesheet" href="{furl(BUILD / 'fonts.css')}">
<link rel="stylesheet" href="{furl(TPL / 'base.css')}">
<link rel="stylesheet" href="{furl(TPL / 'layouts.css')}">
<style>html,body{{width:{w}px}}</style></head>
<body><div id="stage"><div class="frame {cls}{flow}{sq}" style="{size}">{body}</div></div></body></html>"""
    hp.write_text(doc, encoding="utf-8")
    JOBS.append({"name": f"{out.parent.name}/{out.name}", "html": furl(hp), "out": str(out).replace("\\", "/"),
                 "w": w, "h": h or 0, "dpr": dpr, "display": display or 0, "square": square, "photo": photo})


def collage(z: float, flow: bool = False) -> str:
    """Коллаж для главной картинки профиля: карточка Tender Radar (синтетические данные), DSH Mobile
    и оверлей диктовки. Собран в координатах 600×540 и масштабируется через zoom."""
    card = (f'<div class="tg" style="position:absolute;left:0;top:16px;width:476px;height:560px;zoom:.86;z-index:1;'
            f'border-radius:16px;box-shadow:0 0 0 1px rgba(233,238,242,.16),0 30px 60px rgba(0,0,0,.55)">'
            f'{tg_bubble(T["tender_card"], kb=False)}</div>')
    body = ('<div class="vglow" style="background:#c3f451;left:80px;top:60px;width:460px;height:400px;opacity:.10"></div>'
            + card
            + phone("dsh-chat-running.png", 392, 70, 196, 5, 2)
            + pill("voice-listening.png", 24, 410, 340, 3))
    pos = "position:relative;margin:0 auto;" if flow else ""
    return (f'<div class="collage" data-zone="vis" style="{pos}width:{600 * z:.1f}px;height:{540 * z:.1f}px">'
            f'<div class="vis" data-illus="1" style="zoom:{z};height:540px">{body}</div></div>')


# Шкала суток с сайта logachev.net (web/site/sutki.js, события dayEvents в web/site/page.mjs): неподвижный кадр.
# Заменила поток частиц 4 декабря 2026, когда частицы ушли с сайта.
DAY_EVENTS = [
    ((1.1, 2.2), 336, "take"), ((2.4, 5.2), 372, "ai"), ((7.3, 8.6), 300, "lead"), ((9, 11.2), 372, "ai"),
    ((13, 15), 336, "take"), ((16, 17.3), 372, "ai"), ((19.2, 23.5), 300, "lead"),
]
TRACK = {"ai": "#c3f451", "take": "#5ee7ff", "lead": "#a78bfa"}


def _pt(h: float, r: float) -> tuple[float, float]:
    a = h / 24 * math.tau - math.pi / 2
    return math.cos(a) * r, math.sin(a) * r


def _arc(a: float, b: float, r: float) -> str:
    (x1, y1), (x2, y2) = _pt(a, r), _pt(b, r)
    return f"M{x1:.1f} {y1:.1f}A{r} {r} 0 {1 if b - a > 12 else 0} 1 {x2:.1f} {y2:.1f}"


def _glow_mask() -> str:
    """Та же маска подсветки делений, что на сайте: короткий хвост впереди маркера, длинный позади."""
    def g(a: float) -> float:
        d = a / 15
        return math.exp(-((d / .35) ** 2)) if d >= 0 else math.exp(-((d / 1.6) ** 2))
    st = [f"rgba(0,0,0,{g(a):.3f}) {a}deg" for a in range(0, 13)] + ["rgba(0,0,0,0) 300deg"]
    st += [f"rgba(0,0,0,{g(a):.3f}) {360 + a}deg" for a in range(-60, 1, 2)]
    return f"conic-gradient({','.join(st)})"


def daydial(w: int, h: int, left: float, top: float, size: float, hour: float = 4.1, track: str = "ai",
            rot: float = -45, mask: str = "") -> str:
    """Шкала суток на фоне картинки: size - диаметр, left/top - левый верхний угол квадрата шкалы до поворота,
    hour - час под маркером (подсвечена дорожка события), rot - поворот всей шкалы (маркер смотрит внутрь кадра)."""
    cur = next((e for e in DAY_EVENTS if e[0][0] <= hour <= e[0][1]), None)
    color = TRACK[cur[2] if cur else track]
    turn = f'transform="rotate({-hour * 15:.2f})"'
    vb = 'viewBox="-500 -500 1000 1000" style="position:absolute;inset:0;width:100%;height:100%;overflow:visible"'
    ticks, hot, num, hnum = [], [], [], []
    for i in range(240):
        t, big, mid = i / 10, i % 10 == 0, i % 5 == 0
        (a, b), (c, d) = _pt(t, 490), _pt(t, 452 if big else 468 if mid else 478)
        p = f'x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}"'
        ticks.append(f'<line {p} stroke-width="{2 if big else 1}" opacity="{.8 if big else .4 if mid else .28}"/>')
        hot.append((p, big))
    for t in range(0, 24, 2):
        a, b = _pt(t, 424)
        at = f'x="{a:.1f}" y="{b:.1f}" transform="rotate({t * 15} {a:.1f} {b:.1f})"'
        num.append(f'<text {at} fill="rgba(233,238,242,.7)">{t:02d}</text>')
        hnum.append(f'<text {at} fill="currentColor" font-weight="600">{t:02d}</text>')
    arcs = []
    for (a, b), r, tr in DAY_EVENTS:
        on = cur is not None and (a, b) == cur[0]
        if on:
            arcs.append(f'<path d="{_arc(a, b, r)}" stroke="{TRACK[tr]}" stroke-width="34" stroke-linecap="round" fill="none" '
                        f'opacity=".85" filter="url(#dgA)"/>')
        op = 1 if on else .3 if tr == track else .08
        arcs.append(f'<path d="{_arc(a, b, r)}" stroke="{TRACK[tr]}" stroke-width="24" stroke-linecap="round" fill="none" opacity="{op}"/>')
    font = 'font-family="Onest" font-size="16" font-weight="500" text-anchor="middle" dominant-baseline="middle"'
    base = (f'<svg {vb}><defs><filter id="dgA" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter></defs>'
            f'<g {turn}><circle r="498" fill="none" stroke="rgba(233,238,242,.2)" stroke-width="1.5"/>'
            + "".join(f'<circle r="{r}" fill="none" stroke="rgba(233,238,242,.055)" stroke-width="24"/>' for r in (372, 336, 300))
            + f'<g stroke="#e9eef2" stroke-linecap="round">{"".join(ticks)}</g><g {font}>{"".join(num)}</g>{"".join(arcs)}</g></svg>')
    gm = _glow_mask()
    hl = (f'<div style="position:absolute;inset:0;color:{color};-webkit-mask-image:{gm};mask-image:{gm}"><svg {vb}>'
          f'<defs><filter id="dgB" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3"/></filter></defs><g {turn}>'
          f'<g stroke="currentColor" stroke-linecap="round" filter="url(#dgB)" opacity=".9">'
          + "".join(f'<line {p} stroke-width="{6 if big else 4.5}"/>' for p, big in hot)
          + '</g><g stroke="currentColor" stroke-linecap="round">'
          + "".join(f'<line {p} stroke-width="{3 if big else 2}"/>' for p, big in hot)
          + f'</g><g {font}>{"".join(hnum)}</g></g></svg></div>')
    mk = f'<svg {vb}><path d="M0 -503 L-12 -528 L12 -528 Z" fill="{color}"/></svg>'
    m = f"-webkit-mask-image:{mask};mask-image:{mask};" if mask else ""
    # h=None - картинка без фиксированной высоты (мобильные): шкала привязана к нижнему краю, left/top - отступы справа и снизу
    box = f"width:{w}px;height:{h}px;" if h else "right:0;bottom:0;"
    pos = f"left:{left:.1f}px;top:{top:.1f}px;" if h else f"right:{left:.1f}px;bottom:{top:.1f}px;"
    return (f'<div class="daydial" data-illus="1" style="position:absolute;left:0;top:0;{box}overflow:hidden;z-index:0;'
            f'pointer-events:none;{m}"><div style="position:absolute;{pos}width:{size:.1f}px;'
            f'height:{size:.1f}px;transform:rotate({rot}deg)">{base}{hl}{mk}</div></div>')


def a_profile():
    d = OUT / OWNER / "assets"
    b = T["profile"]["banner"]
    title = f'<span class="l">{e(b["title"][0])}</span><br><span class="l lime">{e(b["title"][1])}</span>'
    top = f'<div class="top mono" data-zone="top">{MARK}{e(b["eyebrow"])}</div>'
    # слова через дефис («Telegram-боты», «веб-сервисы») не разрываются переносом; текст не меняется
    sub = re.sub(r"(\w+(?:-\w+)+)", r'<span class="nw">\1</span>', e(b["subtitle"]))
    txt = f'<div class="txt" data-zone="txt"><h1 class="h title">{title}</h1><p class="sub">{sub}</p></div>'
    trust = '<div class="trust" data-zone="trust">' + "".join(
        f'<span class="chip"><span class="dot"></span>{e(x)}</span>' for x in b["trust"]) + "</div>"
    add(d / "profile-banner.png", "f-pb", daydial(1200, 440, 680, 150, 860, mask="radial-gradient(120% 120% at 100% 100%,#000 38%,rgba(0,0,0,.5) 52%,transparent 66%)") + top + txt + trust + collage(0.56),
        1200, 440, 2, DESK_CHECK, photo=True)
    add(d / "profile-banner-mobile.png", "f-pbm", daydial(720, None, -330, -300, 760, mask="radial-gradient(120% 120% at 100% 100%,#000 38%,rgba(0,0,0,.5) 52%,transparent 66%)") + top + txt + trust + collage(0.9, flow=True),
        720, None, 1.5, MOB_CHECK, photo=True)
    add(d / "social-preview.png", "f-ps", daydial(1280, 640, 780, 330, 900, mask="radial-gradient(120% 120% at 100% 100%,#000 38%,rgba(0,0,0,.5) 52%,transparent 66%)") + top + txt + trust + collage(0.74),
        1280, 640, 1, None, square=True)
    for repo in REPOS:
        c = T["profile"]["cards"][repo]
        line = card_text(c)
        arrow = f'<div class="arrow-btn">{ARROW_SVG}</div>'
        st = synth_tag() if repo in SYNTH else ""
        meta = meta_line(c["meta"])
        add(d / f"card-{repo}.png", "f-card",
            top_slug(repo, go=True) + line + st + meta + viswrap(repo, 640, 26, 0.88, card=True),
            1200, 360, 2, DESK_CHECK)
        add(d / f"card-{repo}-mobile.png", "f-cardm",
            top_slug(repo) + line + meta + st + arrow
            + viswrap(repo, 0, 0, 640 / 600, flow=True, crop_h=380, card=True),
            720, None, 1.5, MOB_CHECK)
    # проекты без открытого репозитория: тот же формат, вверху — адрес сайта, на который ведёт карточка
    for key, c in T["profile"]["external_cards"].items():
        line = card_text(c)
        arrow = f'<div class="arrow-btn">{ARROW_SVG}</div>'
        st = synth_tag("demo_label") if c.get("demo") else ""
        meta = meta_line(c["meta"])
        ph = bool(c.get("photo"))
        add(d / f"card-{key}.png", "f-card",
            top_url(c["url"], go=True) + line + st + meta + viswrap(key, 640, 26, 0.88), 1200, 360, 2, DESK_CHECK,
            photo=ph)
        add(d / f"card-{key}-mobile.png", "f-cardm",
            top_url(c["url"]) + line + meta + st + arrow
            + viswrap(key, 0, 0, 640 / 600, flow=True, crop_h=380),
            720, None, 1.5, MOB_CHECK, photo=ph)


def a_products():
    for repo in REPOS:
        d = OUT / repo / "docs" / "assets"
        st = synth_tag() if repo in SYNTH else ""
        add(d / f"{repo}-banner.png", "f-banner",
            top_slug(repo) + product_text(repo) + st + byline() + viswrap(repo, 618, 40, 0.92),
            1200, 460, 2, DESK_CHECK)
        add(d / f"{repo}-banner-mobile.png", "f-mobile",
            top_slug(repo) + product_text(repo, True) + st
            + viswrap(repo, 0, 0, 640 / 600, flow=True, crop_h=400) + byline(),
            720, None, 1.5, MOB_CHECK)
        add(d / f"{repo}-social-preview.png", "f-social",
            top_slug(repo) + product_text(repo) + st + byline() + viswrap(repo, 666, 150, 1.0),
            1280, 640, 1, None, square=True)


def a_tender():
    d = OUT / "ai-tender-radar" / "docs" / "assets"
    s = T["tender_scheme"]
    for cls, w, dpr, disp, suffix in (("f-diag", 1200, 2, DESK_CHECK, ""), ("f-diagm", 720, 1.5, MOB_CHECK, "-mobile")):
        rows = "".join(
            f'<div class="row k-{x["kind"]}"><span class="num">{i + 1:02d}</span>'
            f'<span class="node"><i></i></span><span class="t">{e(x["title"])}</span>'
            f'<span class="d">{e(x["text"])}</span></div>' for i, x in enumerate(s["steps"]))
        body = (f'<div class="diag"><div class="rows"><div class="rail"></div>{rows}</div>'
                f'<div class="note"><span class="bang">!</span><span>{e(s["note"])}</span></div></div>')
        add(d / f"ai-tender-radar-how-it-works{suffix}.png", f"{cls} diag", body, w, None, dpr, disp)
    body = synth_tag() + f'<div class="tg">{tg_bubble(T["tender_card"], kb=True)}</div>'
    add(d / "ai-tender-radar-card.png", "f-tgcard", body, 400, None, 2, MOB_CHECK)


def a_dsh_screens():
    d = OUT / "dsh-mobile" / "docs" / "assets"
    for cls, w, dpr, disp, suffix in (("f-screens", 1000, 2, DESK_CHECK, ""), ("f-screensm", 720, 1.5, MOB_CHECK, "-mobile")):
        cols = "".join(
            f'<div class="col"><div class="ph" data-illus="1"><img src="{furl(SRC / x["file"])}"></div>'
            f'<div class="cap">{e(x["caption"])}</div></div>' for x in T["dsh_screens"])
        add(d / f"dsh-mobile-screens{suffix}.png", cls, f'<div class="screens">{cols}</div>', w, None, dpr, disp)


# ---------------------------------------------------------------- шрифты и рендер
def write_fonts_css():
    BUILD.mkdir(parents=True, exist_ok=True)
    css = []
    for fam, f, wt in (("Onest", "Onest-VF.ttf", "100 900"), ("JBM", "JetBrainsMono-VF.ttf", "100 800")):
        b64 = base64.b64encode((GEN / "fonts" / f).read_bytes()).decode()
        css.append(f'@font-face{{font-family:"{fam}";src:url(data:font/ttf;base64,{b64}) format("truetype");'
                   f'font-weight:{wt};font-display:block}}')
    (BUILD / "fonts.css").write_text("\n".join(css), encoding="utf-8")


RENDER_JS = r"""async page => {
  const jobs = __JOBS__;
  const MIN = __MIN__, MINM = __MINM__;
  const browser = page.context().browser();
  const report = [];
  const ctxs = {};
  for (const j of jobs) {
    const key = String(j.dpr);
    if (!ctxs[key]) ctxs[key] = await browser.newContext({deviceScaleFactor: j.dpr, viewport: {width: 1400, height: 1000}});
    const p = await ctxs[key].newPage();
    await p.setViewportSize({width: j.w, height: j.h || 3000});
    await p.goto(j.html);
    await p.evaluate(async () => {
      await Promise.all(['400 20px Onest', '600 20px Onest', '500 20px JBM', '600 20px JBM'].map(f => document.fonts.load(f)));
      await document.fonts.ready;
    });
    await p.waitForFunction(() => [...document.images].every(i => i.complete && i.naturalWidth > 0), null, {timeout: 15000});
    const res = await p.evaluate(({display, MIN, MINM}) => {
      const errs = [], warn = [];
      const frame = document.querySelector('.frame');
      const fr = frame.getBoundingClientRect();
      if (!document.fonts.check('600 20px Onest') || !document.fonts.check('500 20px JBM')) errs.push('fonts not loaded');
      const scale = display ? display / fr.width : 0;
      let minSeen = 99, minEl = '';
      for (const el of frame.querySelectorAll('*')) {
        const hasText = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
        if (!hasText) continue;
        const cs = getComputedStyle(el);
        const label = (el.textContent || '').trim().slice(0, 40);
        if (/(hidden|clip)/.test(cs.overflow + cs.overflowX) && el.scrollWidth > el.clientWidth + 1)
          errs.push('clipped: ' + label);
        if (el.closest('[data-illus]')) continue;
        const r = document.createRange(); r.selectNodeContents(el); const rr = r.getBoundingClientRect();
        if (rr.left < fr.left - .5 || rr.right > fr.right + .5 || rr.top < fr.top - .5 || rr.bottom > fr.bottom + .5)
          errs.push('outside frame: ' + label);
        if (scale) {
          const fs = parseFloat(cs.fontSize) * scale;
          const mono = cs.fontFamily.includes('JBM');
          if (fs < (mono ? MINM : MIN)) errs.push(`too small ${fs.toFixed(1)}px: ` + label);
          if (fs < minSeen) { minSeen = fs; minEl = label; }
        }
      }
      // текстовые зоны не пересекаются друг с другом и с визуальной зоной
      const zones = [...frame.querySelectorAll('[data-zone]')].map(z => {
        let rc = z.getBoundingClientRect();
        if (z.dataset.zone !== 'vis') {
          const r = document.createRange(); r.selectNodeContents(z); rc = r.getBoundingClientRect();
        }
        return {n: z.dataset.zone, r: rc};
      });
      for (let a = 0; a < zones.length; a++) for (let b = a + 1; b < zones.length; b++) {
        const A = zones[a].r, B = zones[b].r;
        if (A.width === 0 || B.width === 0) continue;
        if (A.left < B.right - 1 && B.left < A.right - 1 && A.top < B.bottom - 1 && B.top < A.bottom - 1)
          errs.push(`overlap: ${zones[a].n} x ${zones[b].n}`);
      }
      return {errs, warn, minSeen: minSeen === 99 ? null : +minSeen.toFixed(1), minEl, h: fr.height};
    }, {display: j.display, MIN, MINM});
    const el = await p.$('.frame');
    await el.screenshot({path: j.out, omitBackground: !j.square});
    await p.close();
    report.push({name: j.name, ...res});
  }
  for (const k in ctxs) await ctxs[k].close();
  return '@@R@@' + JSON.stringify(report) + '@@R@@';
}"""


def run_js(js: str, tag: str) -> str:
    p = BUILD / f"{tag}.js"
    p.write_text(js, encoding="utf-8")
    r = subprocess.run([str(PW), f"-s={SESSION}", "run-code", f"--filename={p.as_posix()}"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=1800)
    out = r.stdout + r.stderr
    m = re.search(r"@@R@@(.*?)@@R@@", out, re.S)
    if not m:
        if "is not open" in out or "not running" in out.lower():
            subprocess.run([str(PW), f"-s={SESSION}", "open", "about:blank"], capture_output=True, timeout=120)
            return run_js(js, tag + "_retry")
        raise SystemExit(f"Playwright: нет результата.\n{out[-3000:]}")
    raw = m.group(1).strip()
    try:
        return json.loads(raw) if raw.startswith("[") else json.loads(json.loads(f'"{raw}"'))
    except json.JSONDecodeError:
        return json.loads(raw.encode().decode("unicode_escape").encode("latin-1").decode("utf-8"))


def quantize_photo(im: Image.Image) -> tuple[Image.Image, bytes]:
    """Палитра для фотоснимков с прозрачными скруглёнными углами: median cut по RGB (октодерево
    даёт пятна на градиентах кожи и фона) + 16 уровней прозрачности цвета фона для краёв рамки."""
    import numpy as np
    a = np.asarray(im)
    q = im.convert("RGB").quantize(240, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG)
    idx = np.asarray(q).copy()
    pal = q.getpalette()[:240 * 3] + [5, 7, 10] * 16
    trns = bytes([255] * 240 + [round(k * 255 / 15) for k in range(16)])
    edge = a[..., 3] < 255
    idx[edge] = 240 + np.round(a[..., 3][edge] / 17).astype(np.uint8)
    out = Image.fromarray(idx, "P")
    out.putpalette(pal)
    return out, trns


def optimize(path: Path, photo: bool = False) -> str:
    im = Image.open(path)
    im.load()
    if im.mode == "RGBA" and im.getchannel("A").getextrema() == (255, 255):
        im = im.convert("RGB")
    im.save(path, optimize=True)
    note = ""
    if path.stat().st_size > MAX_BYTES and photo and im.mode == "RGBA":
        q, trns = quantize_photo(im)
        q.save(path, optimize=True, transparency=trns)
        return "quantized"
    if path.stat().st_size > MAX_BYTES:
        if im.mode == "RGBA":
            q = im.quantize(256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.FLOYDSTEINBERG)
        else:
            q = im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG)
        tmp = path.with_suffix(".q.png")
        q.save(tmp, optimize=True)
        if tmp.stat().st_size < path.stat().st_size:
            tmp.replace(path)
            note = "quantized"
        else:
            tmp.unlink()
    return note


# ---------------------------------------------------------------- превью README
def gh_markdown(md_path: Path, context: str) -> str:
    r = subprocess.run(["gh", "api", "markdown", "-f", "mode=gfm", "-f", f"context={context}", "-F", f"text=@{md_path}"],
                       capture_output=True, timeout=120)
    if r.returncode:
        raise SystemExit("gh api markdown: " + r.stderr.decode("utf-8", "replace"))
    return r.stdout.decode("utf-8")


def previews():
    PREVIEW.mkdir(parents=True, exist_ok=True)
    jobs = []
    for repo in [OWNER] + REPOS:
        md = OUT / repo / "README.md"
        if not md.is_file():
            continue
        ctx, deskw = f"{OWNER}/{repo}", (1012 if repo == OWNER else 830)
        body = gh_markdown(md, ctx)
        (BUILD / f"{repo}.gfm.html").write_text(body, encoding="utf-8")
        for theme, bg in (("light", "#ffffff"), ("dark", "#0d1117")):
            for mode, vw, aw, pad in (("desktop", deskw + 64, deskw, 24), ("mobile", 390, 390 - 16, 16)):
                doc = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8">
<base href="{furl(OUT / repo)}/">
<link rel="stylesheet" href="{furl(TPL / f'github-markdown-{theme}.css')}">
<style>body{{margin:0;background:{bg};padding:8px 0}} .markdown-body{{box-sizing:border-box;width:{aw}px;margin:0 auto;padding:{pad}px;
border:1px solid {'#d1d9e0' if theme == 'light' else '#3d444d'};border-radius:6px}}</style></head>
<body><article class="markdown-body">{body}</article></body></html>"""
                hp = BUILD / "html" / f"preview-{repo}-{mode}-{theme}.html"
                hp.write_text(doc, encoding="utf-8")
                jobs.append({"html": furl(hp), "out": (PREVIEW / f"{repo}-{mode}-{theme}.png").as_posix(),
                             "w": vw, "scheme": theme})
    if not jobs:
        print(f"  README.md в {OUT}\\<репозиторий>\\ не найдены — превью пропущено.")
        return False
    js = r"""async page => {
  const jobs = __JOBS__;
  const browser = page.context().browser();
  const rep = [];
  for (const j of jobs) {
    const ctx = await browser.newContext({deviceScaleFactor: 1, viewport: {width: j.w, height: 900}, colorScheme: j.scheme});
    const p = await ctx.newPage();
    await p.goto(j.html);
    await p.waitForFunction(() => [...document.images].every(i => i.complete), null, {timeout: 15000});
    const info = await p.evaluate(() => {
      const art = document.querySelector('.markdown-body');
      const broken = [...document.images].filter(i => !i.naturalWidth).map(i => i.getAttribute('src'));
      const imgs = [...document.images].map(i => ({src: i.currentSrc.split('/').slice(-1)[0], w: Math.round(i.getBoundingClientRect().width)}));
      return {broken, imgs, overflow: art.scrollWidth > art.clientWidth + 1, h: document.body.scrollHeight};
    });
    await p.screenshot({path: j.out, fullPage: true});
    rep.push({out: j.out.split('/').slice(-1)[0], ...info});
    await ctx.close();
  }
  return '@@R@@' + JSON.stringify(rep) + '@@R@@';
}""".replace("__JOBS__", json.dumps(jobs))
    rep = run_js(js, "preview")
    bad = False
    for r in rep:
        flag = ""
        if r["broken"] or r["overflow"]:
            flag, bad = "  <-- ОШИБКА", True
        imgs = ";".join(f"{i['src']}@{i['w']}" for i in r["imgs"])
        print(f'  {r["out"]:44} h={r["h"]:5}  imgs={imgs}'
              f'{"  broken=" + str(r["broken"]) if r["broken"] else ""}{flag}')
        tile(PREVIEW / r["out"])
    return bad


def tile(p: Path, step: int = 1800):
    d = PREVIEW / "tiles"
    d.mkdir(exist_ok=True)
    for old in d.glob(p.stem + "-*.png"):
        old.unlink()
    im = Image.open(p)
    n = math.ceil(im.height / step)
    for i in range(n):
        im.crop((0, i * step, im.width, min(im.height, (i + 1) * step))).save(d / f"{p.stem}-{i + 1}.png", optimize=True)


# ---------------------------------------------------------------- main
def main():
    global OUT, PREVIEW, BUILD, PW, SESSION
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Генератор картинок GitHub-аккаунта (подробности — в docstring build.py).")
    ap.add_argument("--out", type=Path, default=GEN / "out", help="каталог вывода (по умолчанию ./out рядом с build.py)")
    ap.add_argument("--only", default="", help="собрать только файлы, в имени которых есть эта подстрока")
    ap.add_argument("--preview", action="store_true", help="отрендерить README из --out через GitHub Markdown API")
    ap.add_argument("--preview-dir", type=Path, default=GEN / "preview", help="каталог превью (по умолчанию ./preview)")
    ap.add_argument("--playwright", default=os.environ.get("PLAYWRIGHT_CLI") or DEFAULT_PW,
                    help="Playwright CLI (по умолчанию $PLAYWRIGHT_CLI, иначе обёртка DSH)")
    ap.add_argument("--session", default=SESSION, help="имя сессии Playwright CLI (по умолчанию ghdesign)")
    ap.add_argument("--keep-build", action="store_true", help="не удалять промежуточные HTML/JS")
    a = ap.parse_args()

    OUT = a.out.resolve()
    PREVIEW = a.preview_dir.resolve()
    PW, SESSION = a.playwright, a.session
    if not (Path(PW).is_file() or shutil.which(PW)):
        raise SystemExit(f"Playwright CLI не найден: {PW}. Укажите --playwright или PLAYWRIGHT_CLI.")
    BUILD = Path(tempfile.mkdtemp(prefix="gh-assets-"))
    try:
        failed = render_all(a.only)
        if a.preview:
            print("Превью README (GitHub Markdown API)…")
            failed |= previews()
    finally:
        if a.keep_build:
            print("Промежуточные файлы:", BUILD)
        else:
            shutil.rmtree(BUILD, ignore_errors=True)
    if failed:
        print("СБОРКА С ОШИБКАМИ")
        sys.exit(1)
    print("Готово:", OUT)


def render_all(only: str) -> bool:
    write_fonts_css()
    a_profile()
    a_products()
    a_tender()
    a_dsh_screens()
    jobs = [j for j in JOBS if only in j["name"]]
    if not jobs:
        raise SystemExit(f"Нет файлов, подходящих под --only {only!r}")
    for j in jobs:
        Path(j["out"]).parent.mkdir(parents=True, exist_ok=True)
    print(f"Рендер {len(jobs)} изображений в {OUT}…")
    js = RENDER_JS.replace("__JOBS__", json.dumps(jobs, ensure_ascii=False)) \
        .replace("__MIN__", str(MIN_PX)).replace("__MINM__", str(MIN_PX_MONO))
    report = run_js(js, "render")
    failed = False
    for r, j in zip(report, jobs):
        p = Path(j["out"])
        note = optimize(p, j.get("photo", False))
        with Image.open(p) as im:
            size = im.size
        kb = p.stat().st_size / 1024
        flag = ""
        if r["errs"]:
            failed = True
            flag = "  <-- " + "; ".join(r["errs"][:6])
        if kb * 1024 > MAX_BYTES:
            flag += "  (>500 KB)"
        ms = f'min {r["minSeen"]}px@{j["display"]}' if r["minSeen"] else ""
        print(f'  {r["name"]:58} {size[0]:>4}×{size[1]:<4} {kb:6.0f} KB {note:9} {ms}{flag}')
    return failed


if __name__ == "__main__":
    main()