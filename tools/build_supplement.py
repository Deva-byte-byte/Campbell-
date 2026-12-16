#!/usr/bin/env python3
"""Build the printable Pratik Shah supplement with a title page and a contents table.

usage: python3 tools/build_supplement.py [chunk.md ...]
  With chunk files: joins them (in the order given) into notes/Pratik_Shah_Supplement.md first.
  Then builds notes/Pratik_Shah_Supplement.pdf. Each "## Chapter N: ..." block starts a new page.
"""
import os, re, sys, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTES = os.path.join(ROOT, 'notes')
TIGHT = os.environ.get('PS_TIGHT') == '1'
CLEAN = TIGHT or os.environ.get('PS_CLEAN') == '1'
NAME = 'Pratik_Shah_Tight' if TIGHT else 'Pratik_Shah_Clean' if CLEAN else 'Pratik_Shah_Supplement'
MD = os.path.join(NOTES, NAME + '.md')
PDF = os.path.join(NOTES, NAME + '.pdf')

# reuse the helpers without running build_book's main code
src = open(os.path.join(ROOT, 'tools', 'build_book.py')).read().split('\nchapters = []')[0]
ns = {'__file__': os.path.join(ROOT, 'tools', 'build_book.py')}
exec(src, ns)
if TIGHT:
    ns['book_css'] = ns['book_css'].replace('margin:15mm 18mm 16mm 18mm', 'margin:10mm 11mm 12mm 11mm') + (
        "body{font-size:9.6pt;line-height:1.28} p{margin:2px 0} ul,ol{margin:1px 0 1px 15px} li{margin:0}"
        "h3{font-size:10.8pt;margin:7px 0 2px} h4{font-size:10pt;margin:5px 0 1px} table{font-size:8.8pt;margin:4px 0} th,td{padding:2px 4px}")
md_to_html_body, html_to_pdf, pages = ns['md_to_html_body'], ns['html_to_pdf'], ns['pages']

if len(sys.argv) > 1:
    parts = [open(p).read().strip() for p in sys.argv[1:]]
    open(MD, 'w').write('\n\n'.join(parts) + '\n')

text = open(MD).read()
blocks = re.split(r'(?m)^(?=## Chapter \d+)', text)
blocks = [b for b in blocks if b.startswith('## Chapter')]
chapters = []
for b in blocks:
    head = b.split('\n', 1)[0][3:].strip()
    m = re.match(r'Chapter (\d+):\s*(.*)', head)
    chapters.append((int(m.group(1)), m.group(2).strip(), md_to_html_body(b)))

tmp = tempfile.mkdtemp()
counts = []
for n, t, body in chapters:
    p = os.path.join(tmp, 'c%02d.pdf' % n)
    html_to_pdf(body, p)
    counts.append(pages(p))


def front(start):
    if TIGHT:
        rows = '\n'.join("<tr><td><a href='#ch%d'>Chapter %d</a></td><td><a href='#ch%d'>%s</a></td><td><a href='#ch%d'>%d</a></td></tr>" % (n, n, n, t, n, sp)
                          for (n, t, _), sp in zip(chapters, start))
    else:
        rows = '\n'.join('<tr><td>Chapter %d</td><td>%s</td><td>%d</td></tr>' % (n, t, sp)
                     for (n, t, _), sp in zip(chapters, start))
    head = ("<div class='title'><h1>Dr Pratik Shah's Notes – " + ("Tight" if TIGHT else "Clean") + " Supplement</h1>"
            "<p>MCh / DNB Urology practical exam</p>"
            "<p>Concise: every point kept in bullets and tables, repetition removed, only the correct facts</p>"
            "<p>The Pratik Shah points that are not in the Clean book. Under each chapter title: the matching Clean book pages and Dr Pratik Shah's own book pages</p></div>") if CLEAN else None
    if head:
        return (head + "<div class='toc'><h2 style='page-break-before:avoid'>Contents</h2><table><thead><tr><th>No.</th>"
                "<th>Chapter</th><th>Page</th></tr></thead><tbody>%s</tbody></table></div>" % rows)
    return ("<div class='title'><h1>Dr Pratik Shah's Notes – Supplement</h1>"
            "<p>MCh / DNB Urology practical exam</p>"
            "<p>Only the points that are NOT already in the Urology Practical Exam Notes "
            "(read the Urology book chapter first, then this chapter)</p>"
            "<p>Spellings corrected · (Correct: …) = the current correct answer where the book is wrong or outdated"
            " · (Urology notes: …) = where the Urology book gives a different figure</p>"
            "<p>Chapters and numbering follow Dr Pratik Shah's book; \"Book pp.\" under each chapter title = page numbers in his printed book</p></div>"
            "<div class='toc'><h2 style='page-break-before:avoid'>Contents</h2><table><thead><tr><th>No.</th>"
            "<th>Chapter</th><th>Page</th></tr></thead><tbody>%s</tbody></table></div>" % rows)


start = [0] * len(chapters)
for _ in range(2):
    fpdf = os.path.join(tmp, 'front.pdf')
    html_to_pdf(front(start), fpdf)
    fp = pages(fpdf)
    acc, start = fp + 1, []
    for c in counts:
        start.append(acc)
        acc += c

if TIGHT:
    ns['book_css'] += " a{color:inherit;text-decoration:none} .toc a{color:#1a4f8b} .back{float:right;font-size:8pt;color:#1a4f8b}"


def build_final():
    if TIGHT:
        # clickable contents: anchors per chapter, a link back to contents, and a PDF outline (bookmarks) from headings
        body = front(start).replace("<div class='toc'>", "<div class='toc' id='contents'>") + ''.join(
            "<div id='ch%d'><a class='back' href='#contents'>↑ Contents</a>%s</div>" % (n, b) for n, _, b in chapters)
        html = "<!doctype html><html><head><meta charset='utf-8'><style>%s</style></head><body>%s</body></html>" % (ns['book_css'], body)
        hf = os.path.join(tmp, 'final.html'); open(hf, 'w').write(html)
        subprocess.run([ns['CHROME'], '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                        '--generate-pdf-document-outline', '--print-to-pdf=' + PDF, 'file://' + hf], check=True, stderr=subprocess.DEVNULL)
    else:
        html_to_pdf(front(start) + ''.join(b for _, _, b in chapters), PDF)


build_final()


def actual_starts(pdf):
    txt = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout.split('\f')
    found = {}
    for i, pg in enumerate(txt, 1):
        for line in pg.splitlines()[:4]:
            m = re.match(r'\s*Chapter (\d+):', line)
            if m and i > fp:
                found.setdefault(int(m.group(1)), i)
    return [found.get(n, sp) for (n, _, _), sp in zip(chapters, start)]


# standalone page counts can differ from the combined layout: read the real start pages and rebuild
for _ in range(2):
    real = actual_starts(PDF)
    if real == start:
        break
    start = real
    build_final()
counts = [b - a for a, b in zip(start, start[1:] + [pages(PDF) + 1])]
print('supplement: %d pages (front %d + chapters %d)' % (pages(PDF), fp, sum(counts)))
for (n, t, _), sp, c in zip(chapters, start, counts):
    print('%2d  p.%-5d %4d pp  %s' % (n, sp, c, t))
