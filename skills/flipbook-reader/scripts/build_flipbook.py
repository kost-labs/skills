#!/usr/bin/env python3
"""Build a private flipbook reader site from a PDF or a folder of page images.

Output (ready for `vercel deploy --prod` from inside OUT):
  OUT/vercel.json            noindex + no-referrer headers on every path, trailing slashes
  OUT/404.html               blank page, so the site root and wrong paths show nothing
  OUT/.gitignore             keeps Vercel's local link folder out of git
  OUT/<guid>/index.html      the reader (two-page spreads, rotate prompt, Open Graph tags)
  OUT/<guid>/page-flip.browser.js
  OUT/<guid>/og.jpg          1200x630 link preview built from the front cover
  OUT/<guid>/apple-touch-icon.png, favicon.png
  OUT/<guid>/p/*.jpg         one image per page

Needs Python 3 and Pillow. PDF input also needs poppler's `pdftoppm` on PATH
(or PyMuPDF installed as `fitz`).
"""
import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

try:
    from PIL import Image, ImageFilter
except ImportError:
    sys.exit("Pillow is required: python3 -m pip install Pillow")

SKILL_DIR = Path(__file__).resolve().parent.parent
TEMPLATE_DIR = SKILL_DIR / "assets" / "template"
VENDOR_JS = SKILL_DIR / "assets" / "vendor" / "page-flip.browser.js"
IMAGE_EXT = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff"}


def slugify(text, limit=40):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return (s[:limit].strip("-")) or "book"


def natural_key(p):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.name)]


def hex_color(value):
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        raise argparse.ArgumentTypeError(f"expected a colour like #121628, got {value!r}")
    return value


def render_pdf(pdf, dpi, workdir):
    """Render every PDF page to PNG; return the files in page order."""
    if shutil.which("pdftoppm"):
        subprocess.run(["pdftoppm", "-r", str(dpi), "-png", str(pdf), str(workdir / "pg")], check=True)
        return sorted(workdir.glob("pg*.png"), key=natural_key)
    try:
        import fitz  # PyMuPDF
    except ImportError:
        sys.exit("PDF input needs poppler's pdftoppm (macOS: brew install poppler) or PyMuPDF.")
    out = []
    with fitz.open(str(pdf)) as doc:
        for i, page in enumerate(doc, 1):
            f = workdir / f"pg-{i:04d}.png"
            page.get_pixmap(dpi=dpi).save(str(f))
            out.append(f)
    return out


def load_rgb(path):
    im = Image.open(path)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[-1])
        return bg
    return im.convert("RGB")


def fit_long_side(im, long_side):
    w, h = im.size
    scale = long_side / max(w, h)
    if scale < 1:
        im = im.resize((round(w * scale), round(h * scale)), Image.LANCZOS)
    return im


def hex_to_rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def save_jpg(im, path, quality):
    im.save(path, "JPEG", quality=quality, optimize=True, progressive=True)


def make_og(cover, bg_hex, path):
    """1200x630 card: blurred cover fills the frame, sharp cover centred on top."""
    W, H = 1200, 630
    back = cover.copy()
    s = max(W / back.width, H / back.height)
    back = back.resize((round(back.width * s), round(back.height * s)), Image.LANCZOS)
    left, top = (back.width - W) // 2, (back.height - H) // 2
    back = back.crop((left, top, left + W, top + H)).filter(ImageFilter.GaussianBlur(28))
    tint = Image.new("RGB", (W, H), hex_to_rgb(bg_hex))
    card = Image.blend(back, tint, 0.55)
    front = cover.copy()
    fh = int(H * 0.86)
    front = front.resize((round(front.width * fh / front.height), fh), Image.LANCZOS)
    if front.width > W * 0.9:
        fw = int(W * 0.9)
        front = front.resize((fw, round(front.height * fw / front.width)), Image.LANCZOS)
    shadow = Image.new("RGBA", (front.width + 40, front.height + 40), (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 150), (20, 26, 20 + front.width, 26 + front.height))
    shadow = shadow.filter(ImageFilter.GaussianBlur(12))
    x, y = (W - front.width) // 2, (H - front.height) // 2
    card.paste(shadow, (x - 20, y - 20), shadow)
    card.paste(front, (x, y))
    save_jpg(card, path, 85)


