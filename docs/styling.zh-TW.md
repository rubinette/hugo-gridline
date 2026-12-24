# 樣式

[English](styling.md) · **繁體中文**

先從參數下手；參數不夠用時再寫自己的 CSS；如果改動應該套用到所有 Gridline 作品，就改 gridline-style。

## 強調色

```toml
[params]
  accent = "#0f766e"
  accentDark = "#5eead4"
```

兩個都要設。`accent` 用在淺色模式，`accentDark` 用在深色模式；只設第一個的話，深色模式仍是藍色。滑過、淺底和色帶的顏色會自動推導。

連結和按鈕文字都會用到強調色，請確認對比：淺色模式對 `#f5f5f0` 和白色、深色模式對 `#111216`，都至少要 4.5:1。

## 深色模式

`colorScheme = "auto"` 會跟隨讀者的系統，並顯示切換按鈕。讀者的選擇存在瀏覽器的 `gridline-theme`。設為 `"light"` 或 `"dark"` 會鎖定配色，切換按鈕也會消失。

頁面變成深色有兩種途徑：系統設定和切換按鈕。自己寫的 CSS 兩種都要顧到：

```css
:root { --canvas: #faf8f3; }

@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) { --canvas: #14120f; }
}
:root[data-theme="dark"] { --canvas: #14120f; }
```

## 字型

| | 標題 | 內文與介面 | 程式碼與小標籤 |
| --- | --- | --- | --- |
| 英文 | IBM Plex Serif | IBM Plex Sans | Lilex |
| 繁體中文 | Noto Serif TC | IBM Plex Sans TC | Lilex，中文用 IBM Plex Sans TC |

**網路字型預設關閉。** 讀者的電腦裝了這些字型才看得到，否則會用系統字型，例如 Georgia 或蘋方。要載入的話：

```toml
[params]
  webFonts = true
```

- 瀏覽器只下載頁面用到的字所在的分片。中文頁第一次瀏覽仍需要約 1.2 到 1.7 MB，之後的頁面大多能重複使用。
- IBM Plex Sans TC 由你自己的網站提供，其他字型來自 Google Fonts，所以讀者的瀏覽器會連到 Google。隱私規範不允許的話請保持關閉。
- 每次造訪的第一頁會先用系統字型顯示再換字，之後的頁面不會閃動。
- 語言代碼以 `zh` 開頭，才會載入中文字型。

### 換成其他字型

