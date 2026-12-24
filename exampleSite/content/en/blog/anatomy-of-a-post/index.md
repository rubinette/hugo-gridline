---
title: "Anatomy of a post: every block, and when to use it"
date: 2026-12-08
description: Paragraphs, lists, code, tables, figures and quotes, all in one article. Use it to choose the right block, or to check a theme after you change it.
authors: [hsu-jo, lin-yu]
categories: [tips]
tags: [design, writing, markdown]
cover: covers/page.svg
links:
  - title: How to write a good error message
    url: /blog/error-messages/
  - title: Diagrams in a real article
    url: /blog/crdt-data-model/
---

Most of a technical article is ordinary paragraphs. The other blocks earn their place by doing something a paragraph does badly: a table compares, a list separates, a code block can be copied. This post uses each of them once in earnest, so you can see how they look next to one another and decide which one your own draft needs.

> [!NOTE]
> This post is sample content for the Gridline theme. Orbitline is fictional, but the sizes and Markdown shown here describe the theme as it ships.

## Start with paragraphs

A paragraph holds one idea and the reasoning that supports it. When a draft feels hard to follow, the cause is usually not the length of its paragraphs but the number of ideas in each. Read the first sentence of every paragraph in order; if those sentences alone make a sensible summary, the structure is sound. If they do not, move the sentences around before you reach for bullets, because a list hides a weak argument instead of repairing it.

Line length does more for comfort than type size. The eye has to travel back to the start of the next line, and the longer the line, the easier it is to land on the wrong one. The theme caps the text column at about 70 characters in English and 38 full-width characters in Chinese, then sets the line height to match: 1.72 for Latin text, 1.9 for the denser Chinese page. On a phone the column is far narrower, so the type shrinks by only half a pixel, from 17 to 16.5.

Within a sentence, use **bold** for the phrase a skimming reader must not miss, *italics* for a term you are about to define, and `code` for anything the reader might type. Links should say where they go: [how the render loop keeps input first](/blog/render-loop/) is useful, "click here" is not. Long identifiers such as `workspace.remote.connection.retry_backoff_milliseconds` have to wrap without pushing the page sideways.

## Lists separate, steps order

Use a bulleted list when the items could be shuffled without losing anything:

- One item, one point. If an item needs a second paragraph, it probably wants its own heading.
- Keep the grammar parallel, so that the reader learns the pattern once.
- Nest only when the parent makes a real group:
  - a second level is fine
  - a third is a sign that the material wants to be a table
- Stop at about seven items.

Use a numbered list when the order matters, and put the command inside the step it belongs to:

1. Create the post as a folder, so that its images live beside the text.

   ```sh
   hugo new content blog/my-first-post/index.md
   ```

2. Fill in `title`, `date` and `description`. The description appears on cards, in search results and in link previews.

3. Preview the drafts, then read the page once at phone width.

Before you publish, a short checklist helps:

- [x] The first paragraph says what the reader will get
- [x] Every image has alternative text
- [ ] Someone who did not write the post has read it

## Code the reader can copy

Name the file in the block's header, so that nobody has to guess where the code goes. Highlight only the lines you are going to talk about:

```toml {title="hugo.toml" hl_lines=["8-9"]}
baseURL = "https://example.org/"
theme = "hugo-gridline"

[params]
  mainSections = ["blog"]
  colorScheme = "auto"      # or "light" / "dark"

[markup]
  _merge = "deep"           # without this line the theme's code and figure settings do not apply
```

A long line scrolls inside its own frame, and the highlight has to follow it all the way across. Add line numbers when the text refers to them, as in "line 3 decides which slice wins":

```python {title="slices.py" linenos=true hl_lines=[3]}
def slice_for(char: str, slices: list[Slice]) -> Slice | None:
    """Return the first font slice that contains a character, or None when the font lacks it."""
    return next((s for s in slices if ord(char) in s.codepoints), None)


def slices_for(text: str, slices: list[Slice]) -> set[Slice]:
    return {s for char in text if (s := slice_for(char, slices))}
```

## Tables compare

A table is worth it when the reader will look along a row *and* down a column. Align numbers to the right so that the digits line up, and keep prose out of the cells.

| Block | Best for | Markdown | Text size | On a phone |
| :--- | :--- | :--- | ---: | :--- |
| Paragraph | One idea with its reasoning | plain text | 17 px | 16.5 px |
| Quote | A sentence worth pausing on | `> text` | 22 px | 19 px |
| Table | Values across several attributes | `\| a \| b \|` | 15 px | scrolls sideways |
| Code | Anything to copy or run | ```` ```lang ```` | 13.5 px | fills the width |

Two columns are often a list in disguise:

| Key | Action |
| --- | --- |
| {{< kbd "⌘ K" >}} | Open the command palette |
| {{< kbd "⌘ ⇧ P" >}} | Preview the current file |

## Pictures explain

Draw a diagram when the sentence would need the words "to the left of". Put the takeaway in the caption, and write the alternative text for someone who cannot see the picture at all.

![Outline of a post page: a title band across the top, a wide text column below it holding a framed block, and a narrow column on the right](diagrams/post-anatomy.svg "Figure 1: the title band (1), the text column (2), a block inside it (3) and the table of contents (4).")

Screenshots go in the post's own folder. The theme writes their width and height into the page, so the text below does not jump when they load.

![The Orbitline blog home: a large title, three cards for the latest posts and a list of older ones](home.png "Figure 2: the home page of this example site.")

## Quotes, notes and asides

Quote a sentence when the wording itself matters, and say whose it is.

> Perfection is achieved, not when there is nothing more to add, but when there is nothing left to take away.
>
> — Antoine de Saint-Exupéry, *Wind, Sand and Stars*

A callout interrupts, so give it one job. A tip saves time; a caution prevents a loss:

> [!TIP]
> Write the callout last. Half the time, the sentence fits in the paragraph above.

> [!CAUTION]
> Renaming a post's folder changes its address. Add the old path to `aliases`, or every link to it breaks.

### Terms and footnotes

A definition list suits a short glossary:

Slug
: The last part of a post's address, taken from its folder name.

Front matter
: The settings at the top of the file, between the two `---` lines. Hugo reads them; readers never see them.

A footnote holds what is true but not needed right now.[^measure]

#### A fourth-level heading

It exists, and it does not appear in the table of contents. If you need it often, the article is probably two articles.

---

That is the whole kit. Start with paragraphs, and add another block only when it does its job better than the paragraph did.

[^measure]: The 70-character cap is the theme's `70ch`, which is measured in widths of the digit zero, so a real line of English usually holds a few more letters than that.
