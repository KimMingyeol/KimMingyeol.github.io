# Mingyeol Kim Webpage

Source of https://mingyeol.com. GitHub Pages builds it with Jekyll on every push to `main`.

[Link to Design Reference](https://codepen.io/mikestreety/pen/yVNNNm)

## Editing the tabs

Each tab is one Markdown file in `_tabs/`. The block at the top sets the tab's name and position:

```markdown
---
title: About   # name on the tab
order: 1       # tabs are shown from the smallest number; the first one is open on load
---

# Title

## Subtitle

Body text. Separate paragraphs with a blank line.
[Links](https://example.com), **bold** and *italic* work too.

![Description of the photo](resource/photo.webp)
```

| Type | How to write it |
|---|---|
| Title | `# Title` on its own line |
| Subtitle | `## Subtitle` on its own line |
| Body | Plain text. A blank line starts a new paragraph |
| Photo | `![description](resource/file.webp)` on its own line. Put the file in `resource/`. The description is read aloud by screen readers and shown if the photo fails to load |

- The four types can come in any order, as often as needed. A tab can start with body text or a photo instead of a title.
- Photos fill the tab's width and are never cropped. To crop the sides on narrow screens and keep a minimum height instead (like the About photo), add `{: .crop}` right after the photo: `![description](resource/file.webp){: .crop}`.
- Optional, for photos: adding the pixel size, as in `{: width="2000" height="1309"}`, keeps the text below from jumping while the photo loads.
- Punctuation is typeset automatically: `"` and `'` become curly quotes (“ ” ‘ ’), `...` becomes …, `--` becomes – and `---` becomes —. To keep a character as typed, put a backslash before it: `\"`, `\'`, `\...`, `\-\-`.
- To hide something without deleting it, wrap it in `<!--` and `-->`, e.g. `<!-- ![description](resource/file.webp) -->`. It is not shown, and a hidden photo is not downloaded.
- To add a tab, add a `.md` file to `_tabs/` (any name; it is not shown on the site); to remove one, delete its file.

## Previewing locally

Jekyll is needed (`gem install jekyll`). In this folder run

```
jekyll serve
```

and open http://127.0.0.1:4000. The page rebuilds when a file is saved; reload the browser to see it.
GitHub Pages uses an older Jekyll than `gem install` gives, but for this site the output is the same.

Fonts: see `fonts/README.md`.
