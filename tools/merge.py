#!/usr/bin/env python3
"""Merge all section PDFs into one book with a tappable master index.

Usage: python3 tools/merge.py <out.pdf>
Index layout: one block per section -> chapter lines -> that chapter's topics
as a flowing, tappable list. Full Section > Chapter > Topic bookmarks too.
"""
import glob, os, re, sys
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SECTIONS = [
    ("uro-oncology", "Uro-oncology"),
    ("pediatric-urology", "Pediatric Urology"),
    ("reconstructive-urology", "Reconstructive Urology"),
    ("female-urology", "Female Urology"),
    ("andrology", "Andrology"),
    ("male-infertility", "Male Infertility"),
    ("renal-transplant", "Renal Transplant"),
    ("endourology", "Endourology"),
    ("general-urology", "General Urology"),
]
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
W, H = 432, 576            # 6in x 8in, same as the section PDFs
M = 28                      # margin
NAVY = (0.12, 0.23, 0.42)
GREY = (0.25, 0.25, 0.25)
LINKC = (0.10, 0.33, 0.62)

def norm(s):
    return re.sub(r"[^0-9a-z]", "", s.lower())

def md_headings(d):
    """Clean heading text from the markdown, keyed by spaceless form
    (the PDF outline drops spaces at line wraps)."""
    out = {}
    for f in sorted(glob.glob(f"{ROOT}/{d}/ch[0-9]*.md")):
        for line in open(f, encoding="utf-8"):
            m = re.match(r"^(#{1,3})\s+(.*)", line)
            if m:
                t = re.sub(r"[*_`]", "", m.group(2)).strip()
                out.setdefault(norm(t), t)
    return out

def short_ch(t):
    return re.sub(r"\s*\(book pp?\.[^)]*\)\s*$", "", t)

# ---------- collect structure ----------
docs, struct = [], []        # struct: (secname, sec_local_start, [(chtitle, page0, [(topic, page0)])])
for d, name in SECTIONS:
    p = f"{ROOT}/{d}/{d}.pdf"
    doc = pymupdf.open(p)
    clean = md_headings(d)
    chs = []
    for lvl, title, pg in doc.get_toc()[1:]:        # skip the section-title entry
        t = clean.get(norm(title), title)
        if lvl == 1:
            chs.append([short_ch(t), pg - 1, []])
        elif lvl == 2 and chs:
            chs[-1][2].append((t, pg - 1))
    docs.append(doc)
    struct.append((name, chs))

# ---------- index layout (two passes: count pages, then draw with links) ----------
class Layout:
    def __init__(self, out, draw):
        self.out, self.draw = out, draw
        self.page = None
        self.npages = 0
        self.links = []          # (page_index_in_index, rect, target_key)
        self.new_page()

    def new_page(self):
        self.npages += 1
        if self.draw:
            self.page = self.out.new_page(width=W, height=H)
            self.page.insert_font(fontname="dj", fontfile=FONT)
            self.page.insert_font(fontname="djb", fontfile=FONTB)
        self.y = M

    def need(self, h):
        if self.y + h > H - M:
            self.new_page()

    def text(self, x, s, size, bold=False, color=GREY):
        if self.draw:
            self.page.insert_text((x, self.y), s, fontsize=size,
                                  fontname="djb" if bold else "dj", color=color)

    def width(self, s, size, bold=False):
        return pymupdf.get_text_length(s, fontname="helv", fontsize=size) if False else \
            FONTS[bold].text_length(s, fontsize=size)

    def link(self, rect, key):
        self.links.append((self.npages - 1, pymupdf.Rect(rect), key))

FONTS = {False: pymupdf.Font(fontfile=FONT), True: pymupdf.Font(fontfile=FONTB)}

def fit(L, s, size, maxw, bold=False):
    if L.width(s, size, bold) <= maxw:
        return s
    while s and L.width(s + "…", size, bold) > maxw:
        s = s[:-1]
    return s + "…"

