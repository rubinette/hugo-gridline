# Installation

**English** · [繁體中文](installation.zh-TW.md)

You need Hugo **0.158.0** or later; the standard edition is enough. Install the theme as a git submodule or as a Hugo module, then copy one of the configurations below.

## 1. Add the theme

### As a git submodule

```sh
hugo new site my-site
cd my-site
git init
git submodule add https://github.com/rubinette/hugo-gridline.git themes/hugo-gridline
git -C themes/hugo-gridline checkout v0.1.0
```

The last line picks a [released version](https://github.com/rubinette/hugo-gridline/tags). The `main` branch can change at any time.

Set `theme = "hugo-gridline"` in `hugo.toml`, as the configurations below do.

To update the theme, check out a newer version, look at your site, then commit:

```sh
git -C themes/hugo-gridline fetch --tags
git -C themes/hugo-gridline checkout <version>
git add themes/hugo-gridline
```

Someone who clones your site needs `git clone --recurse-submodules`, and so does the build server. Without it `themes/hugo-gridline` is empty.

### As a Hugo module

This needs [Go](https://go.dev/dl/) and git on every machine that builds the site.

```sh
hugo new site my-site
cd my-site
hugo mod init github.com/you/my-site
```

In `hugo.toml`, leave out the `theme` line and import the module instead:

```toml
[module]
  [[module.imports]]
    path = "github.com/rubinette/hugo-gridline"
```

The first build downloads the theme and records its version in `go.mod` and `go.sum`; commit both. It picks the latest released version and stays on it until you update:

```sh
hugo mod get -u github.com/rubinette/hugo-gridline
```

## 2. Configure the site

`hugo new site` creates a `hugo.toml`. Replace its contents with one of these. With the module install, swap the `theme` line for the `[module]` block above.

### One language

```toml
baseURL = "https://example.org/"
title = "My blog"
theme = "hugo-gridline"
locale = "en-US"

[params]
  mainSections = ["blog"]
  description = "What this blog is about."

[taxonomies]
  category = "categories"
  tag = "tags"
  author = "authors"

# Required. Hugo does not merge these two from a theme by default.
[markup]
  _merge = "deep"
[related]
  _merge = "deep"

[[menus.main]]
  name = "Blog"
  pageRef = "/blog"
  weight = 10
```

For a site only in Traditional Chinese, use `locale = "zh-Hant-TW"` and add these two lines beside it:

```toml
defaultContentLanguage = "zh-tw"
hasCJKLanguage = true
```

### English and Traditional Chinese

```toml
baseURL = "https://example.org/"
theme = "hugo-gridline"
defaultContentLanguage = "en"
hasCJKLanguage = true

[params]
  mainSections = ["blog"]

[taxonomies]
  category = "categories"
  tag = "tags"
  author = "authors"

# Required. Hugo does not merge these two from a theme by default.
[markup]
  _merge = "deep"
[related]
  _merge = "deep"

[languages.en]
  locale = "en-US"
  label = "EN"
  title = "My blog"
  contentDir = "content/en"
  weight = 1
  [languages.en.params]
    description = "What this blog is about."
  [[languages.en.menus.main]]
    name = "Blog"
    pageRef = "/blog"
    weight = 10

[languages.zh-tw]
  locale = "zh-Hant-TW"
  label = "中文"
  title = "我的部落格"
  contentDir = "content/zh-tw"
  weight = 2
  [languages.zh-tw.params]
    description = "這個部落格在寫什麼。"
  [[languages.zh-tw.menus.main]]
    name = "部落格"
    pageRef = "/blog"
    weight = 10
```

### If you leave out the required lines

- **`[markup] _merge`**: code uses Hugo's default colours instead of the theme's, standalone images have no frame or caption, and line breaks inside Chinese paragraphs turn into spaces.
- **`[related] _merge`**: related posts use Hugo's own matching instead of tags first, then categories.
- **`author = "authors"`**: avatars and the author list disappear, author pages list no posts, and bylines show the raw value from the front matter.

## 3. Write the first post

Delete the `archetypes/default.md` that `hugo new site` made, so that new posts start from the theme's template. Then:

```sh
hugo new content blog/first-post/index.md     # bilingual: content/en/blog/first-post/index.md
hugo server -D
```

New posts are drafts. `-D` shows them locally; set `draft: false` to publish.

## 4. Before you publish

- [ ] Set `baseURL` to the real address
- [ ] Set [`monogram`](configuration.md#site-identity), the letter in the brand box
- [ ] Put your own `favicon.svg`, `favicon.png` (32 px) and `apple-touch-icon.png` (180 px) in `static/`; the defaults are the Gridline mark
- [ ] Set [`images`](configuration.md#sharing), the 1200 × 630 social preview
- [ ] Decide on [web fonts](styling.md#fonts), which are off by default

## Run the example site

```sh
git clone https://github.com/rubinette/hugo-gridline.git
cd hugo-gridline
hugo server -s exampleSite
```

`exampleSite/themes/hugo-gridline` is a symlink to the repository root, so this works whatever the cloned folder is called. On Windows, if git does not create symlinks (`core.symlinks`), name the folder `hugo-gridline` and run `hugo server -s exampleSite --themesDir ../..` instead.

The content is a fictional blog for a team called Orbitline. Copy the configuration, not the posts.

Next: [Configuration](configuration.md) · [Writing](writing.md)
