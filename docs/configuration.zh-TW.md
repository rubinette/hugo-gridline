# 設定

[English](configuration.md) · **繁體中文**

這一頁的設定都寫在網站的 `hugo.toml`。佈景主題的預設值在[它自己的 `hugo.toml`](../hugo.toml)，以你的設定為準。完整可用的範例見 [`exampleSite/hugo.toml`](../exampleSite/hugo.toml)。

多語系網站把需要翻譯的文字放在 `[languages.<語言代碼>.params]`，它會覆寫該語言的 `[params]`。見[多語系](languages.zh-TW.md)。

## 參數

以下都寫在 `[params]` 底下。

### 網站識別

| 參數 | 預設 | 作用 |
| --- | --- | --- |
| `description` | 無 | `hero` 沒有副標時的首頁副標，也是頁面沒有自己的描述時的 meta description |
| `monogram` | `title` 的第一個字 | 品牌方框裡的字（頁首、頁尾、沒有封面的卡片） |
| `author` | 無 | 文章沒有寫作者時的署名，可以是文字或清單 |

頁尾那行文字來自 Hugo 最上層的 `copyright`，可以用 Markdown。沒有設定時顯示 ©、今年年份和網站標題。

### 首頁

| 參數 | 預設 | 作用 |
| --- | --- | --- |
| `mainSections` | 頁面最多的 section | 哪些 section 算部落格，例如 `["blog"]`。其他地方的頁面使用一般頁面版型 |
| `hero.title` | 網站標題 | 大標題 |
| `hero.subtitle` | `description` | 大標題下面那行 |
| `hero.eyebrow` | 無 | 大標題上方的小標籤。除非說了標題沒說的事，否則不要加 |
| `featuredCount` | `3` | 精選列的卡片數量 |
| `featuredRow` | `"latest"` | `"latest"` 放最新文章；`"featured"` 先放 `featured: true` 的文章 |

精選列出現在首頁和部落格列表的第一頁，至少要有三篇文章。每頁文章數由 Hugo 的 `pagination.pagerSize` 決定。

### 文章

| 參數 | 預設 | 作用 |
| --- | --- | --- |
| `showReadingTime` | `true` | 日期旁的閱讀時間 |
| `showToc` | `true` | 目錄，文章有兩個以上的標題時顯示 |
| `showRelated` | `true` | 文末三篇相關文章 |
| `cta.title` | 無 | 文末的行動呼籲區塊。沒有 `[params.cta]` 就不顯示 |
| `cta.text` | 無 | 標題下的一句話。沒有新資訊就不要加 |
| `cta.buttons` | 無 | 按鈕清單，每個有 `label`、`url`，主要按鈕加 `primary = true` |

個別文章可以在 [front matter](writing.zh-TW.md#front-matter) 關閉目錄、相關文章或結尾區塊。

### 頁首

| 參數 | 預設 | 作用 |
| --- | --- | --- |
| `headerButton.label`、`headerButton.url` | 無 | 頁首右側的實心按鈕 |

### 外觀

| 參數 | 預設 | 作用 |
| --- | --- | --- |
| `colorScheme` | `"auto"` | `"auto"` 跟隨讀者的系統並顯示切換按鈕；`"light"` 或 `"dark"` 鎖定 |
| `accent` | `#315cf4` | 淺色模式的強調色 |
| `accentDark` | `#7e9bff` | 深色模式的強調色。改了 `accent` 就要一起改 |
| `webFonts` | `false` | 載入網路字型。舊名 `googleFonts` 仍可使用 |

詳細說明見[樣式](styling.zh-TW.md)。

### 分享

| 參數 | 預設 | 作用 |
| --- | --- | --- |
| `images` | 無 | 頁面沒有自己的預覽圖時使用。格式是清單，只取第一個：放在 `static/` 或 `assets/` 的 1200 × 630 PNG／JPG，或完整網址 |
| `social.twitter` | 無 | X 卡片上的網站帳號，寫成 `twitter` 也可以 |

頁面的預覽圖依序採用：front matter 的 `images`、PNG 或 JPG 封面、網站的 `images`。放在 `assets/` 或文章資料夾裡的圖會裁成 1200 × 630，放在 `static/` 的圖直接使用。

### 範例

```toml
[params]
  mainSections = ["blog"]
  monogram = "工"
  description = "做小工具的筆記。"
  images = ["og.png"]
  accent = "#0f766e"
  accentDark = "#5eead4"
  webFonts = true

  [params.hero]
    title = "工作室筆記"
    subtitle = "做小工具的筆記。"

  [params.headerButton]
    label = "訂閱"
    url = "/index.xml"

  [params.cta]
    title = "每篇新文章，第一時間送到你的閱讀器"
    [[params.cta.buttons]]
      label = "以 RSS 訂閱"
      url = "/index.xml"
      primary = true
    [[params.cta.buttons]]
      label = "關於"
      url = "/about/"
```

按鈕網址從網站根目錄寫起，不含語言：`/about/` 在中文頁面會變成 `/zh-tw/about/`。網站放在子目錄時，也會自動加上 `baseURL` 裡的路徑。

## 選單

`menus.main` 是頁首導覽，只有一層，巢狀項目不會顯示。目前所在的頁面或 section 會自動標示。

`menus.footer` 組成頁尾欄位。有 `identifier` 的項目是欄位標題，以它為 `parent` 的項目是底下的連結：

```toml
[[menus.main]]
  name = "部落格"
  pageRef = "/blog"
  weight = 10
[[menus.main]]
  name = "關於"
  pageRef = "/about"
  weight = 20

[[menus.footer]]
  name = "閱讀"
  identifier = "read"
  weight = 10
[[menus.footer]]
  name = "全部文章"
  pageRef = "/blog"
  parent = "read"
  weight = 1
[[menus.footer]]
  name = "分類"
  pageRef = "/categories"
  parent = "read"
  weight = 2
[[menus.footer]]
  name = "GitHub"
  url = "https://github.com/you"
  parent = "read"
  weight = 3
```

自己的頁面用 `pageRef`，外部網站用 `url`。多語系網站要分語言設定選單，寫成 `[[languages.zh-tw.menus.main]]`。

寬度 820px 以下，主選單會收進「選單」按鈕。

## 分類與作者的網址

預設分類在 `/categories/<名稱>/`，作者在 `/authors/<名稱>/`。要像示範站台一樣放在部落格底下：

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

請用 `:contentbasename`，不要用 `:slug`，否則中文標題會變成網址。

## 值得知道的 Hugo 設定

| 設定 | 用途 |
| --- | --- |
| `hasCJKLanguage = true` | 正確計算中日韓字數，閱讀時間和摘要才會準 |
| `enableGitInfo = true` | 「更新於」日期取自 git，比文章日期晚超過一天才顯示 |
| `enableRobotsTXT = true` | 產生 `robots.txt` |
| `[markup.tableOfContents]` | `startLevel` 和 `endLevel` 決定目錄收錄哪幾級標題（佈景主題設為 2 到 3） |
| `[markup.goldmark.renderer] unsafe = true` | 允許 Markdown 裡的原始 HTML，否則 Hugo 會略過 |
