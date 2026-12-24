# 多語系

[English](languages.md) · **繁體中文**

佈景主題內建英文與繁體中文的介面文字。[安裝](installation.zh-TW.md#英文與繁體中文)有可以直接複製的雙語設定。

## 一個語言的設定

```toml
[languages.zh-tw]
  locale = "zh-Hant-TW"
  label = "中文"
  title = "我的部落格"
  contentDir = "content/zh-tw"
  weight = 2
```

| 設定 | 在這裡的作用 |
| --- | --- |
| 語言代碼 `zh-tw` | 決定介面文字（`i18n/zh-tw.toml`）和網址（`/zh-tw/`）。`zh` 開頭的代碼也會載入中文網路字型 |
| `locale` | 頁面的 `lang` 屬性，中文字型和斷行規則由它決定，也用在搜尋引擎和社群卡片的語言標記 |
| `label` | 頁首語言連結的文字 |
| `contentDir` | 這個語言的內容放在哪裡 |

**語言代碼一定要寫 `zh-tw`。** 寫成 `zh`、`zh-hant` 或 `zh-hk` 時，Hugo 找不到中文文字，標籤會改用預設語言；如果它本身就是預設語言，標籤會是空白。一定要用別的代碼的話，把佈景主題的 `i18n/zh-tw.toml` 複製到網站的 `i18n/<代碼>.toml`。

`defaultContentLanguage` 指定的語言放在網站根目錄，其他語言各有自己的資料夾。想讓預設語言也有資料夾，設定 `defaultContentLanguageInSubdir = true`。

## 翻譯內容

兩個版本用相同的路徑，Hugo 就會配對：

```
content/en/blog/first-post/index.md
content/zh-tw/blog/first-post/index.md
```

頁首的語言連結會在兩篇之間切換。沒有譯文的頁面會連到另一個語言的首頁。

作者和分類也一樣，front matter 裡的值在各語言保持相同，只翻譯標題：

```
content/en/categories/engineering/_index.md       title: Engineering
content/zh-tw/categories/engineering/_index.md    title: 工程
```

這樣兩種語言的文章都寫 `categories: [engineering]`。

在 Markdown 裡連到站內頁面時不用寫語言：`[文字](/blog/first-post/)` 會連到讀者目前語言的版本。

`description`、`images`、`hero`、`headerButton` 和 `cta` 放在 `[languages.<代碼>.params]`，選單放在 `[languages.<代碼>.menus]`。

## 修改介面文字

在網站的 `i18n/zh-tw.toml` 或 `i18n/en.toml` 只寫要改的項目，其餘沿用佈景主題的文字。完整清單見 [`i18n/zh-tw.toml`](../i18n/zh-tw.toml)。

```toml
related_posts = "繼續閱讀"
date_medium = "2006/1/2"
date_long = "2006 年 1 月 2 日"
```

`date_medium` 用在列表，`date_long` 用在文章頁。格式是 [Go 的日期寫法](https://gohugo.io/functions/time/format/)，一律用 2006 年 1 月 2 日這一天來示範。

## 新增語言

1. 把佈景主題的 `i18n/en.toml` 複製到網站的 `i18n/<代碼>.toml`，翻譯每一個值。漏掉的項目會顯示預設語言的文字。
2. 加上 `[languages.<代碼>]` 和上面那些設定。
3. 日文或韓文要設定 `hasCJKLanguage = true`，並[自行選擇字型](styling.zh-TW.md#換成其他字型)；佈景主題的字型只涵蓋拉丁字母和繁體中文。
