#!/usr/bin/env python3
"""Build the combined printable book from the topic chapters.

usage: python3 tools/build_book.py            -> notes/Urology_Practical_Book.pdf
Chapters follow Dr Pratik Shah's chapter order (Exam Approach first).
"""
import os, re, subprocess, tempfile, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTES = os.path.join(ROOT, 'notes')
EDITION = 'Clean' if os.environ.get('BOOK_CLEAN') == '1' else 'Takeaway' if os.environ.get('BOOK_TAKEAWAY') == '1' else ('Concise' if os.environ.get('BOOK_CONCISE') == '1' else '')
CONCISE = bool(EDITION)
SRC = os.path.join(NOTES, EDITION) if CONCISE else NOTES
TOOLS = os.path.join(ROOT, 'tools')

ORDER = [
    'Exam_Approach', 'Stone', 'BPH_Retention', 'Neurogenic_Bladder_Urodynamics', 'Adrenal',
    'Fistula', 'Stricture_PFUDD', 'Paediatric_Urology', 'CA_Penis', 'UTUC_Haematuria',
    'CA_Bladder', 'Instruments', 'PUJO', 'Trauma', 'Andrology_Infertility_Varicocele',
    'Nuclear_Medicine', 'GUTB', 'RCC', 'CA_Prostate', 'CA_Testis', 'Transplant_Diversion',
]

base_css = open(os.path.join(TOOLS, 'style.css')).read()
book_css = base_css.replace('margin:15mm 14mm 16mm 14mm', 'margin:15mm 18mm 16mm 18mm') + """
h1{page-break-before:always}
.title{page-break-before:avoid;text-align:center;margin-top:70mm}
.title h1{border:0;font-size:24pt;page-break-before:avoid}
.title p{font-size:12pt;margin:8px 0}
.toc{page-break-before:always}
.toc table td:last-child{text-align:right;width:22mm}
"""
if CONCISE:  # sections flow on; only chapters start a new page
    book_css += "h2{page-break-before:auto;margin-top:18px}\n"

CHROME = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') + ['/opt/pw-browsers/chromium'])[0]


def chapter_md(i, key):
    s = open(os.path.join(SRC, key + '_Practical_Notes.md')).read()
    first, rest = s.split('\n', 1)
    title = re.sub(r'^#\s*', '', first).replace(' – Practical Exam Notes', '').strip()
    label = 'Chapter %d: %s' % (i, title) if i else title
    return title, '# ' + label + '\n' + rest


def md_to_html_body(md):
    with tempfile.NamedTemporaryFile('w', suffix='.md', delete=False) as f:
        f.write(md)
    out = f.name + '.html'
    css = f.name + '.css'
    open(css, 'w').write(book_css)
    subprocess.run(['python3', os.path.join(TOOLS, 'md2html.py'), f.name, out, css], check=True)
    html = open(out).read()
    for p in (f.name, out, css):
        os.remove(p)
    return re.search(r'<body>(.*)</body>', html, re.S).group(1)


def html_to_pdf(body, pdf):
    html = "<!doctype html><html><head><meta charset='utf-8'><style>%s</style></head><body>%s</body></html>" % (book_css, body)
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False) as f:
        f.write(html)
    subprocess.run([CHROME, '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    '--print-to-pdf=' + pdf, 'file://' + f.name], check=True, stderr=subprocess.DEVNULL)
    os.remove(f.name)


def pages(pdf):
    out = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout
    return int(re.search(r'Pages:\s+(\d+)', out).group(1))


chapters = []
for i, key in enumerate(ORDER):
    title, md = chapter_md(i, key)
    chapters.append((i, title, md_to_html_body(md)))

tmp = tempfile.mkdtemp()
# page counts of each chapter on its own (every chapter starts on a new page)
counts = []
for i, title, body in chapters:
    p = os.path.join(tmp, 'c%02d.pdf' % i)
    html_to_pdf(body, p)
    counts.append(pages(p))


def front(start_pages):
    rows = '\n'.join('<tr><td>%s</td><td>%s</td><td>%d</td></tr>' % (
        ('Chapter %d' % i) if i else '', t, sp) for (i, t, _), sp in zip(chapters, start_pages))
    head = ("<div class='title'><h1>Urology Practical Exam Notes – Clean Edition</h1>"
            "<p>The correct facts and management for each condition</p>") if EDITION == 'Clean' else \
           ("<div class='title'><h1>Urology Practical Exam Notes – Takeaway Edition</h1>"
            "<p>General learning points for answering any case; individual case details removed</p>") if EDITION == 'Takeaway' else \
           ("<div class='title'><h1>Urology Practical Exam Notes – Concise Edition</h1>"
            "<p>Every point of the full book in bullets and tables; repetition removed</p>") if CONCISE else \
           "<div class='title'><h1>Urology Practical Exam Notes</h1>"
    legend = "" if EDITION == 'Clean' else (
            "<p>Compiled from the class case discussions and the handwritten notebooks "
            "(Practicals Cases; urology case sheets)</p>"
            + ("<p>" if CONCISE else "<p>[case sheet] = point from the handwritten notebooks · ") + "(Correct: …) = the current correct answer "
            "where a class or notebook point was wrong or outdated</p>")
    return (head +
            "<p>MCh / DNB Urology – clinical and viva preparation</p>"
            + legend +
            "<p>Chapters follow the order of Dr Pratik Shah's notes</p></div>"
            "<div class='toc'><h2 style='page-break-before:avoid'>Contents</h2><table><thead><tr><th>No.</th>"
            "<th>Chapter</th><th>Page</th></tr></thead><tbody>%s</tbody></table></div>" % rows)


# front matter length, then start pages
front_pdf = os.path.join(tmp, 'front.pdf')
start = [0] * len(chapters)
for _ in range(2):
    html_to_pdf(front(start), front_pdf)
    fp = pages(front_pdf)
    acc = fp + 1
    start = []
    for c in counts:
        start.append(acc)
        acc += c

body = front(start) + ''.join(b for _, _, b in chapters)
out_pdf = os.path.join(NOTES, 'Urology_Practical_Book_%s.pdf' % EDITION if CONCISE else 'Urology_Practical_Book.pdf')
html_to_pdf(body, out_pdf)
total = pages(out_pdf)
print('book: %d pages (front %d + chapters %d)' % (total, fp, sum(counts)))
for (i, t, _), sp, c in zip(chapters, start, counts):
    print('%2d  p.%-5d %4d pp  %s' % (i, sp, c, t))
