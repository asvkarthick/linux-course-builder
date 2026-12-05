#!/usr/bin/env python3
"""Build docs/index.html: an overview of this skill repo with every file embedded.
Run from anywhere: python3 scripts/build_docs.py"""
import html
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ["COURSE_ROOT"] = REPO
sys.path.insert(0, os.path.join(REPO, "templates", "coursekit"))
import coursekit  # noqa: E402
from coursekit import src, sh  # noqa: E402


def md(path):
    """Show a markdown file as preformatted text (keeps the repo dependency-free)."""
    with open(os.path.join(REPO, path)) as f:
        return f'<pre class="tree"><code>{html.escape(f.read())}</code></pre>'


def diag(path, caption):
    with open(os.path.join(REPO, path)) as f:
        data = f.read().replace('width="900" height="470"', 'style="max-width:100%;height:auto"', 1)
    return f'<figure class="diag">{data}<figcaption>{caption}</figcaption></figure>'


FILES = [
    ("Skill", ["SKILL.md"]),
    ("Reference notes", ["reference/course-structure.md", "reference/verification.md", "reference/code-guidelines.md"]),
    ("HTML course kit", ["templates/coursekit/coursekit.py", "templates/coursekit/build_html.py", "templates/coursekit/course_content.py"]),
    ("Diagram kit", ["templates/diagrams/svglib.py", "templates/diagrams/make_diagrams.py"]),
    ("QEMU lab templates", ["templates/qemu/config.sh", "templates/qemu/00-install-host-deps.sh", "templates/qemu/01-create-vm.sh",
                            "templates/qemu/02-start-vm.sh", "templates/qemu/03-ssh.sh", "templates/qemu/04-push-code.sh",
                            "templates/qemu/05-run-custom-kernel.sh", "templates/qemu/user-data.template",
                            "templates/qemu/guest/guest-setup.sh"]),
    ("Code templates", ["templates/code/Makefile", "templates/code/lab.env", "templates/code/kernel/build-kernel.sh",
                        "templates/code/kernel/make-patches.sh", "templates/code/module_template/course_probe.c",
                        "templates/code/module_template/Makefile", "templates/code/week1/hello.c"]),
    ("Scripts", ["scripts/new_course.sh", "scripts/render_previews.sh", "scripts/screenshot.py",
                 "scripts/struct_offsets.py", "scripts/package.sh", "scripts/build_docs.py"]),
    ("Repository files", ["README.md", ".gitignore"]),
]


def workflow_svg():
    """Draw docs/workflow.svg with the same svglib the courses use."""
    sys.path.insert(0, os.path.join(REPO, "templates", "diagrams"))
    import svglib
    svglib.OUT = os.path.join(REPO, "docs")
    s = svglib.SVG(900, 470, "linux-course-builder workflow")
    steps = [("1 Scope", ["topic, weeks, audience", "start immediately"], "gray"),
             ("2 Ground truth", ["sparse clone pinned tag", "offsetof, grep names"], "shm"),
             ("3 Plan", ["week template", "fundamentals -> internals"], "shm"),
             ("4 Code", ["user + kernel space", "patches, lab scripts"], "user"),
             ("5 Verify", ["run / type-check / review", "label honestly"], "ok"),
             ("6 Diagrams", ["svglib, render PNG", "look, fix overlaps"], "user"),
             ("7 QEMU lab", ["config.sh, 9p share", "disk-serial guard"], "kern"),
             ("8 HTML", ["course_content.py", "real sample outputs"], "kern"),
             ("9 Package", ["package.sh: checks,", "zip, fresh rebuild"], "ok"),
             ("10 Report", ["what, verified how,", "gaps, sources"], "gray")]
    for i, (t, lines, k) in enumerate(steps):
        col, row = i % 5, i // 5
        x, y = 25 + col * 176, 70 + row * 190
        s.rect(x, y, 156, 140, k)
        s.text(x + 78, y + 30, t, cls="t b", anchor="middle")
        for j, ln in enumerate(lines):
            s.text(x + 78, y + 70 + j * 22, ln, cls="s", anchor="middle")
        if col < 4:
            s.arrow(x + 156, y + 70, x + 176, y + 70)
    s.path("M 805 210 C 860 230, 860 235, 840 245 L 120 240 L 103 258", dash=True)
    s.text(450, 450, "templates/ + scripts/ do the mechanical parts; reference/ holds the rules", cls="s", anchor="middle")
    s.save("workflow.svg")


