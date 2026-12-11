#!/usr/bin/env python3
"""Build the trimmed USI Clinical Urology condensed notes (only points not in the Urology book or PS supplement).

usage: python3 tools/build_usi.py part1.md part2.md ...   (in book order)
  -> notes/USI_Clinical_Urology_Trimmed.md and .pdf
Small page (6 x 8 in, like the original), colour headings, clickable master index with page numbers.
"""
import os, re, sys, subprocess, tempfile, glob, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTES = os.path.join(ROOT, 'notes')
# optional overrides (used for the Special Edition volumes):
#   USI_OUT=<basename>  USI_TITLE=<html for the title block>  USI_COMPACT=1 (chapters do not start new pages)
OUT = os.environ.get('USI_OUT', 'USI_Clinical_Urology_Trimmed')
MD = os.path.join(NOTES, OUT + '.md')
PDF = os.path.join(NOTES, OUT + '.pdf')
CHROME = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') + ['/opt/pw-browsers/chromium'])[0]

CSS = """
@page{size:6in 8in;margin:10mm 8mm 11mm 8mm;
  @bottom-center{content:counter(page) " / " counter(pages);font-family:'DejaVu Sans',Arial,sans-serif;font-size:7pt;color:#555}}
body{font-family:'DejaVu Sans',Arial,sans-serif;font-size:8.6pt;line-height:1.36;color:#111}
a{color:#1a4f8b;text-decoration:none}
h1{font-size:15pt;color:#fff;background:#1f3b63;padding:6px 9px;margin:0 0 8px;page-break-before:always}
h2{font-size:11.5pt;color:#1f3b63;border-bottom:2px solid #1f3b63;padding-bottom:3px;margin:0 0 5px;page-break-before:always;page-break-after:avoid}
h1 + h2{page-break-before:avoid}
h1,h2,h3,h4{page-break-inside:avoid;break-inside:avoid}
h3{font-size:9.8pt;color:#1f3b63;margin:9px 0 3px;page-break-after:avoid}
h4{font-size:9pt;color:#333;margin:7px 0 2px;page-break-after:avoid}
p{margin:3px 0}
ul,ol{margin:2px 0 2px 14px;padding-left:4px} li{margin:1px 0}
table{border-collapse:collapse;width:100%;margin:5px 0;font-size:7.8pt}
tr{page-break-inside:avoid} thead{display:table-header-group}
th{background:#1f3b63;color:#fff;text-align:left}
th,td{border:1px solid #9aa9bd;padding:2px 4px;vertical-align:top}
tr:nth-child(even) td{background:#f1f4f9}
img{max-width:100%;max-height:150mm;display:block;margin:6px auto 2px;page-break-inside:avoid}
figure{margin:6px 0 9px;page-break-inside:avoid;break-inside:avoid}
figcaption{text-align:center;font-size:7.4pt;color:#1a4f8b;font-style:italic}
figure img{max-height:140mm}
.warn{color:#c0392b;font-weight:bold}
em:first-child:last-child{color:#555}
.title{text-align:center;margin-top:45mm}
.title h1{background:none;color:#1f3b63;font-size:18pt;page-break-before:avoid}
.index{page-break-before:always}
.index h1{page-break-before:avoid}
.index .sec{font-weight:bold;color:#1f3b63;margin-top:7px;font-size:9.5pt}
.index table td{border:0;border-bottom:1px dotted #bbb;padding:1px 3px;background:none !important}
.index table td:last-child{text-align:right;width:12mm}
.back{float:right;font-size:7pt;font-weight:normal}
"""
if os.environ.get('USI_COMPACT'):
    CSS += "h2{page-break-before:auto;margin-top:12px} h1 + h2{margin-top:0}"

if len(sys.argv) > 1:
    parts = [open(p).read().strip() for p in sys.argv[1:]]
    open(MD, 'w').write('\n\n'.join(parts) + '\n')

md = open(MD).read()
with tempfile.NamedTemporaryFile('w', suffix='.md', delete=False) as f:
    f.write(md)
tmp_html = f.name + '.html'
css_file = f.name + '.css'
open(css_file, 'w').write(CSS)
subprocess.run(['python3', os.path.join(ROOT, 'tools', 'md2html.py'), f.name, tmp_html, css_file], check=True)
body = re.search(r'<body>(.*)</body>', open(tmp_html).read(), re.S).group(1)
for p in (f.name, tmp_html, css_file):
    os.remove(p)

