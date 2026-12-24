<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/lockup-dark.svg">
  <img src="images/lockup.svg" alt="Gridline" width="198" height="48">
</picture>

# Gridline

[English](README.md) · **繁體中文**

以構造線為骨架的 Hugo 部落格佈景主題：細線導軌、襯線標題、等寬中繼資料與單一電光藍，支援淺色與深色。它是 [Gridline](https://github.com/rubinette/gridline-style) 設計系統的 Hugo 佈景主題。版面結構參考 [zed.dev/blog](https://zed.dev/blog)（格線主視覺 → 精選卡片 → 分類欄 + 緊湊文章列表；文章頁右側「本頁內容」），視覺系統與程式碼皆為原創，不包含任何 Zed 的商標、標誌或素材，也與 Zed Industries 無關。

![示範站台的繁體中文部落格首頁，深色模式](images/screenshot-zh-tw.png)

![同一頁的英文版，淺色模式](images/screenshot.png)

## 功能

- **部落格首頁**：格線主視覺、三張精選卡片（最新文章）、左側分類與作者欄、依年份分組的緊湊文章列表、分頁
- **文章頁**：分類眉標、作者頭像、日期與閱讀時間、右側目錄（捲動時高亮目前段落）、延伸連結框、標籤、較舊／較新文章連結、相關文章、結尾行動呼籲
- **內文排版**：帶語言標籤與複製按鈕的程式碼區塊（可標示重點行與行號）、Markdown 提示框（`> [!NOTE]` 等）、帶說明文字的圖片框、表格橫向捲動、檢查表與定義清單、附出處的引言、註腳、`kbd` 按鍵；範例站的〈一篇文章的組成〉把它們全部排在一起
- **Mermaid 圖表**：以 [Pele](https://github.com/obsidianmd/pele) 渲染，顏色與字型跟著佈景主題和深淺色走，只在有圖表的頁面載入
- **深淺色**：跟隨系統並提供切換按鈕（記住偏好），或鎖定其中一種
- **多語系**：內建繁體中文與英文介面字串，日期依語言書寫（`2026年11月10日`、`Nov 10, 2026`）；中文排版使用 CJK 襯線／黑體字型、著重號、嚴格斷行
- **分享**：Open Graph 與 Twitter／X 卡片標籤，預覽圖（1200 × 630）依序取自文章設定、封面或站台預設；內附網站圖示與觸控圖示
- **響應式**：1080px 以下目錄收進文章頂端，880px 以下分類變成標籤列，820px 以下主選單收進「選單」按鈕
- 無外部 JavaScript 相依；未啟用 JavaScript 時所有內容與連結仍可使用

需求：Hugo **0.158.0** 以上（使用 `locale` / `label` 語言設定與新的範本目錄結構）。

## 安裝

```sh
hugo new site my-site && cd my-site && git init
git submodule add https://github.com/rubinette/hugo-gridline.git themes/hugo-gridline
git -C themes/hugo-gridline checkout v0.1.0
```

接著從[安裝](docs/installation.zh-TW.md#2-設定網站)複製一份設定檔，單一語言或雙語都有。裡面兩行 `_merge = "deep"` 不能省略，否則佈景主題的程式碼、圖片和中文換行設定都不會生效。也可以用 Hugo module 安裝。

想先看看成果：

```sh
git clone https://github.com/rubinette/hugo-gridline.git
cd hugo-gridline
hugo server -s exampleSite
```

## 文件

| | |
| --- | --- |
| [安裝](docs/installation.zh-TW.md) | 用 submodule 或 Hugo module 安裝、可直接複製的設定檔、第一篇文章、發布前確認 |
| [設定](docs/configuration.zh-TW.md) | 所有參數、選單、網址 |
| [多語系](docs/languages.zh-TW.md) | 英文與繁體中文、翻譯內容、修改介面文字、新增語言 |
| [寫作](docs/writing.zh-TW.md) | front matter、作者、分類、內文區塊、圖表、短代碼 |
| [樣式](docs/styling.zh-TW.md) | 強調色、深色模式、字型、自己的 CSS、從 gridline-style 同步 |

## 品牌與圖示

Gridline 是設計系統與本佈景主題的名稱（指程式庫時寫 `hugo-gridline`）。命名、標誌、色彩、字型與文案語氣等品牌規範，見 gridline-style 的 [BRAND.zh-TW.md](https://github.com/rubinette/gridline-style/blob/main/BRAND.zh-TW.md)。

- **你的網站是你的品牌。** 頁首、頁尾與卡片預留圖顯示的是你的字首標記（`params.monogram`），不是 Gridline 標誌。
- **圖示。** 佈景主題預設附上 Gridline 標誌：`favicon.svg`（跟著深淺色切換）、`favicon.png`（32 px）與 `apple-touch-icon.png`（180 px）。在網站的 `static/` 放同名檔案即可替換。
- **社群預覽圖。** 把 `params.images` 設為 1200 × 630 的圖片。示範站台的 `exampleSite/assets/og/og-zh-tw.svg` 依 Gridline 預覽圖版型，換上站台自己的字首標記與名稱；複製後改文字再匯出 PNG 即可。
- 示範內容裡的 Orbitline 是**虛構**產品，頁尾與前幾篇文章都有註明。建立自己的網站時請全部替換。

## 授權

MIT。

`assets/lib/pele/` 內含 [Pele](https://github.com/obsidianmd/pele)（MIT，© kepano），授權條款與其中引用的 Lucide 圖示（ISC）一併保留在 `assets/lib/pele/1.13.0/LICENSE.txt`，並會隨圖表一起發布到網站。
