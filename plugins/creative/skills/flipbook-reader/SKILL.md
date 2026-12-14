---
name: flipbook-reader
description: >-
  Turn a finished book (PDF or a folder of page images) into a private
  page-turning reader site and deploy it to Vercel: real page-flip animation,
  two-page spreads with page 1 on the right, hard front and back covers, a
  "turn your phone sideways" prompt with a one-page fallback, iPhone notch and
  iPad sizing, an unguessable UUID path with a blank site root, noindex meta
  tags plus an X-Robots-Tag header, and an Open Graph cover card so the link
  shows a preview in Messages and chat apps. Bundles the reader template, the
  page-flip library and a build script; deploys from the user's own computer
  with the vercel and gh CLIs. Use when the user wants to share a picture book,
  comic, zine, portfolio or any paged draft as a flipbook, an early-reader
  preview link, a "book flipper" or a page-turn reading mode, or wants to
  update or take down one made earlier, even if they only say "send friends a
  link to read my book".
compatibility: >-
  Needs a shell with Python 3 and Pillow (plus poppler or PyMuPDF for PDF input) to build the
  site, and the vercel and gh CLIs signed in on the user's computer to deploy. Works in any
  terminal agent (Claude Code, Codex, Copilot CLI, Gemini CLI, Grok Build); chat-only apps can
  build the site but hand the deploy steps to the user.
metadata:
  version: "0.1.0"
  status: beta
  facts-checked: "2026-12-14"
---

# Flipbook reader

Builds a static site that shows a book as a real flipbook, then puts it on Vercel at a private-looking link such as
`https://<project>.vercel.app/<uuid>/`. Everything the reader needs is bundled here:

| Path | What it is |
|---|---|
| `scripts/build_flipbook.py` | Renders a PDF or image folder into the site folder (pages, covers, preview card, icons, reader page) |
| `assets/template/index.template.html` | The reader page, with `{{PLACEHOLDERS}}` the script fills |
| `assets/template/vercel.json` | `X-Robots-Tag: noindex, nofollow, noarchive, noimageindex` and `Referrer-Policy: no-referrer` on every path; trailing slashes |
| `assets/template/404.html` | Blank, noindexed page, so the site root and any wrong path show nothing |
| `assets/vendor/page-flip.browser.js` | StPageFlip (`page-flip` 2.0.7 on npm, by Nodlik, MIT, see `page-flip.LICENSE`) |
| `references/deploy.md` | Deploy, verify, update and take-down steps, plus troubleshooting |

## What "private" means here

The link is **unlisted, not secret**. Anyone who has it can read the book and pass it on. The protections stop
discovery, not sharing: a random UUID path, nothing at the root, `noindex` in both the page and the HTTP header, and
`no-referrer` so the link doesn't leak to other sites through the Referer header. Say this to the user before sharing
anything they'd mind being forwarded. If they need a real gate, Vercel's password protection can add charges; ask
before turning it on.

## Workflow

### 1. Get the pages

- **PDF:** use a screen or phone edition (RGB, no crop marks). A print PDF with bleed shows the bleed, because the
  script doesn't trim. Every page should be the same size; odd-sized pages are stretched to the first interior page.
- **Images:** one file per page in a folder. They sort by name with numbers in order (`page2` before `page10`).
- Find out which pages are covers. Defaults: the first source page is the front cover and the last is the back
  (`--covers first-last`). Use `--covers first` when there's no back cover, `--covers none` for no hard covers, or pass
  separate files with `--front` and `--back` (then every source page is interior).
- Artwork drawn across a two-page spread must be exported as two single pages.

### 2. Pick the names

- **Project name** = the output folder's name, which becomes the subdomain: lowercase letters, digits, `-`.
  Use `<short-title>-preview-<6 random hex>` (for example `python3 -c "import secrets;print(secrets.token_hex(3))"`),
  so the subdomain can't be guessed from the title alone. Keep the title part vague if the title itself is private.
- **GUID:** let the script make one. Keep it: rebuilding with the same `--guid` keeps old links working.

### 3. Build

```bash
python3 <skill>/scripts/build_flipbook.py \
  --pdf "Book - Phone Edition.pdf" \
  --title "Book Title" \
  --description "A picture book by Author Name. Early preview for friends." \
  --cover-alt "Book Title cover: one line describing the art" \
  --out ~/Sites/book-title-preview-3f9a1c
```

It prints JSON with the project, GUID, final URL and page counts. Needs Python 3 with Pillow; PDF input also needs
poppler's `pdftoppm` or PyMuPDF. Without them, ask before installing (`brew install poppler` on a Mac, `apt install poppler-utils` on
Debian or Ubuntu, `python3 -m pip install Pillow` anywhere), since that changes the user's machine.

Options worth knowing: `--no-recto-start` (don't add the blank inside the front cover), `--long-side` (default 1200 px;
raise to 1600 for text-heavy pages), `--quality` (JPEG, default 82), `--bg --glow --fg --paper` (colours, default a
dark navy room with cream text), `--origin` (only for a custom domain), `--force` (rebuild into the same folder).

### 4. Look before deploying

Show the user a page or two (open `p/001.jpg`, `og.jpg`) and confirm the order and covers. To try the reader locally:

```bash
python3 -m http.server -d ~/Sites/book-title-preview-3f9a1c 8000
# open http://localhost:8000/<guid>/ ; the local server lists the root and ignores vercel.json, Vercel won't
```

### 5. Deploy, verify, share

Follow `references/deploy.md`. In short, from the site folder on the user's computer: commit to a new **private**
GitHub repo with `gh repo create <project> --private --source . --push`, then `vercel deploy --prod --yes`. Then check
that the GUID path returns 200 with the `X-Robots-Tag` header, the root returns a blank 404, `og.jpg` loads, and the
link opens while signed out of Vercel. Creating a repo and a Vercel project are new things in the user's accounts:
confirm the names with them first.

## How the reader behaves

- Landscape: two-page spreads; the front cover and back cover stand alone and turn as hard covers. A blank page goes
  inside the front cover so page 1 opens on the right, and another before the back cover when needed to keep it alone.
- Portrait phone: a full-screen prompt with the cover and a rotating-phone icon asks the reader to turn sideways;
  "Read one page at a time instead" dismisses it and the book shows single pages.
- Turning: swipe, tap the page, the side buttons, or the arrow keys. A hint fades after seven seconds.
- Sizing: fills the screen inside the iPhone safe areas; caps each page at its built pixel size, so iPad and desktop
  stay sharp. Pinch-zoom is off so swipes don't zoom.
- Link previews: `og:image` is a 1200x630 card (blurred cover behind the sharp cover). `og:url` and image URLs are
  absolute, built from the project name, so **rename the project and you must rebuild**.

## Limits

- Pages are pictures. The text isn't selectable, searchable or read by screen readers. Offer the PDF alongside if that
  matters to a reader.
- No analytics, comments or password by default.
- Chat apps cache previews: after changing the cover, an old link may keep its old card for a while.
