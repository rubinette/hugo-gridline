# Writing

**English** · [繁體中文](writing.zh-TW.md)

Posts go in the blog section, `content/blog/`. Give each post its own folder with an `index.md`, so that its images live beside the text. To see every block in one article, open "Anatomy of a post" in the example site ([source](../exampleSite/content/en/blog/anatomy-of-a-post/index.md)).

## Front matter

Most posts need only these:

```yaml
---
title: A data model for many editors
date: 2026-11-10
description: One or two sentences for cards, search results and link previews.
authors: [lin-yu]
categories: [engineering]
tags: [collaboration, rust]
cover: cover.png
---
```

All the fields the theme reads:

| Field | What it does |
| --- | --- |
| `title`, `date` | Heading, order and year group |
| `description` | Card text, meta description and social preview text. Without it the start of the post is used |
| `lastmod` | Shows "Updated …" when it is more than a day after `date` |
| `authors` | Author page names, such as `lin-yu` |
| `categories` | The first is the label in lists; all of them show above the title |
| `tags` | Links at the end of the post, and the strongest signal for related posts |
| `subtitle` | A lead under the title |
| `cover` | Card image: a file in the post's folder or in `assets/`, or a URL. PNG and JPG become 1200 px wide WebP. It does not appear in the post itself. `image` works too |
| `images` | Social preview, a list whose first entry is used. Only needed when the cover is not the right picture. SVG and GIF do not work here |
| `featured` | `true` puts the post first in the featured row, when the site sets [`featuredRow = "featured"`](configuration.md#home-page) |
| `badge` | Replaces the category label in lists |
| `links` | A "See also" box beside the post: a list of `title` and `url` |
| `toc`, `related`, `cta` | `false` turns off the table of contents, related posts or the closing block on this post |

```yaml
links:
  - title: Roadmap
    url: /blog/roadmap/
  - title: Source code
    url: https://github.com/you/project
related: false
```

## Authors and categories

An author is a page at `content/authors/<name>/_index.md`. The folder name is what posts write in `authors`:

```yaml
---
title: Lin Yu
role: Editor core
avatar: avatar.jpg
---
Works on the text buffer, rendering and input latency.
```

| Field | What it does |
| --- | --- |
| `title` | Name in bylines, cards and lists |
| `role` | Shown above the name on the author page |
| `avatar` | A file in this folder or in `assets/`, or a URL. Without it the initials show |
| `initials` | Replaces the automatic initials (`Lin Yu` gives LY, `林語` gives 林) |

The text below the front matter is the introduction on the author page.

A category is a page at `content/categories/<name>/_index.md`, with a `title` and a `description`. Use plain lower-case names for the folders and put the display name in `title`.

An author or category without a page of its own still works; Hugo makes one, titled after the name.

## Other pages

A page outside the blog, such as `content/about.md`, uses a simpler layout: title, `description` as the lead, then the text. It has no byline, table of contents or related posts, and `eyebrow` adds a small label above the title.

A section other than the blog gets a plain list of its pages.

## Text blocks

### Code

````markdown
```rust {title="src/id.rs" hl_lines=[2] linenos=true}
struct Id(u64);
impl Id {}
```
````

`title` shows in the header strip; without it the language shows. `hl_lines` highlights lines, such as `[2]` or `["2-4"]`, and `linenos` adds line numbers. Every block has a copy button.

### Images

```markdown
![What the picture shows](diagram.png "The caption under the picture")
```

An image on its own line gets a frame, and its title becomes the caption, which accepts Markdown. An image inside a sentence stays inline. Files in the post's folder or in `assets/` get their width and height written into the page, so the text does not jump as they load.

### Callouts

```markdown
> [!NOTE]
> Something the reader should know.

> [!WARNING] Before you upgrade
> A title after the type replaces the default one.
```

The types are `NOTE`, `TIP`, `IMPORTANT`, `WARNING` and `CAUTION`.

### Quotes

```markdown
> Perfection is achieved when there is nothing left to take away.
>
> — Antoine de Saint-Exupéry
```

A last paragraph that starts with a dash becomes the attribution.

### Diagrams

````markdown
```mermaid {caption="How a post becomes a page"}
flowchart LR
    A[Markdown] --> B[Hugo] --> C[HTML]
```
````

[Pele](https://github.com/obsidianmd/pele) 1.13.0 draws the diagram in the browser and supports every Mermaid 12.1 type. There is nothing to set up: the files come with the theme, and only pages with a diagram load them, usually 10 to 20 small files.

- Colours and type follow the theme, including the light / dark switch and your accent colour.
- A button at the bottom right expands the diagram to the window, where it can be zoomed and dragged. Zoom buttons also appear in the page when a wide diagram had to shrink.
- A syntax error shows in place of the diagram with its line number. With JavaScript off, the source shows.

### Tables, lists and footnotes

Standard Markdown. Wide tables scroll sideways inside their own frame. Task lists (`- [x]`), definition lists (`: `) and footnotes (`[^1]`) are styled too.

Headings from the second level down get a link on hover. The table of contents lists the second and third levels.

## Shortcodes

### `kbd`

```
{{< kbd "⌘ K" >}}
```

Shows keys. A space separates them.

### `video`

```
{{< video src="demo.mp4" poster="demo.jpg" caption="Splitting a pane" >}}
```

| Parameter | What it does |
| --- | --- |
| `src` | A file in the post's folder, or a URL. Required |
| `poster` | Still image shown before playing: also a file in the folder or a URL |
| `caption` | Text under the video; accepts Markdown |
| `loop` | `loop="true"` plays the video at once, muted and repeating |

Hugo's built-in shortcodes, such as `youtube`, work too, but the theme does not style them.
