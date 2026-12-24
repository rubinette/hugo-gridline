# Languages

**English** · [繁體中文](languages.zh-TW.md)

The theme has interface text in English and Traditional Chinese. [Installation](installation.md#english-and-traditional-chinese) has a bilingual configuration to copy.

## The settings of a language

```toml
[languages.zh-tw]
  locale = "zh-Hant-TW"
  label = "中文"
  title = "我的部落格"
  contentDir = "content/zh-tw"
  weight = 2
```

| Setting | What it does here |
| --- | --- |
| the key, `zh-tw` | Selects the interface text (`i18n/zh-tw.toml`) and the address (`/zh-tw/`). A key that starts with `zh` also loads the Chinese web fonts |
| `locale` | The page's `lang` attribute, which selects Chinese type and line breaking, and the language tags for search engines and social cards |
| `label` | The text of the language link in the header |
| `contentDir` | Where this language's content lives |

**Use exactly `zh-tw` as the key.** With `zh`, `zh-hant` or `zh-hk`, Hugo does not find the Chinese text: labels appear in the default language, or stay blank if this is the default language. If you need another key, copy the theme's `i18n/zh-tw.toml` to `i18n/<key>.toml` in your site.

The language in `defaultContentLanguage` sits at the root of the site and the others in their own folders. To give the default one a folder too, set `defaultContentLanguageInSubdir = true`.

## Translate content

Give both versions the same path and Hugo pairs them:

```
content/en/blog/first-post/index.md
content/zh-tw/blog/first-post/index.md
```

The header link then goes from one to the other. On a page with no translation it goes to the other language's home page.

Do the same for authors and categories, keeping the front matter values identical in every language and translating only the title:

```
content/en/categories/engineering/_index.md       title: Engineering
content/zh-tw/categories/engineering/_index.md    title: 工程
```

Posts in both languages then use `categories: [engineering]`.

In Markdown, link to a page without the language: `[text](/blog/first-post/)` goes to the reader's own version.

Set `description`, `images`, `hero`, `headerButton` and `cta` under `[languages.<key>.params]`, and the menus under `[languages.<key>.menus]`.

## Change interface text

Add only the keys you want to change to `i18n/en.toml` or `i18n/zh-tw.toml` in your site; the theme supplies the rest. The full list is in [`i18n/en.toml`](../i18n/en.toml).

```toml
related_posts = "Keep reading"
date_medium = "2 Jan 2006"
date_long = "2 January 2006"
```

`date_medium` is used in lists and `date_long` on the post. Write them as [Go layouts](https://gohugo.io/functions/time/format/): the date is always January 2, 2006.

## Add a language

1. Copy the theme's `i18n/en.toml` to `i18n/<key>.toml` in your site and translate every value. A key you leave out appears in the default language.
2. Add `[languages.<key>]` with the settings above.
3. For Japanese or Korean, set `hasCJKLanguage = true` and [choose fonts](styling.md#use-other-fonts); the theme's font lists cover Latin and Traditional Chinese only.