保持 `webFonts` 關閉，在 [`<head>`](#自己的-css-與-head-內容) 載入字型，再設定變數。中文頁面另有一條優先順序較高的規則，要分開寫：

```css
@font-face {
  font-family: "My Sans";
  src: url("/fonts/my-sans.woff2") format("woff2");
  font-display: swap;
}

:root { --body: "My Sans", system-ui, sans-serif; }
:root:lang(zh) { --body: "My Sans", "PingFang TC", "Microsoft JhengHei", sans-serif; }
```

`--display` 是標題，`--body` 是內文，`--mono` 是小標籤，`--code-font` 是程式碼。

## 自己的 CSS 與 head 內容

網站裡的 `layouts/_partials/extend-head.html` 會加在 `<head>` 最後面，排在佈景主題的 CSS 之後。分析工具、驗證標籤和樣式都放這裡。

CSS 寫在 `assets/css/site.css`，再從這個檔案載入：

```go-html-template
{{ with resources.Get "css/site.css" }}
  {{ $css := . | minify | fingerprint }}
  <link rel="stylesheet" href="{{ $css.RelPermalink }}" integrity="{{ $css.Data.Integrity }}">
{{ end }}
```

先改變數，不夠再寫新規則。所有變數都在 [`tokens.css`](../assets/css/gridline/tokens.css)，最常用的是：

| 變數 | 作用 |
| --- | --- |
| `--canvas`、`--surface`、`--paper` | 頁面底色、浮起區塊和白底 |
| `--ink`、`--ink-2`、`--muted` | 主要、次要和安靜的文字 |
| `--line`、`--line-strong`、`--grid` | 構造線和背景格線 |
| `--max` | 版面寬度，1120px。請維持 `--grid-size`（40px）的倍數，格線才會對齊導軌 |
| `--display`、`--body`、`--mono`、`--code-font` | 字型 |

圖表有自己的變數 `--pele-*`，寫在 [`diagram.css`](../assets/css/gridline/diagram.css)，用同一個選擇器覆寫：

```css
.mermaid-diagram, .diagram-viewer-canvas { --pele-series-2: #0f766e; }
```

## 替換佈景主題的一部分

同一個路徑，網站裡的檔案優先於佈景主題的檔案。複製原檔後修改：

| 要改什麼 | 複製到網站的 |
| --- | --- |
| 頁尾 | `layouts/_partials/footer.html` |
| 文末的行動呼籲區塊 | `layouts/_partials/cta.html` |
| 圖示 | `static/favicon.svg`、`favicon.png`、`apple-touch-icon.png` |
| 整個 CSS 模組 | `assets/css/gridline/<模組>.css` |

複製出來的檔案不會再跟著佈景主題更新，所以優先用變數和 `extend-head.html`。不要直接改 `themes/hugo-gridline` 裡的檔案，更新時會衝突。

## 樣式的來源

`assets/css/gridline/` 和 `assets/js/gridline/` 的檔案寫在設計系統 [gridline-style](https://github.com/rubinette/gridline-style)，再用腳本複製過來。圖示、`images/` 裡的標誌和 `static/fonts/` 的字型檔也是。每個 CSS 和 JS 檔案的第一行都註明來源版本。

只有要修改佈景主題本身時才需要這一段。把兩個 repo 放在同一層資料夾：

1. 在 gridline-style 修改 `src/css` 或 `src/js`，然後建置、測試並提交：

   ```sh
   python3 scripts/build.py
   python3 -m unittest discover -s scripts/tests
   ```

2. 在 hugo-gridline 把改動複製過來，並檢查示範站台：

   ```sh
   python3 scripts/sync-gridline-style.py
   python3 scripts/check.py
   hugo server -s exampleSite
   ```

3. 在這裡提交並推送。檢查通過後[發布新版本](#檢查與發布)，再到每個使用它的網站更新佈景主題（[做法](installation.zh-TW.md#1-加入佈景主題)）。

gridline-style 放在別處時，用 `--from <路徑>` 或 `$GRIDLINE_STYLE` 指定。`--check` 不會改任何檔案，只回報兩邊是否一致。這個腳本會覆寫手動修改，也會刪除那些資料夾裡它不認得的檔案。

範本、介面文字和 `hugo.toml` 屬於這個 repo，直接在這裡改。

### 檢查與發布

`scripts/check.py` 會建置示範站台和[安裝](installation.zh-TW.md)裡的設定檔，遇到 Hugo 警告、失效連結或不存在的錨點就算失敗。每次推送時，GitHub Actions 會用最低支援版本和較新版本的 Hugo 各跑一次，也會確認同步過來的檔案與 gridline-style 一致，並以三種寬度、淺色與深色打開每一種頁面（`.github/workflows/check.yml`）。

要發布新版本時，等 `main` 的檢查通過，再推送 `v0.2.0` 這樣的標籤。已發布的標籤不要移動，因為 Go 的 module proxy 會保留第一次的內容。版本號以 0 開頭時，網站更新需要跟著修改就增加中間的數字，其他情況增加最後的數字。

### 升級 Pele

把 npm 套件 `dist/esm/` 裡的 `lazy.js` 和 `chunks/`，連同授權檔 `LICENSE.txt`，放進 `assets/lib/pele/<版本>/`，再更新 `layouts/_partials/mermaid.html` 裡的版本號。