def layout(out, draw):
    L = Layout(out, draw)
    # title + section overview
    L.y = M + 30
    L.text(M, "USI's Clinical Urology", 20, True, NAVY); L.y += 26
    L.text(M, "Condensed Notes — Master Index", 14, True, NAVY); L.y += 22
    L.text(M, "Tap any section, chapter or topic to jump to it.", 9.5); L.y += 14
    L.text(M, "Red [⚠ Book: …] notes inside the text mark errors in the book.", 9.5); L.y += 28
    for si, (name, chs) in enumerate(struct):
        L.text(M, f"{si+1}.  {name}", 12, True, LINKC)
        w = L.width(f"{si+1}.  {name}", 12, True)
        L.link((M, L.y - 12, M + w, L.y + 3), ("secidx", si))
        L.text(W - M - 110, f"{len(chs)} chapters  ·  go ›", 9)
        L.link((W - M - 110, L.y - 10, W - M, L.y + 3), ("sec", si))
        L.y += 22
    # per-section blocks
    for si, (name, chs) in enumerate(struct):
        L.new_page()
        if draw:
            L.page.draw_rect(pymupdf.Rect(0, 0, W, M + 22), color=None, fill=NAVY)
            L.page.insert_text((M, M + 8), f"{si+1}. {name}", fontsize=14,
                               fontname="djb", color=(1, 1, 1))
        L.link((0, 0, W, M + 22), ("sec", si))
        L.secidx_page = getattr(L, "secidx_page", {})
        L.secidx_page[si] = L.npages - 1
        L.y = M + 42
        for ci, (ct, cpg, topics) in enumerate(chs):
            L.need(30)
            s = fit(L, ct, 10, W - 2 * M, True)
            L.text(M, s, 10, True, NAVY)
            L.link((M, L.y - 10, M + L.width(s, 10, True), L.y + 3), ("pg", si, cpg))
            L.y += 13
            # flowing topics
            size, lh, x0 = 8, 10.5, M + 10
            x = x0
            maxw = W - M - x0
            for ti, (tt, tpg) in enumerate(topics):
                sep = "  ·  " if x > x0 else ""
                s = fit(L, tt, size, maxw)
                ws, wt = L.width(sep, size), L.width(s, size)
                if x + ws + wt > W - M:
                    L.y += lh; x = x0; sep = ""; ws = 0
                    L.need(lh)
                if sep:
                    L.text(x, sep, size, color=(0.6, 0.6, 0.6)); x += ws
                L.text(x, s, size, color=LINKC)
                L.link((x, L.y - size, x + wt, L.y + 2.5), ("pg", si, tpg))
                x += wt
            L.y += lh + 6
    return L

# pass 1: count index pages
probe = layout(None, False)
N = probe.npages
starts, acc = [], N
for doc in docs:
    starts.append(acc); acc += doc.page_count

# pass 2: draw
out = pymupdf.open()
L = layout(out, True)
assert L.npages == N
for doc in docs:
    out.insert_pdf(doc)
for pi, rect, key in L.links:
    if key[0] == "pg":
        tgt = starts[key[1]] + key[2]
    elif key[0] == "sec":
        tgt = starts[key[1]]
    else:
        tgt = L.secidx_page[key[1]]
    out[pi].insert_link({"kind": pymupdf.LINK_GOTO, "from": rect, "page": tgt,
                         "to": pymupdf.Point(0, 0)})

# bookmarks: Index, then Section > Chapter > Topic
toc = [[1, "Master Index", 1]]
for si, (name, chs) in enumerate(struct):
    toc.append([1, f"{si+1}. {name}", starts[si] + 1])
    for ct, cpg, topics in chs:
        toc.append([2, ct, starts[si] + cpg + 1])
        for tt, tpg in topics:
            toc.append([3, tt, starts[si] + tpg + 1])
out.set_toc(toc)
out.set_metadata({"title": "USI's Clinical Urology — Condensed Notes"})
out.save(sys.argv[1], garbage=3, deflate=True)
print(f"index pages: {N}; total pages: {out.page_count}; links: {len(L.links)}")