def main():
    workflow_svg()
    sections = []
    intro = f"""
<section id="intro">
<h1>linux-course-builder: a reusable skill for Linux course packages</h1>
<p class="lead">A Claude skill plus templates that turn a request like &ldquo;prepare an 8-week course on X with code, QEMU steps,
SVG diagrams, an HTML file and a zip&rdquo; into a consistent, verified course package. It distils the workflow used to build the
io_uring/liburing and btrfs courses (both included as examples).</p>
<div class="cards">
<div class="card"><b>What it produces</b><br>index.html (theory, diagrams, full sources, labs, exercises, references), code for user
space and kernel space, parameterised QEMU lab, one zip.</div>
<div class="card"><b>How it stays correct</b><br>Ground truth from pinned upstream sources and UAPI headers, a three-tier verification
policy, and an explicit verification-status section in every course.</div>
<div class="card"><b>How to reuse it</b><br>Push this folder to GitHub and point Claude at it, or install it as a skill
(Claude Code: <code>~/.claude/skills/</code>).</div>
</div>
{diag("docs/workflow.svg", "Figure 1 &ndash; The 10-step workflow the skill follows.")}
</section>"""
    usage = f"""
<section id="usage">
<h1>Using the skill</h1>
<h2>1. Put it on GitHub</h2>
{sh('''unzip linux-course-builder.zip && cd linux-course-builder
git init && git add . && git commit -m "linux-course-builder skill"
git remote add origin git@github.com:<you>/linux-course-builder.git && git push -u origin main''')}
<h2>2. Ask for a course</h2>
<pre class="out"><code>Using the skill in github.com/&lt;you&gt;/linux-course-builder, prepare an 8-week course on
&lt;topic&gt; with background, complete user- and kernel-space code, QEMU steps, SVG block
diagrams, an HTML file and a single zip.</code></pre>
<p>Claude clones the repo, reads <code>SKILL.md</code> and <code>reference/</code>, scaffolds with <code>scripts/new_course.sh</code>, gathers ground
truth from pinned sources, writes and verifies code week by week, draws and reviews diagrams, builds the HTML and packages the zip
with <code>scripts/package.sh</code>.</p>
<h2>3. Or install it as a skill</h2>
<ul>
<li><b>Claude Code</b>: copy the folder to <code>~/.claude/skills/linux-course-builder/</code> (personal) or <code>.claude/skills/</code> in a project.</li>
<li><b>claude.ai</b>: upload the zipped folder as a skill, or save <code>SKILL.md</code> from the review card in the chat. A
<code>SKILL.md</code>-only install still works: it tells Claude to fetch the templates from your repo.</li>
</ul>
<h2>4. Try the templates yourself</h2>
{sh('''scripts/new_course.sh demo /tmp
cd /tmp/demo-course && (cd diagrams && python3 make_diagrams.py) && python3 build_html.py
<repo>/scripts/render_previews.sh diagrams        # PNG previews of every SVG
<repo>/scripts/package.sh /tmp/demo-course        # checks + /tmp/demo-course.zip''')}
<p>Tested end to end while building this repo: scaffold &rarr; diagrams &rarr; HTML &rarr; previews &rarr; package &rarr; fresh extract
builds. <code>make-patches.sh</code> was tested against a Linux v6.12 tree. The kprobe module template and QEMU scripts were reviewed and
syntax-checked; they reuse code paths from the reference courses.</p>
<h2>Customising per course</h2>
<table>
<tr><th>Where</th><th>What to change</th></tr>
<tr><td><code>qemu/config.sh</code></td><td>VM name, CPUs/RAM, number and size of scratch disks, NVMe disk, port forwards, kernel cmdline extras</td></tr>
<tr><td><code>qemu/guest/guest-setup.sh</code></td><td><code>TOPIC_PACKAGES</code>, optional grub cmdline additions</td></tr>
<tr><td><code>code/Makefile</code></td><td><code>PROGS</code>, <code>LIB_PROGS</code> and <code>LIB</code> (pkg-config name)</td></tr>
<tr><td><code>code/kernel/build-kernel.sh</code></td><td>tag and <code>TOPIC_CONFIGS</code> (verify names in Kconfig)</td></tr>
<tr><td><code>diagrams/make_diagrams.py</code></td><td>roadmap weeks, lab box labels, one function per concept diagram</td></tr>
<tr><td><code>course_content.py</code></td><td>all course text: INTRO, LAB, <code>week()</code> calls, REFS, APPENDIX</td></tr>
</table>
</section>"""
    layout = f"""
<section id="layout">
<h1>Repository layout</h1>
{md("README.md")}
</section>"""
    files = ['<section id="files"><h1>All files</h1>']
    for title, paths in FILES:
        files.append(f"<h2>{title}</h2>")
        for p in paths:
            files.append(src(p, open_=(p == "SKILL.md")))
    files.append("</section>")
    examples = """
<section id="examples">
<h1>Reference courses</h1>
<table>
<tr><th>File</th><th>Course</th><th>Highlights</th></tr>
<tr><td><code>examples/liburing-course.zip</code></td><td>io_uring with liburing, 8 weeks</td><td>raw ring ABI without the library,
networking with multishot + buffer rings, SQPOLL/IOPOLL benchmark, kernel issue paths, NVMe passthrough, HTTP server capstone</td></tr>
<tr><td><code>examples/btrfs-course.zip</code></td><td>btrfs, 8 weeks</td><td>CoW B-tree simulator, pure-Python on-disk reader with checksum
verification, ioctl tools (tree search, reflink, subvolumes, send), RAID self-healing lab, kprobe and VFS modules, two v6.12 patches, fstests</td></tr>
</table>
</section>"""
    for sid, title, body in [("intro", "Overview", intro), ("usage", "Using the skill", usage),
                             ("layout", "Repository layout", layout), ("files", "All files", "".join(files)),
                             ("examples", "Reference courses", examples)]:
        sections.append((sid, title, body))
    nav = "<nav><h3>linux-course-builder</h3>" + "".join(f'<a href="#{s}">{t}</a>' for s, t, _ in sections)
    nav += "".join(f'<a href="#files" style="padding-left:20px;font-size:13px">{t}</a>' for t, _ in FILES) + "</nav>"
    page = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>linux-course-builder skill</title><style>{coursekit.CSS}</style></head><body>{nav}<main>'
            + "".join(b for _, _, b in sections) +
            f'<footer style="margin-top:60px;color:#6b7280;font-size:13px">Generated by scripts/build_docs.py. MIT license.</footer>'
            f'</main><script>{coursekit.JS}</script></body></html>\n')
    out = os.path.join(REPO, "docs", "index.html")
    with open(out, "w") as f:
        f.write(page)
    print(out, len(page) // 1024, "KiB")


if __name__ == "__main__":
    main()
