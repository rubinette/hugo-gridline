<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/lockup-dark.svg">
  <img src="images/lockup.svg" alt="Gridline" width="198" height="48">
</picture>

# Gridline

**English** · [繁體中文](README.zh-TW.md)

A grid-led editorial blog theme for Hugo: hairline construction lines, serif display type, mono metadata and one electric-blue accent, in light and dark. It is the Hugo theme of the [Gridline](https://github.com/rubinette/gridline-style) design system. The page structure is inspired by [zed.dev/blog](https://zed.dev/blog) (grid hero → featured cards → category rail beside a compact post list; an "On this page" column on posts). The visual system and the code are original: the theme contains no Zed trademarks, logos or assets and is not affiliated with Zed Industries.

![The example site's blog home in English, light mode](images/screenshot.png)

![The same page in Traditional Chinese, dark mode](images/screenshot-zh-tw.png)

## Features

- **Blog home**: grid hero, three featured cards (the latest posts), category and author rail, compact post list grouped by year, pagination
- **Posts**: category eyebrow, author avatars, date and reading time, a table of contents that highlights the current section as you scroll, a "See also" links box, tags, older / newer post links, related posts and a closing call to action
- **Prose**: code blocks with a language label and copy button, Markdown alerts (`> [!NOTE]` and friends), line highlights and line numbers, framed figures with captions, horizontally scrolling tables, task and definition lists, quotes with an attribution, footnotes, `kbd` keys; the example site's "Anatomy of a post" shows them all
- **Mermaid diagrams**: rendered by [Pele](https://github.com/obsidianmd/pele), with colours and type that follow the theme and its light / dark mode, loaded only on pages that have a diagram
- **Light and dark**: follows the system with a toggle that remembers the choice, or lock either one
- **Multilingual**: English and Traditional Chinese interface strings built in, with each language's own date format (`Nov 10, 2026`, `2026年11月10日`); Chinese text uses CJK serif and sans faces, emphasis dots and strict line breaking
- **Sharing**: Open Graph and Twitter / X card tags with a 1200 × 630 preview image from the post, its cover or the site default; favicon and touch icon included
- **Responsive**: below 1080px the table of contents moves to the top of the article, below 880px the category rail becomes a chip list, below 820px the main menu folds behind a "Menu" button
- No external JavaScript dependencies; every page and link still works with JavaScript off

Requires Hugo **0.158.0** or later (for the `locale` / `label` language settings and the new template layout).

## Install

```sh
hugo new site my-site && cd my-site && git init
git submodule add https://github.com/rubinette/hugo-gridline.git themes/hugo-gridline
git -C themes/hugo-gridline checkout v0.1.0
```

Then copy a configuration from [Installation](docs/installation.md#2-configure-the-site), for one language or two. Do not skip its two `_merge = "deep"` lines: Hugo ignores the theme's code, image and Chinese line-break settings without them. The theme can also be installed as a Hugo module.

To see the theme first:

```sh
git clone https://github.com/rubinette/hugo-gridline.git
cd hugo-gridline
hugo server -s exampleSite
```

## Documentation

| | |
| --- | --- |
| [Installation](docs/installation.md) | Submodule or Hugo module, configurations to copy, first post, checks before publishing |
| [Configuration](docs/configuration.md) | Every parameter, menus, addresses |
| [Languages](docs/languages.md) | English and Traditional Chinese, translating content, changing interface text, adding a language |
| [Writing](docs/writing.md) | Front matter, authors, categories, text blocks, diagrams, shortcodes |
| [Styling](docs/styling.md) | Accent colour, light and dark, fonts, your own CSS, syncing from gridline-style |

## Brand and icons

Gridline is the name of the design system and of this theme (`hugo-gridline` when you mean the repository). The brand rules (name, mark, colour, type, voice) are in gridline-style's [BRAND.md](https://github.com/rubinette/gridline-style/blob/main/BRAND.md).

- **Your site is your brand.** The header, footer and card placeholders show your monogram (`params.monogram`), not the Gridline mark.
- **Icons.** The theme ships the Gridline mark as a default `favicon.svg` (follows light / dark), `favicon.png` (32 px) and `apple-touch-icon.png` (180 px). Put files with the same names in your site's `static/` to replace them.
- **Social preview.** Set `params.images` to a 1200 × 630 image. The example site's `exampleSite/assets/og/og.svg` follows the Gridline preview layout with the site's own monogram and name; copy it, change the text and export a PNG.
- The example content is about Orbitline, a **fictional** product; the footer and the first posts say so. Replace it all when you start your own site.

## License

MIT.

`assets/lib/pele/` contains [Pele](https://github.com/obsidianmd/pele) (MIT, © kepano). Its licence, together with that of the Lucide icons it uses (ISC), is kept in `assets/lib/pele/1.13.0/LICENSE.txt` and is published with the site alongside the diagrams.
