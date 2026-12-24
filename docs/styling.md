# Styling

**English** · [繁體中文](styling.zh-TW.md)

Start with the parameters. Use your own CSS when they do not reach far enough, and change gridline-style when the change should apply to everything built on Gridline.

## Accent colour

```toml
[params]
  accent = "#0f766e"
  accentDark = "#5eead4"
```

Set both. `accent` applies in light mode and `accentDark` in dark mode; with only the first, dark mode stays blue. Hover, tint and band colours are derived from them.

The accent is used for links and for text on buttons, so check its contrast: at least 4.5:1 against `#f5f5f0` and against white in light mode, and against `#111216` in dark mode.

## Light and dark

With `colorScheme = "auto"` the site follows the reader's system and shows a toggle. The reader's choice is kept in their browser, under `gridline-theme`. `"light"` or `"dark"` locks the site and removes the toggle.

CSS of your own has to cover both ways a page can be dark, the system setting and the toggle:

```css
:root { --canvas: #faf8f3; }

@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) { --canvas: #14120f; }
}
:root[data-theme="dark"] { --canvas: #14120f; }
```

## Fonts

| | Titles | Text and interface | Code and small labels |
| --- | --- | --- | --- |
| English | IBM Plex Serif | IBM Plex Sans | Lilex |
| Traditional Chinese | Noto Serif TC | IBM Plex Sans TC | Lilex, with Chinese in IBM Plex Sans TC |

**Web fonts are off by default.** Readers see these faces only if they have them installed, and otherwise a system font such as Georgia or PingFang TC. To load them:

```toml
[params]
  webFonts = true
```

- Browsers download only the slices with characters the page uses. A Chinese page still needs about 1.2 to 1.7 MB on a first visit; later pages reuse most of it.
- IBM Plex Sans TC is served from your own site. The rest come from Google Fonts, so readers' browsers contact Google. Keep this off if your privacy rules forbid that.
- On the first page of a visit, text shows in a system font and then changes; later pages do not flash.
- A language gets the Chinese fonts when its key starts with `zh`.

### Use other fonts

Leave `webFonts` off, load your fonts [in the head](#your-own-css-and-head-content) and set the variables. Chinese pages have their own, more specific, rule:

```css
@font-face {
  font-family: "My Sans";
  src: url("/fonts/my-sans.woff2") format("woff2");
  font-display: swap;
}

:root { --body: "My Sans", system-ui, sans-serif; }
:root:lang(zh) { --body: "My Sans", "PingFang TC", "Microsoft JhengHei", sans-serif; }
```

`--display` is for titles, `--body` for text, `--mono` for small labels and `--code-font` for code.

## Your own CSS and head content

`layouts/_partials/extend-head.html` in your site is added at the end of `<head>`, after the theme's CSS. Use it for analytics, verification tags and styles.

Put the CSS in `assets/css/site.css` and load it from there:

```go-html-template
{{ with resources.Get "css/site.css" }}
  {{ $css := . | minify | fingerprint }}
  <link rel="stylesheet" href="{{ $css.RelPermalink }}" integrity="{{ $css.Data.Integrity }}">
{{ end }}
```

Change variables before you write new rules. They are all in [`tokens.css`](../assets/css/gridline/tokens.css); the ones you are most likely to want:

| Variable | What it sets |
| --- | --- |
| `--canvas`, `--surface`, `--paper` | Page, raised and white backgrounds |
| `--ink`, `--ink-2`, `--muted` | Main, secondary and quiet text |
| `--line`, `--line-strong`, `--grid` | Construction lines and the background grid |
| `--max` | Width of the frame, 1120px. Keep it a multiple of `--grid-size` (40px) so the grid meets the rails |
| `--display`, `--body`, `--mono`, `--code-font` | Fonts |

Diagrams have variables of their own, `--pele-*`, set in [`diagram.css`](../assets/css/gridline/diagram.css). Override them on the same selector:

```css
.mermaid-diagram, .diagram-viewer-canvas { --pele-series-2: #0f766e; }
```

## Replace a part of the theme

A file in your site wins over the theme's file at the same path. Copy the original and edit the copy:

| To change | Copy to your site |
| --- | --- |
| Footer | `layouts/_partials/footer.html` |
| Closing block of posts | `layouts/_partials/cta.html` |
| Icons | `static/favicon.svg`, `favicon.png`, `apple-touch-icon.png` |
| A whole CSS module | `assets/css/gridline/<module>.css` |

A copy no longer gets the theme's updates, so prefer variables and `extend-head.html`. Do not edit files inside `themes/hugo-gridline`; an update would conflict with them.

## Where the styles come from

The files in `assets/css/gridline/` and `assets/js/gridline/` are written in the design system, [gridline-style](https://github.com/rubinette/gridline-style), and copied here by a script. So are the icons, the logos in `images/` and the font files in `static/fonts/`. The first line of each CSS and JS file names the version it came from.

This matters only when you work on the theme itself. With both repositories side by side:

1. Edit `src/css` or `src/js` in gridline-style, then build, test and commit there:

   ```sh
   python3 scripts/build.py
   python3 -m unittest discover -s scripts/tests
   ```

2. In hugo-gridline, copy the changes over and look at the example site:

   ```sh
   python3 scripts/sync-gridline-style.py
   python3 scripts/check.py
   hugo server -s exampleSite
   ```

3. Commit and push here. Once the checks pass, [release a version](#checks-and-releases), then update the theme in each site that uses it ([how](installation.md#1-add-the-theme)).

`--from <path>` or `$GRIDLINE_STYLE` points to a gridline-style somewhere else. `--check` changes nothing and reports whether the two match. The script overwrites hand edits and removes files it does not know from those folders.

Templates, interface text and `hugo.toml` belong to this repository. Edit them here.

### Checks and releases

`scripts/check.py` builds the example site and the configurations in [Installation](installation.md), and fails on Hugo warnings, broken links and missing anchors. GitHub Actions runs it on every push with the oldest supported Hugo and a recent one. It also confirms that the synced files match gridline-style, and opens each kind of page at three widths in light and dark (`.github/workflows/check.yml`).

To release, wait for the checks on `main` to pass, then push a tag such as `v0.2.0`. Never move a published tag: Go's module proxy keeps the first copy. While the version starts with 0, raise the middle number when sites need to change something to update, and the last number otherwise.

### Upgrade Pele

Put `lazy.js` and `chunks/` from the npm package's `dist/esm/`, together with its licence as `LICENSE.txt`, into `assets/lib/pele/<version>/`. Then change the version in `layouts/_partials/mermaid.html`.
