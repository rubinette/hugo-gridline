# Configuration

**English** · [繁體中文](configuration.zh-TW.md)

Everything here goes in your site's `hugo.toml`. The theme's defaults are in [its own `hugo.toml`](../hugo.toml); your values win. For a complete working file, see [`exampleSite/hugo.toml`](../exampleSite/hugo.toml).

On a multilingual site, put text that needs translating under `[languages.<key>.params]`. It overrides `[params]` for that language. See [Languages](languages.md).

## Parameters

All of these go under `[params]`.

### Site identity

| Parameter | Default | What it does |
| --- | --- | --- |
| `description` | none | Subtitle on the home page when `hero` has none, and the meta description of pages without their own |
| `monogram` | first letter of `title` | The letter in the brand box (header, footer, cards without a cover) |
| `author` | none | Byline for posts that name no author. Plain text, or a list |

The footer line comes from Hugo's top-level `copyright` setting, which accepts Markdown. Without it the footer shows © with the current year and the site title.

### Home page

| Parameter | Default | What it does |
| --- | --- | --- |
| `mainSections` | the section with the most pages | Sections that count as the blog, for example `["blog"]`. Pages elsewhere use the plain page layout |
| `hero.title` | site title | Large title |
| `hero.subtitle` | `description` | Line under it |
| `hero.eyebrow` | none | Small label above it. Leave it out unless it says something the title does not |
| `featuredCount` | `3` | Number of cards in the featured row |
| `featuredRow` | `"latest"` | `"latest"` shows the newest posts. `"featured"` puts posts with `featured: true` first |

The featured row appears on the first page of the home page and the blog section, once there are at least three posts. The number of posts per page is Hugo's `pagination.pagerSize`.

### Posts

| Parameter | Default | What it does |
| --- | --- | --- |
| `showReadingTime` | `true` | Reading time beside the date |
| `showToc` | `true` | Table of contents, on posts with two or more headings |
| `showRelated` | `true` | Three related posts at the end |
| `cta.title` | none | Closing block at the end of posts. Without `[params.cta]` there is no block |
| `cta.text` | none | A sentence under the title. Leave it out unless it adds something |
| `cta.buttons` | none | List of buttons, each with `label`, `url` and optionally `primary = true` |

A single post can turn off its table of contents, related posts or closing block in its [front matter](writing.md#front-matter).

### Header

| Parameter | Default | What it does |
| --- | --- | --- |
| `headerButton.label`, `headerButton.url` | none | Solid button at the right of the header |

### Appearance

| Parameter | Default | What it does |
| --- | --- | --- |
| `colorScheme` | `"auto"` | `"auto"` follows the reader's system and shows a toggle. `"light"` or `"dark"` locks it |
| `accent` | `#315cf4` | Accent colour in light mode |
| `accentDark` | `#7e9bff` | Accent colour in dark mode. Set it whenever you set `accent` |
| `webFonts` | `false` | Load the web fonts. `googleFonts` is the older name and still works |

Details are in [Styling](styling.md).

### Sharing

| Parameter | Default | What it does |
| --- | --- | --- |
| `images` | none | Social preview for pages without their own: a list whose first entry is used. 1200 × 630 PNG or JPG in `static/` or `assets/`, or a full URL |
| `social.twitter` | none | Site account for the X card. `twitter` works too |

A page's preview is the first of these that exists: `images` in its front matter, its PNG or JPG cover, the site's `images`. Files in `assets/` or the post's folder are cropped to 1200 × 630; files in `static/` are used as they are.

### Example

```toml
[params]
  mainSections = ["blog"]
  monogram = "M"
  description = "Notes on building small tools."
  images = ["og.png"]
  accent = "#0f766e"
  accentDark = "#5eead4"
  webFonts = true

  [params.hero]
    title = "From the workshop"
    subtitle = "Notes on building small tools."

  [params.headerButton]
    label = "Subscribe"
    url = "/index.xml"

  [params.cta]
    title = "Every new post, straight to your reader"
    [[params.cta.buttons]]
      label = "Subscribe via RSS"
      url = "/index.xml"
      primary = true
    [[params.cta.buttons]]
      label = "About"
      url = "/about/"
```

Write button addresses from the site root, without the language: `/about/` becomes `/zh-tw/about/` on Chinese pages, and the path in `baseURL` is added when the site lives in a subdirectory.

## Menus

`menus.main` is the header. It has one level; nested entries are not shown. The item for the current page or section is marked automatically.

`menus.footer` makes the footer columns. An entry with an `identifier` is a column heading, and entries that name it as `parent` are its links:

```toml
[[menus.main]]
  name = "Blog"
  pageRef = "/blog"
  weight = 10
[[menus.main]]
  name = "About"
  pageRef = "/about"
  weight = 20

[[menus.footer]]
  name = "Read"
  identifier = "read"
  weight = 10
[[menus.footer]]
  name = "All posts"
  pageRef = "/blog"
  parent = "read"
  weight = 1
[[menus.footer]]
  name = "Categories"
  pageRef = "/categories"
  parent = "read"
  weight = 2
[[menus.footer]]
  name = "GitHub"
  url = "https://github.com/you"
  parent = "read"
  weight = 3
```

Use `pageRef` for your own pages and `url` for other sites. On a multilingual site, define the menus per language, under `[[languages.en.menus.main]]` and so on.

Below 820px the main menu folds behind a "Menu" button.

## Addresses for categories and authors

By default categories live at `/categories/<name>/` and authors at `/authors/<name>/`. To keep them under the blog, as the example site does:

```toml
[permalinks]
  [permalinks.page]
    blog = "/blog/:contentbasename/"
  [permalinks.term]
    categories = "/blog/tagged/:contentbasename/"
    authors = "/blog/authors/:contentbasename/"
  [permalinks.taxonomy]
    categories = "/blog/tagged/"
    authors = "/blog/authors/"
```

Use `:contentbasename`, not `:slug`; otherwise a Chinese title ends up in the address.

## Hugo settings worth knowing

| Setting | Why |
| --- | --- |
| `hasCJKLanguage = true` | Counts Chinese, Japanese and Korean characters, so reading time and summaries are right |
| `enableGitInfo = true` | Takes the "Updated" date from git. It shows when it is more than a day after the post's date |
| `enableRobotsTXT = true` | Generates `robots.txt` |
| `[markup.tableOfContents]` | `startLevel` and `endLevel`: which headings the table of contents lists (2 to 3 in the theme) |
| `[markup.goldmark.renderer] unsafe = true` | Lets raw HTML in Markdown through. Hugo drops it otherwise |
