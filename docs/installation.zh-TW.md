# 安裝

[English](installation.md) · **繁體中文**

需要 Hugo **0.158.0** 以上，標準版即可。先用 git submodule 或 Hugo module 加入佈景主題，再從下面的設定檔挑一份複製。

## 1. 加入佈景主題

### 用 git submodule

```sh
hugo new site my-site
cd my-site
git init
git submodule add https://github.com/rubinette/hugo-gridline.git themes/hugo-gridline
git -C themes/hugo-gridline checkout v0.1.0
```

最後一行選定一個[已發布的版本](https://github.com/rubinette/hugo-gridline/tags)。`main` 分支隨時可能變動。

在 `hugo.toml` 設定 `theme = "hugo-gridline"`，下面的設定檔都已經寫好。

要更新佈景主題時，切換到較新的版本，看過網站沒問題再提交：

```sh
git -C themes/hugo-gridline fetch --tags
git -C themes/hugo-gridline checkout <版本>
git add themes/hugo-gridline
```

別人複製你的網站時要用 `git clone --recurse-submodules`，建置伺服器也一樣，否則 `themes/hugo-gridline` 會是空的。

### 用 Hugo module

每一台建置網站的機器都要安裝 [Go](https://go.dev/dl/) 和 git。

```sh
hugo new site my-site
cd my-site
hugo mod init github.com/you/my-site
```

在 `hugo.toml` 拿掉 `theme` 那行，改成匯入 module：

```toml
[module]
  [[module.imports]]
    path = "github.com/rubinette/hugo-gridline"
```

第一次建置會下載佈景主題，並把版本記在 `go.mod` 和 `go.sum`，兩個檔案都要提交。第一次會選最新的已發布版本，之後不會自己變動，要更新時執行：

```sh
hugo mod get -u github.com/rubinette/hugo-gridline
```

## 2. 設定網站

`hugo new site` 會產生 `hugo.toml`，把內容換成下面其中一份。用 module 安裝的話，把 `theme` 那行換成上面的 `[module]` 區塊。

### 單一語言

```toml
baseURL = "https://example.org/"
title = "我的部落格"
theme = "hugo-gridline"
locale = "zh-Hant-TW"
defaultContentLanguage = "zh-tw"
hasCJKLanguage = true

[params]
  mainSections = ["blog"]
  description = "這個部落格在寫什麼。"

[taxonomies]
  category = "categories"
  tag = "tags"
  author = "authors"

# 必要。Hugo 預設不會合併佈景主題的這兩項設定。
[markup]
  _merge = "deep"
[related]
  _merge = "deep"

[[menus.main]]
  name = "部落格"
  pageRef = "/blog"
  weight = 10
```

只有英文的網站，把 `locale` 改成 `"en-US"`，並刪掉 `defaultContentLanguage` 和 `hasCJKLanguage`。

### 英文與繁體中文

```toml
baseURL = "https://example.org/"
theme = "hugo-gridline"
defaultContentLanguage = "en"     # 中文為主的網站改成 "zh-tw"
hasCJKLanguage = true

[params]
  mainSections = ["blog"]

[taxonomies]
  category = "categories"
  tag = "tags"
  author = "authors"

# 必要。Hugo 預設不會合併佈景主題的這兩項設定。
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

### 少了必要設定會怎樣

- **`[markup] _merge`**：程式碼會用 Hugo 預設的配色，不是佈景主題的；獨立一行的圖片沒有外框和說明文字，中文段落裡的換行會變成空格。
- **`[related] _merge`**：相關文章改用 Hugo 自己的比對方式，而不是先比標籤、再比分類。
- **`author = "authors"`**：頭像和作者列表會消失，作者頁沒有文章，署名直接顯示 front matter 裡的原始值。

## 3. 寫第一篇文章

先刪掉 `hugo new site` 產生的 `archetypes/default.md`，新文章才會使用佈景主題的範本。接著執行：

```sh
hugo new content blog/first-post/index.md     # 雙語網站：content/zh-tw/blog/first-post/index.md
hugo server -D
```

新文章預設是草稿。`-D` 會在本機顯示草稿；要發布時改成 `draft: false`。

## 4. 發布前確認

- [ ] `baseURL` 改成正式網址
- [ ] 設定 [`monogram`](configuration.zh-TW.md#網站識別)，也就是品牌方框裡的字
- [ ] 在 `static/` 放自己的 `favicon.svg`、`favicon.png`（32 px）和 `apple-touch-icon.png`（180 px）；預設是 Gridline 標誌
- [ ] 設定 [`images`](configuration.zh-TW.md#分享)，也就是 1200 × 630 的社群預覽圖
- [ ] 決定要不要開啟[網路字型](styling.zh-TW.md#字型)，預設關閉

## 執行示範站台

```sh
git clone https://github.com/rubinette/hugo-gridline.git
cd hugo-gridline
hugo server -s exampleSite
```

`exampleSite/themes/hugo-gridline` 是指向 repo 根目錄的符號連結，所以資料夾叫什麼名字都能執行。Windows 上若 git 沒有啟用符號連結（`core.symlinks`），請把資料夾命名為 `hugo-gridline`，改用 `hugo server -s exampleSite --themesDir ../..`。

示範內容是虛構的 Orbitline 團隊部落格。設定檔可以照抄，文章請換成自己的。

接著看：[設定](configuration.zh-TW.md) · [寫作](writing.zh-TW.md)
