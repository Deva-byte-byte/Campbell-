"""Crop each 'Fig. X.Y' figure (with caption) from the book PDF.
Usage: python3 extract_figs.py <book.pdf> <first_pdf_page> <last_pdf_page> <out_dir>
Writes out_dir/fig_<X>_<Y>.png and out_dir/figs.tsv (file, page, caption)."""
import sys, os, re, pymupdf
src, a, b, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
os.makedirs(out, exist_ok=True)
doc = pymupdf.open(src)
cap_re = re.compile(r'^\s*(?:Figs?\.|Flowchart)\s*(\d+)([A-C])?\.(\d+)\s*([A-Z](?![a-z])(?:\s*(?:and|&|,)\s*[A-Z](?![a-z]))*)?')
rows = []
seen = []
for pno in range(a - 1, b):
    pg = doc[pno]
    W, H = pg.rect.width, pg.rect.height
    blocks = [bl for bl in pg.get_text("blocks") if bl[6] == 0]
    shapes = [pymupdf.Rect(i["bbox"]) for i in pg.get_image_info()]
    drs = pg.get_drawings()
    if len(drs) > 3000:  # huge vector page: use clusters instead of every path
        shapes += [r for r in pg.cluster_drawings(drawings=drs)]
    else:
        shapes += [d["rect"] for d in drs if d["rect"].width > 4 or d["rect"].height > 4]
    shapes = [r for r in shapes if r.width < W * 0.98 and r.height < H * 0.95 and r.y0 > 30]
    caps = []
    for blk in pg.get_text("dict")["blocks"]:
        lines = blk.get("lines", [])
        for i, ln in enumerate(lines):
            t = "".join(sp["text"] for sp in ln["spans"])
            m = cap_re.match(t)
            if not m: continue
            rest = t[m.end():].lstrip()
            if rest[:1] in (')', ',', ';', '.') or re.match(r'(shows|showing|depicts|and\b|is\b)', rest): continue
            r = pymupdf.Rect(ln["bbox"]); txt = [t]
            for ln2 in lines[i+1:]:
                t2 = "".join(sp["text"] for sp in ln2["spans"])
                if cap_re.match(t2): break
                r |= pymupdf.Rect(ln2["bbox"]); txt.append(t2)
            caps.append((m, r, " ".join(" ".join(txt).split())))
    longtext = [pymupdf.Rect(t[:4]) for t in blocks if len(t[4]) > 160]
    for m, cap, caption in caps:
        # restrict to caption's column when the caption sits in one column
        if cap.width < W * 0.5:
            mid = W / 2
            colx = (0, mid + 5) if (cap.x0 + cap.x1) / 2 < mid else (mid - 5, W)
        else:
            colx = (0, W)
        def ok(r):
            c = (r.x0 + r.x1) / 2
            if not (colx[0] <= c <= colx[1]): return False
            for lt in longtext:  # skip boxes/backgrounds behind body text or tables
                if (r & lt).get_area() > 0.3 * lt.get_area(): return False
            return True
        # grow upward from caption collecting shapes/short text that overlap horizontally
        region = pymupdf.Rect(cap)
        cand = [r for r in shapes if r.y1 <= cap.y0 + 8 and ok(r)]
        cand.sort(key=lambda r: -r.y1)  # nearest to caption first
        changed = True
        while changed and cand:
            changed = False; rest = []
            for r in cand:
                if r.y1 >= region.y0 - 25 and r.x1 > region.x0 - 200 and r.x0 < region.x1 + 200:
                    region |= r; changed = True
                else:
                    rest.append(r)
            cand = rest
        # include short text blocks (figure labels) inside the region box
        for t in blocks:
            tr = pymupdf.Rect(t[:4])
            if tr.intersects(region) and len(t[4]) < 120 and colx[0] <= (tr.x0+tr.x1)/2 <= colx[1]: region |= tr
        if region.height < cap.height + 25:  # nothing found above: try below caption
            below = [r for r in shapes if r.y0 >= cap.y1 - 8 and r.y0 < cap.y1 + 40 and ok(r)]
            for r in below: region |= r
        region = (region + (-6, -6, 6, 6)) & pg.rect
        suf = re.sub(r'\W+', '', m.group(4) or '')
        pre = "flow" if "Flowchart" in m.group(0) else "fig"
        fn = f"{pre}_{int(m.group(1)):02d}{m.group(2) or ''}_{int(m.group(3)):02d}{suf}.jpg"
        if os.path.exists(os.path.join(out, fn)):
            continue  # later mention of same figure (in-text reference)
        def iou(r1, r2):
            i = (r1 & r2).get_area(); return i / max(1, r1.get_area() + r2.get_area() - i)
        if any(sp == pno and iou(sr, region) > 0.85 for sp, sr in seen): continue  # same crop already saved
        seen.append((pno, pymupdf.Rect(region)))
        pg.get_pixmap(clip=region, dpi=150).save(os.path.join(out, fn), jpg_quality=82)
        rows.append((fn, pno + 1, caption))
with open(os.path.join(out, "figs.tsv"), "w") as f:
    for r in rows: f.write("\t".join(map(str, r)) + "\n")
print(len(rows), "figures")

# manual overrides: tools/fig_overrides.tsv (file, page, x0, y0, x1, y1 as page fractions)
ov = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig_overrides.tsv")
if os.path.exists(ov):
    names = {r[0] for r in rows}
    for line in open(ov):
        if line.startswith("#") or not line.strip(): continue
        fn, pno, *box = line.split(); fn = fn.replace(".png", ".jpg")
        pno = int(pno)
        if not (a <= pno <= b): continue
        pg = doc[pno - 1]; W, H = pg.rect.width, pg.rect.height
        x0, y0, x1, y1 = map(float, box)
        pg.get_pixmap(clip=pymupdf.Rect(x0*W, y0*H, x1*W, y1*H), dpi=150).save(os.path.join(out, fn), jpg_quality=82)
        if fn not in names:
            rows.append((fn, pno, "")); open(os.path.join(out, "figs.tsv"), "a").write(f"{fn}\t{pno}\t\n")
