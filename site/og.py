#!/usr/bin/env python3
"""Render Open Graph share cards (1200x630 PNG) for every language and chapter.

    python site/og.py _site

Needs Pillow and a CJK-capable font (fonts-noto-cjk on Ubuntu). Optional: when
either is missing it prints a notice and exits 0, so local builds never fail.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

FONT_CANDIDATES = {
    "serif": ["/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc", "C:/Windows/Fonts/msyhbd.ttc",
              "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", "C:/Windows/Fonts/msyhbd.ttc"],
    "sans": ["/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", "C:/Windows/Fonts/msyh.ttc",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"],
    "mono": ["/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", "C:/Windows/Fonts/consola.ttf"],
}
PAPER, INK, INK2, RED, RULE = (246, 243, 236), (23, 22, 20), (87, 82, 74), (200, 67, 43), (216, 208, 192)
TTC_INDEX = {"en": 0, "ja": 0, "zh": 2}  # Noto CJK .ttc: 0=JP, 2=SC


def find(kind: str) -> str | None:
    return next((p for p in FONT_CANDIDATES[kind] if Path(p).exists()), None)


def main(out: Path) -> None:
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("og.py: Pillow not installed — skipping share images")
        return
    serif, sans, mono = find("serif"), find("sans"), find("mono")
    if not (serif and sans):
        print("og.py: no CJK font found — skipping share images")
        return
    from build import CHAPTER_FMT, LANGS, load_i18n
    from parse import build_catalogue

    cat = build_catalogue()
    t = load_i18n()
    counts = {}
    for x in cat.entries["en"]:
        counts[x.chapter] = counts.get(x.chapter, 0) + 1
    total = sum(1 for x in cat.entries["en"] if x.num)

    def font(path, size, lang):
        idx = TTC_INDEX.get(lang, 0) if path.endswith(".ttc") else 0
        try:
            return ImageFont.truetype(path, size, index=idx)
        except OSError:
            return ImageFont.truetype(path, size)

    def wrap(draw, text, f, width):
        lines, cur = [], ""
        tokens = text.split(" ") if " " in text and not any("\u3000" <= c <= "\u9fff" for c in text) else list(text)
        sep = " " if len(tokens) > 1 and len(tokens[0]) > 1 else ""
        for tok in tokens:
            trial = (cur + sep + tok) if cur else tok
            if draw.textlength(trial, font=f) <= width:
                cur = trial
            else:
                lines.append(cur)
                cur = tok
        if cur:
            lines.append(cur)
        return lines

    def card(path: Path, lang: str, kicker: str, title: str, sub: str, num: str | None) -> None:
        img = Image.new("RGB", (1200, 630), PAPER)
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, 1199, 629], outline=INK, width=2)
        d.line([60, 520, 1140, 520], fill=INK, width=2)
        # seal
        seal = Image.new("RGBA", (110, 110), (0, 0, 0, 0))
        sd = ImageDraw.Draw(seal)
        sd.rounded_rectangle([5, 5, 105, 105], radius=12, fill=RED)
        sd.text((55, 57), "鑑", font=font(serif, 64, "zh"), fill=PAPER, anchor="mm")
        img.paste(seal.rotate(5, resample=Image.BICUBIC, expand=False), (1040, 50), seal.rotate(5, resample=Image.BICUBIC))
        d.text((60, 72), kicker.upper(), font=font(mono if (mono and kicker.isascii()) else sans, 24, lang), fill=RED)
        size = 76 if len(title) < 28 else 62
        tf = font(serif, size, lang)
        y = 140
        for line in wrap(d, title, tf, 940)[:3]:
            d.text((60, y), line, font=tf, fill=INK)
            y += int(size * 1.22)
        sf = font(sans, 28, lang)
        for line in wrap(d, sub, sf, 1000)[:2]:
            d.text((60, y + 16), line, font=sf, fill=INK2)
            y += 40
        d.text((60, 548), f"{t[lang]['site_name']} {t[lang]['site_year']}", font=font(serif, 32, lang), fill=INK)
        d.text((1140, 552), "github.com/Zijian-Ni/awesome-ai-agents-2026", font=font(mono or sans, 20, lang), fill=INK2, anchor="ra")
        if num:
            d.text((1140, 470), num, font=font(serif, 120, lang), fill=RULE, anchor="rs")
        path.parent.mkdir(parents=True, exist_ok=True)
        img.save(path, optimize=True)

    for lang in LANGS:
        tl = t[lang]
        card(out / "og" / f"home.{lang}.png", lang, tl["hero_kicker"],
             tl["hero_title"].replace("<em>", "").replace("</em>", ""),
             f"{total} {tl['stat_listings']} · {len(cat.chapters)} {tl['stat_chapters']} · en / 中文 / 日本語", None)
        for i, cid in enumerate(cat.chapters, 1):
            ch = next(c for c in cat.langs[lang] if c.id == cid)
            card(out / "og" / f"{cid}.{lang}.png", lang, CHAPTER_FMT[lang].format(n=f"{i:02d}"),
                 ch.title, f"{counts.get(cid, 0)} {tl['stat_listings']}", f"{i:02d}")
    # PWA icon
    icon = Image.new("RGB", (512, 512), RED)
    ImageDraw.Draw(icon).text((256, 262), "鑑", font=font(serif, 330, "zh"), fill=PAPER, anchor="mm")
    icon.save(out / "icon-512.png", optimize=True)
    print(f"og.py: wrote {len(LANGS) * (len(cat.chapters) + 1)} share images")


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "_site"))