# keep each figure with its caption
body = re.sub(r'<p>(<img [^>]*>)</p>\s*<p><em>(.*?)</em></p>',
              r'<figure>\1<figcaption>\2</figcaption></figure>', body, flags=re.S)
body = re.sub(r'<p>(<img [^>]*>)</p>', r'<figure>\1</figure>', body)

# red book-error notes
body = re.sub(r'(\[⚠ Book:[^\]]*\])', r'<span class="warn">\1</span>', body)

# anchor every section (h1) and chapter (h2)
heads = []


def anchor(m):
    tag, attrs, inner = m.group(1), m.group(2), m.group(3)
    hid = 'h%d' % len(heads)
    heads.append((tag, re.sub(r'<[^>]+>', '', inner).strip(), hid))
    back = '' if tag == 'h1' else ' <a class="back" href="#index">index ›</a>'
    return '<%s id="%s">%s%s</%s>' % (tag, hid, inner, back, tag)


body = re.sub(r'<(h[12])([^>]*)>(.*?)</\1>', anchor, body, flags=re.S)


def front(pages):
    rows = []
    for (tag, text, hid), pg in zip(heads, pages):
        t = html.escape(html.unescape(text))
        if tag == 'h1':
            rows.append('</tbody></table><div class="sec"><a href="#%s">%s</a></div><table><tbody>' % (hid, t))
        else:
            rows.append('<tr><td><a href="#%s">%s</a></td><td><a href="#%s">%s</a></td></tr>' % (hid, t, hid, pg or ''))
    title = os.environ.get('USI_TITLE') or (
            "<div class='title'><h1>USI's Clinical Urology</h1><p><b>Condensed Notes – trimmed</b></p>"
            "<p>Only the points that are NOT already in the Urology Practical Exam Notes or the Pratik Shah Supplement. "
            "All figures are kept.</p><p>Under each chapter title: what was removed because it is already covered, and where.</p>"
            "<p><span class='warn'>[⚠ Book: …]</span> = error in the original textbook · (Urology notes: …) / (PS: …) = "
            "the other books give a different figure · (Correct: …) = current correct answer</p></div>")
    return (title +
            "<div class='index' id='index'><h1 style='background:none;color:#1f3b63'>Master Index</h1>"
            "<p style='font-size:7.5pt'>Tap a section or chapter to jump to it; “index ›” on every chapter returns here.</p>"
            "<table><tbody>%s</tbody></table></div>" % ''.join(rows))


def render(pages, out):
    doc = "<!doctype html><html><head><meta charset='utf-8'><style>%s</style></head><body>%s%s</body></html>" % (
        CSS, front(pages), body)
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False) as f:
        f.write(doc)
    subprocess.run([CHROME, '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    '--print-to-pdf=' + out, 'file://' + f.name], check=True, stderr=subprocess.DEVNULL)
    os.remove(f.name)


def find_pages(pdf):
    txt = subprocess.run(['pdftotext', pdf, '-'], capture_output=True, text=True).stdout.split('\f')
    norm = lambda s: re.sub(r'\W+', '', re.sub(r'index\s*›', '', s)).lower()
    found, start = [], 0
    # skip the front matter: first page that contains the first heading after the index
    for tag, text, hid in heads:
        key = norm(text)[:40]
        pg = None
        for i in range(start, len(txt)):
            if key and key in (norm(txt[i]) if os.environ.get('USI_COMPACT') else norm(txt[i])[:400]) and i >= idx_end - 2 and 'Master Index' not in txt[i] and i > 0:
                pg = i + 1
                start = i
                break
        found.append(pg)
    return found


def front_pages():
    doc = "<!doctype html><html><head><meta charset='utf-8'><style>%s</style></head><body>%s</body></html>" % (
        CSS, front([999] * len(heads)))
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False) as f:
        f.write(doc)
    out = f.name + '.pdf'
    subprocess.run([CHROME, '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    '--print-to-pdf=' + out, 'file://' + f.name], check=True, stderr=subprocess.DEVNULL)
    k = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', out], capture_output=True, text=True).stdout).group(1))
    os.remove(f.name); os.remove(out)
    return k


idx_end = front_pages()
pages = [None] * len(heads)
for _ in range(3):
    render(pages, PDF)
    new = find_pages(PDF)
    if new == pages:
        break
    pages = new
n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', PDF], capture_output=True, text=True).stdout).group(1))
print('USI trimmed: %d pages; %d sections/chapters; unresolved page numbers: %d' % (n, len(heads), pages.count(None)))
for (tag, text, hid), pg in zip(heads, pages):
    if pg is None: print('  unresolved:', tag, text)
