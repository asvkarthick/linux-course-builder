# SPDX-License-Identifier: MIT
"""coursekit - turns course_content.py + diagrams/*.svg + source files into index.html.

Helpers for course_content.py:
  svg("03_name.svg", "Figure caption")   inline an SVG from diagrams/
  src("code/week1/x.c", open_=False)     embed a full source file (collapsible, copy button)
  sh("commands")                         a shell block
  week(n, "title", html)                 register week n
"""
import html
import os
import re

ROOT = os.environ.get("COURSE_ROOT", os.getcwd())
WEEKS = []


def week(num, title, body):
    WEEKS.append((num, title, body))


def svg(name, caption):
    with open(os.path.join(ROOT, "diagrams", name)) as f:
        data = f.read()
    data = re.sub(r'width="\d+" height="\d+"', 'style="max-width:100%;height:auto"', data, count=1)
    return (f'<figure class="diag">{data}<figcaption>{caption} '
            f'<a href="diagrams/{name}">(open SVG)</a></figcaption></figure>')


def src(path, open_=False):
    full = os.path.join(ROOT, path)
    with open(full) as f:
        text = f.read()
    n = text.count("\n")
    lang = "c" if path.endswith(".c") else "sh"
    o = " open" if open_ else ""
    return (f'<details class="src"{o}><summary><code>{path}</code> &mdash; {n} lines '
            f'<button class="copy" onclick="copyCode(event,this)">copy</button></summary>'
            f'<pre class="{lang}"><code>{html.escape(text)}</code></pre></details>')


def sh(text):
    return f'<pre class="cmd"><code>{html.escape(text.strip())}</code></pre>'



CSS = """
:root{--fg:#1f2937;--mut:#6b7280;--acc:#1a56db;--bg:#ffffff;--side:#f8fafc;--code:#0f172a}
*{box-sizing:border-box}body{margin:0;font:16px/1.6 'Segoe UI',Helvetica,Arial,sans-serif;color:var(--fg);background:var(--bg)}
nav{position:fixed;top:0;left:0;bottom:0;width:270px;overflow:auto;background:var(--side);border-right:1px solid #e5e7eb;padding:18px 14px;font-size:14px}
nav h3{margin:0 0 10px;font-size:15px}nav a{display:block;color:var(--fg);text-decoration:none;padding:4px 8px;border-radius:6px}
nav a:hover{background:#e0e7ff}nav .wk{font-weight:600;color:var(--acc)}
main{margin-left:270px;padding:28px 48px 80px;max-width:1150px}
h1{font-size:28px;border-bottom:2px solid #e5e7eb;padding-bottom:6px;margin-top:56px}h2{font-size:21px;margin-top:30px}
section:first-child h1{margin-top:0}
.lead{font-size:18px;color:#374151}
code{font-family:'DejaVu Sans Mono',Consolas,monospace;font-size:13.5px;background:#f1f5f9;padding:1px 4px;border-radius:4px}
pre{background:var(--code);color:#e2e8f0;padding:14px 16px;border-radius:8px;overflow:auto;font-size:13px;line-height:1.45}
pre code{background:none;color:inherit;padding:0;font-size:13px}
pre.cmd{border-left:4px solid #22c55e}pre.out{background:#111827;border-left:4px solid #a78bfa}pre.tree{background:#f8fafc;color:#111;border:1px solid #e5e7eb}
details.src{border:1px solid #cbd5e1;border-radius:8px;margin:12px 0;background:#f8fafc}
details.src summary{cursor:pointer;padding:8px 12px;font-weight:600}details.src pre{margin:0;border-radius:0 0 8px 8px;max-height:720px}
button.copy{float:right;font-size:12px;border:1px solid #94a3b8;background:#fff;border-radius:5px;cursor:pointer}
table{border-collapse:collapse;width:100%;margin:12px 0;font-size:14.5px}th,td{border:1px solid #e5e7eb;padding:7px 10px;text-align:left;vertical-align:top}
th{background:#f1f5f9}
figure.diag{margin:18px 0;text-align:center}figure.diag svg{border:1px solid #e5e7eb;border-radius:10px}
figcaption{font-size:13.5px;color:var(--mut);margin-top:6px}
.goals,.check,.note{padding:12px 16px;border-radius:8px;margin:14px 0}
.goals{background:#eff6ff;border-left:5px solid #1a56db}.check{background:#ecfdf5;border-left:5px solid #15803d}
.note{background:#fffbeb;border-left:5px solid #d97706}.reading{color:#374151;font-size:15px}
.tag{font-size:11px;font-weight:700;padding:2px 7px;border-radius:10px;vertical-align:middle}
.tag.host{background:#dbeafe;color:#1e40af}.tag.guest{background:#dcfce7;color:#166534}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.card{background:#f8fafc;border:1px solid #e5e7eb;border-radius:10px;padding:14px;font-size:14.5px}
kbd{border:1px solid #94a3b8;border-radius:4px;padding:0 5px;font-size:13px;background:#fff}
dt{font-weight:600;margin-top:8px}
@media (max-width:900px){nav{display:none}main{margin-left:0;padding:16px}.cards{grid-template-columns:1fr}}
@media print{nav{display:none}main{margin:0}details.src{page-break-inside:auto}}
"""

JS = """
function copyCode(e,btn){e.preventDefault();e.stopPropagation();
 const t=btn.closest('details').querySelector('pre code').innerText;
 navigator.clipboard.writeText(t).then(()=>{btn.textContent='copied';setTimeout(()=>btn.textContent='copy',1200)});}
"""




def build(C):
    nav = [f'<nav><h3>{C.NAV_TITLE}</h3>', '<a href="#intro">Introduction</a>']
    if C.LAB:
        nav.append('<a href="#lab">Lab setup (QEMU)</a>')
    body = [C.INTRO, C.LAB]
    WEEKS.sort(key=lambda w: w[0])
    for num, title, content in WEEKS:
        nav.append(f'<a href="#week{num}"><span class="wk">Week {num}</span> &middot; {title}</a>')
        body.append(f'<section id="week{num}"><h1>Week {num} &ndash; {title}</h1>{content}</section>')
    nav += ['<a href="#refs">Reference materials</a>'] + (['<a href="#appendix">Appendices</a>'] if C.APPENDIX else []) + ['</nav>']
    body.append(C.REFS)
    body.append(C.APPENDIX)
    page = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{C.TITLE}</title><style>{CSS}</style></head>'
            f'<body>{"".join(nav)}<main>{"".join(body)}'
            f'<footer style="margin-top:60px;color:#6b7280;font-size:13px">Generated by build_html.py. '
            f'{C.LICENSE}</footer></main><script>{JS}</script></body></html>\n')
    with open(os.path.join(ROOT, "index.html"), "w") as f:
        f.write(page)
    print("index.html written,", len(page) // 1024, "KiB")


