# 寫作

[English](writing.md) · **繁體中文**

文章放在部落格的 section，也就是 `content/blog/`。每篇文章用一個資料夾，裡面放 `index.md`，圖片就能和文字放在一起。想一次看到所有內文區塊，請開示範站台的〈一篇文章的組成〉（[原始檔](../exampleSite/content/zh-tw/blog/anatomy-of-a-post/index.md)）。

## Front matter

多數文章只需要這些：

```yaml
---
title: 多人編輯的資料模型
date: 2026-11-10
description: 一兩句話，用在卡片、搜尋結果和連結預覽。
authors: [lin-yu]
categories: [engineering]
tags: [協作, rust]
cover: cover.png
---
```

佈景主題會讀取的所有欄位：

| 欄位 | 作用 |
| --- | --- |
| `title`、`date` | 標題、排序與年份分組 |
| `description` | 卡片文字、meta description 和社群預覽文字。沒有寫就取文章開頭 |
| `lastmod` | 比 `date` 晚超過一天時顯示「更新於」 |
| `authors` | 作者頁的名稱，例如 `lin-yu` |
| `categories` | 第一個是列表上的標籤，全部都會顯示在標題上方 |
| `tags` | 文末的連結，也是挑選相關文章時最重要的依據 |
| `subtitle` | 標題下方的導言 |
| `cover` | 卡片圖片：文章資料夾或 `assets/` 裡的檔案，或網址。PNG 和 JPG 會轉成寬 1200 px 的 WebP。不會出現在文章內文。寫成 `image` 也可以 |
| `images` | 社群預覽圖，格式是清單，只取第一個。封面不適合當預覽圖時才需要。不能用 SVG 和 GIF |
| `featured` | 網站設定 [`featuredRow = "featured"`](configuration.zh-TW.md#首頁) 時，`true` 會讓文章排在精選列前面 |
| `badge` | 取代列表上的分類標籤 |
| `links` | 文章旁的「延伸連結」框，每項有 `title` 和 `url` |
| `toc`、`related`、`cta` | 設為 `false` 可關閉這篇的目錄、相關文章或結尾區塊 |

```yaml
links:
  - title: 路線圖
    url: /blog/roadmap/
  - title: 原始碼
    url: https://github.com/you/project
related: false
```

## 作者與分類

每位作者是一個頁面：`content/authors/<名稱>/_index.md`。資料夾名稱就是文章裡 `authors` 要寫的值：

```yaml
---
title: 林語
role: 編輯器核心
avatar: avatar.jpg
---
負責文字緩衝區、算繪與輸入延遲。
```

| 欄位 | 作用 |
| --- | --- |
| `title` | 署名、卡片和列表上的名字 |
| `role` | 顯示在作者頁的名字上方 |
| `avatar` | 這個資料夾或 `assets/` 裡的檔案，或網址。沒有就顯示縮寫 |
| `initials` | 取代自動產生的縮寫（`Lin Yu` 是 LY，`林語` 是 林） |

front matter 下面的文字是作者頁的簡介。

分類也是頁面：`content/categories/<名稱>/_index.md`，可以寫 `title` 和 `description`。資料夾用簡單的小寫英文命名，顯示名稱寫在 `title`。

沒有建立頁面的作者或分類也能用，Hugo 會自動產生，並以名稱當標題。

## 其他頁面

部落格以外的頁面，例如 `content/about.md`，使用較簡單的版型：標題、以 `description` 當導言，接著是內文。沒有署名、目錄和相關文章。加上 `eyebrow` 會在標題上方顯示小標籤。

部落格以外的 section 會列出底下的頁面，沒有精選卡片和分類欄。

## 內文區塊

### 程式碼

````markdown
```rust {title="src/id.rs" hl_lines=[2] linenos=true}
struct Id(u64);
impl Id {}
```
````

`title` 顯示在區塊標頭，沒有寫就顯示語言。`hl_lines` 標示重點行，寫成 `[2]` 或 `["2-4"]`；`linenos` 加上行號。每個區塊都有複製按鈕。

### 圖片

```markdown
![圖片裡有什麼](diagram.png "圖片下方的說明文字")
```

獨立一行的圖片會加上外框，圖片標題會變成說明文字，可以用 Markdown。寫在句子裡的圖片維持在行內。放在文章資料夾或 `assets/` 的圖片會寫入寬高，載入時文字不會跳動。

### 提示框

```markdown
> [!NOTE]
> 讀者應該知道的事。

> [!WARNING] 升級之前
> 類型後面的文字會取代預設標題。
```

類型有 `NOTE`、`TIP`、`IMPORTANT`、`WARNING` 和 `CAUTION`。

### 引言

```markdown
> 完美不是沒有東西可以再加，而是沒有東西可以再拿掉。
>
> — 聖修伯里
```

最後一段以破折號開頭時，會變成出處。

### 圖表

````markdown
```mermaid {caption="一篇文章如何變成網頁"}
flowchart LR
    A[Markdown] --> B[Hugo] --> C[HTML]
```
````

圖表由 [Pele](https://github.com/obsidianmd/pele) 1.13.0 在瀏覽器裡繪製，支援 Mermaid 12.1 的所有圖表類型。不需要設定：檔案隨佈景主題附上，只有含圖表的頁面會載入，通常是 10 到 20 個小檔案。

- 顏色和字型跟著佈景主題，包括深淺色切換和你的強調色。
- 右下角的按鈕可以把圖表放大到視窗，放大後能縮放和拖曳。太寬而被縮小的圖表，在頁面裡也會出現縮放按鈕。
- 語法錯誤會顯示在圖表的位置，並標出行號。沒有啟用 JavaScript 時顯示原始碼。

### 表格、清單與註腳

使用標準 Markdown。太寬的表格會在自己的框裡橫向捲動。檢查表（`- [x]`）、定義清單（`: `）和註腳（`[^1]`）也有樣式。

二級以下的標題，滑過時會出現連結。目錄收錄二級和三級標題。

## 短代碼

### `kbd`

```
{{< kbd "⌘ K" >}}
```

顯示按鍵，用空格分開。

### `video`

```
{{< video src="demo.mp4" poster="demo.jpg" caption="分割窗格" >}}
```

| 參數 | 作用 |
| --- | --- |
| `src` | 文章資料夾裡的檔案或網址，必填 |
| `poster` | 播放前顯示的靜態圖，同樣是資料夾裡的檔案或網址 |
| `caption` | 影片下方的說明，可以用 Markdown |
| `loop` | `loop="true"` 會立即靜音循環播放 |

Hugo 內建的短代碼（例如 `youtube`）也能用，但佈景主題沒有為它們設計樣式。
