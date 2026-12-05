#!/usr/bin/env python3
"""Rebuild the self-hosted web fonts in this folder.

Requires: pip install fonttools brotli
Usage:    python3 fonts/build_fonts.py

Sources: the google/fonts repository at a pinned commit (COMMIT below).
Both families are under the SIL Open Font License 1.1; each folder keeps
its OFL.txt, which must stay next to the font files.

- EB Garamond: no Reserved Font Name. It is cut to single weights and to
  the Latin / Latin Extended ranges that Google Fonts uses, and keeps its
  name (OFL FAQ 2.6).
- Nanum Myeongjo: has Reserved Font Names ("Nanum", "NanumMyeongjo", ...).
  It is NOT subset or otherwise modified, only compressed to WOFF2, which
  lets it keep its name (OFL FAQ 2.2.1). Keep it that way: a subset would
  have to be renamed.

If you change the ranges here, update the matching unicode-range lines in
style.css.
"""
import io
import os
import urllib.parse
import urllib.request

from fontTools import subset
from fontTools.ttLib import TTFont, woff2
from fontTools.varLib import instancer

COMMIT = "ea38d571f5afd617cab890d5e86377c75ced3e99"  # google/fonts, 2026-12-03
RAW = f"https://raw.githubusercontent.com/google/fonts/{COMMIT}/ofl/"
HERE = os.path.dirname(os.path.abspath(__file__))

RANGES = {
    "latin": "U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, "
             "U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD",
    "latin-ext": "U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, "
                 "U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF",
}

# (folder, source file in google/fonts, weight, output name)
LATIN_FONTS = [
    ("eb-garamond", "ebgaramond/EBGaramond[wght].ttf", 400, "EBGaramond-Regular"),
    ("eb-garamond", "ebgaramond/EBGaramond[wght].ttf", 650, "EBGaramond-650"),  # between SemiBold and Bold
    ("eb-garamond", "ebgaramond/EBGaramond[wght].ttf", 700, "EBGaramond-Bold"),
    ("eb-garamond", "ebgaramond/EBGaramond-Italic[wght].ttf", 400, "EBGaramond-Italic"),
    ("eb-garamond", "ebgaramond/EBGaramond-Italic[wght].ttf", 700, "EBGaramond-BoldItalic"),
]
UNMODIFIED_FONTS = [
    ("nanum-myeongjo", "nanummyeongjo/NanumMyeongjo-Regular.ttf", "NanumMyeongjo-Regular"),
    ("nanum-myeongjo", "nanummyeongjo/NanumMyeongjo-Bold.ttf", "NanumMyeongjo-Bold"),
]
LICENSES = {
    "eb-garamond": "ebgaramond/OFL.txt",
    "nanum-myeongjo": "nanummyeongjo/OFL.txt",
}


def fetch(path):
    with urllib.request.urlopen(RAW + urllib.parse.quote(path)) as r:
        return r.read()


def codepoints(ranges):
    cps = set()
    for part in ranges.split(","):
        start, _, end = part.strip()[2:].partition("-")
        cps.update(range(int(start, 16), int(end or start, 16) + 1))
    return cps


def out_path(folder, name):
    os.makedirs(os.path.join(HERE, folder), exist_ok=True)
    return os.path.join(HERE, folder, name)


def build_latin(folder, source, weight, name):
    # recalcTimestamp=False keeps the source's timestamp, so rebuilding gives byte-identical files
    source_font = TTFont(io.BytesIO(fetch(source)), recalcTimestamp=False)
    instance = instancer.instantiateVariableFont(source_font, {"wght": weight})
    instance.recalcTimestamp = False
    buf = io.BytesIO()
    instance.save(buf)
    for range_name, ranges in RANGES.items():
        font = TTFont(io.BytesIO(buf.getvalue()), recalcTimestamp=False)
        options = subset.Options()
        options.name_IDs = ["*"]        # keep copyright and license fields
        options.name_languages = ["*"]
        options.notdef_outline = True
        subsetter = subset.Subsetter(options)
        subsetter.populate(unicodes=codepoints(ranges))
        subsetter.subset(font)
        font.flavor = "woff2"
        path = out_path(folder, f"{name}-{range_name}.woff2")
        font.save(path)
        print(f"{path}  {os.path.getsize(path) / 1024:.1f}KB")


def build_unmodified(folder, source, name):
    path = out_path(folder, f"{name}.woff2")
    woff2.compress(io.BytesIO(fetch(source)), path)   # compression only, font data unchanged
    print(f"{path}  {os.path.getsize(path) / 1024:.1f}KB")


def main():
    for args in LATIN_FONTS:
        build_latin(*args)
    for args in UNMODIFIED_FONTS:
        build_unmodified(*args)
    for folder, source in LICENSES.items():
        with open(out_path(folder, "OFL.txt"), "wb") as f:
            f.write(fetch(source))


if __name__ == "__main__":
    main()
