# Web fonts

Self-hosted, so visitors' browsers only talk to this site (no Google Fonts requests).

| Folder | Font | License | What is served |
|---|---|---|---|
| `cormorant-garamond/` | Cormorant Garamond | SIL OFL 1.1 | Bold (700), cut to Latin / Latin Extended |
| `eb-garamond/` | EB Garamond | SIL OFL 1.1 | Regular, Bold, Italic, cut to Latin / Latin Extended |
| `nanum-myeongjo/` | Nanum Myeongjo | SIL OFL 1.1, with Reserved Font Names | Regular, Bold: unmodified, only compressed to WOFF2 |

Each folder's `OFL.txt` holds the copyright notice and the license. Keep it next to the font files when copying or moving them. These fonts stay under the OFL even if the rest of this repository is given another license.

Nanum Myeongjo has Reserved Font Names, so it must not be subset or edited while it keeps its name.

`build_fonts.py` regenerates every file from a pinned google/fonts commit:

```
pip install fonttools brotli
python3 fonts/build_fonts.py
```