def make_icon(cover, size, path):
    side = min(cover.size)
    left, top = (cover.width - side) // 2, (cover.height - side) // 2
    cover.crop((left, top, left + side, top + side)).resize((size, size), Image.LANCZOS).save(path, "PNG")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--pdf", type=Path, help="PDF of the book, one page per PDF page")
    src.add_argument("--images", type=Path, help="folder of page images, sorted by name (1, 2, ... 10)")
    ap.add_argument("--title", required=True)
    ap.add_argument("--description", default="Early preview for friends.",
                    help="one line shown under the title in link previews")
    ap.add_argument("--cover-alt", help="alt text for the preview image (default: '<title> cover')")
    ap.add_argument("--out", type=Path, required=True, help="site folder to create; its name becomes the Vercel project name")
    ap.add_argument("--project", help="Vercel project name (default: folder name of --out)")
    ap.add_argument("--origin", help="site origin for link previews (default: https://<project>.vercel.app)")
    ap.add_argument("--guid", help="private path segment (default: a new random UUID)")
    ap.add_argument("--covers", choices=["first-last", "first", "none"], default="first-last",
                    help="which source pages are hard covers: first-last (default), first only, or none")
    ap.add_argument("--front", type=Path, help="separate front cover image (source pages are then all interior)")
    ap.add_argument("--back", type=Path, help="separate back cover image")
    ap.add_argument("--no-recto-start", action="store_true",
                    help="don't add a blank inside the front cover (by default page 1 opens on the right, as in print)")
    ap.add_argument("--long-side", type=int, default=1200, help="longest side of each page image in px (default 1200)")
    ap.add_argument("--dpi", type=int, default=150, help="PDF render resolution before resizing (default 150)")
    ap.add_argument("--quality", type=int, default=82, help="JPEG quality for pages (default 82)")
    ap.add_argument("--bg", type=hex_color, default="#121628", help="background colour")
    ap.add_argument("--glow", type=hex_color, default="#283058", help="centre glow colour behind the book")
    ap.add_argument("--fg", type=hex_color, default="#f6ead2", help="text and button colour")
    ap.add_argument("--paper", type=hex_color, default="#fbf7eb", help="paper colour for blank pages")
    ap.add_argument("--lang", default="en")
    ap.add_argument("--force", action="store_true", help="allow writing into a non-empty --out")
    a = ap.parse_args()

    out = a.out.resolve()
    if out.exists() and any(out.iterdir()) and not a.force:
        sys.exit(f"{out} is not empty; pass --force to overwrite (keeps the same --guid only if you pass it).")
    project = a.project or out.name
    if not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,99}", project) or "---" in project:
        sys.exit(f"Vercel project names must be lowercase letters, digits, '.', '_' or '-': {project!r}")
    origin = (a.origin or f"https://{project}.vercel.app").rstrip("/")
    guid = a.guid or str(uuid.uuid4())
    if not re.fullmatch(r"[A-Za-z0-9-]{16,64}", guid):
        sys.exit("--guid must be 16-64 letters, digits or hyphens")

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        if a.pdf:
            sources = render_pdf(a.pdf, a.dpi, tmp)
        else:
            sources = sorted((p for p in a.images.iterdir() if p.suffix.lower() in IMAGE_EXT), key=natural_key)
        if not sources:
            sys.exit("No pages found.")

        front = back = None
        interior = list(sources)
        if a.front:
            front = a.front
        elif a.covers in ("first-last", "first"):
            front = interior.pop(0)
        if a.back:
            back = a.back
        elif a.covers == "first-last" and not a.front and interior:
            back = interior.pop()
        if not interior:
            sys.exit("No interior pages left after taking the covers.")

        site = out / guid
        pdir = site / "p"
        pdir.mkdir(parents=True, exist_ok=True)

        first = fit_long_side(load_rgb(interior[0]), a.long_side)
        page_w, page_h = first.size

        def put(src, name):
            im = load_rgb(src)
            if im.size != (page_w, page_h):
                im = im.resize((page_w, page_h), Image.LANCZOS)
            save_jpg(im, pdir / f"{name}.jpg", a.quality)
            return im

        order = []  # (filename stem, is_hard_cover)
        cover_im = None
        if front:
            cover_im = put(front, "cover")
            order.append(("cover", True))
        names = []
        for i, src in enumerate(interior, 1):
            put(src, f"{i:03d}")
            names.append(f"{i:03d}")
        need_blank = False
        if front and not a.no_recto_start:
            names.insert(0, "blank")
            need_blank = True
        if back and len(names) % 2 == 1:
            names.append("blank")
            need_blank = True
        if need_blank:
            save_jpg(Image.new("RGB", (page_w, page_h), hex_to_rgb(a.paper)), pdir / "blank.jpg", 90)
        order += [(n, False) for n in names]
        if back:
            put(back, "back")
            order.append(("back", True))

        if cover_im is None:
            cover_im = load_rgb(pdir / f"{names[0] if names[0] != 'blank' else names[1]}.jpg")
        make_og(cover_im, a.bg, site / "og.jpg")
        make_icon(cover_im, 180, site / "apple-touch-icon.png")
        make_icon(cover_im, 32, site / "favicon.png")

    esc = lambda s: html.escape(s, quote=True)
    page_divs = []
    for name, hard in order:
        cls = "page cover" if hard else "page"
        dens = ' data-density="hard"' if hard else ""
        page_divs.append(f'<div class="{cls}"{dens}><img src="/{guid}/p/{name}.jpg" alt="" decoding="async"></div>')
    og_desc = a.description.rstrip() + " Turn your phone sideways to read."
    values = {
        "LANG": esc(a.lang), "TITLE": esc(a.title), "DESCRIPTION": esc(a.description),
        "OG_DESCRIPTION": esc(og_desc), "COVER_ALT": esc(a.cover_alt or f"{a.title} cover"),
        "ORIGIN": origin, "GUID": guid, "PAGES": "\n".join(page_divs),
        "ROTATE_IMAGE": f"{order[0][0]}.jpg", "PAGE_W": str(page_w), "PAGE_H": str(page_h),
        "SHOW_COVER": "true" if front else "false",
        "BG": a.bg, "GLOW": a.glow, "FG": a.fg, "PAPER": a.paper,
    }
    page = (TEMPLATE_DIR / "index.template.html").read_text()
    for k, v in values.items():
        page = page.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{[A-Z_]+\}\}", page)
    if left:
        sys.exit(f"Template placeholders not filled: {sorted(set(left))}")
    (site / "index.html").write_text(page)
    shutil.copy(VENDOR_JS, site / "page-flip.browser.js")
    shutil.copy(TEMPLATE_DIR / "vercel.json", out / "vercel.json")
    shutil.copy(TEMPLATE_DIR / "404.html", out / "404.html")
    (out / ".gitignore").write_text(".vercel\n.DS_Store\n")

    summary = {
        "project": project, "guid": guid, "url": f"{origin}/{guid}/",
        "pages_in_reader": len(order), "interior_pages": len(interior),
        "page_px": [page_w, page_h], "front_cover": bool(front), "back_cover": bool(back),
        "out": str(out),
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
