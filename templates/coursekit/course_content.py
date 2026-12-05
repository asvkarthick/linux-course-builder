# SPDX-License-Identifier: MIT
"""Course text. Everything here is HTML (plus helper calls). Fill each section, keep the
structure. See reference/course-structure.md for what every week must contain.

Helpers: svg(file, caption)  src(path, open_=False)  sh(commands)  week(n, title, html)
Section ids used by the navigation: intro, lab, week1..weekN, refs, appendix.
"""
from coursekit import svg, src, sh, week  # noqa: F401

TITLE = "TOPIC &ndash; 8-week course"
NAV_TITLE = "TOPIC course"
LICENSE = "User-space code: MIT. Kernel modules and patches: GPL-2.0."

INTRO = f"""
<section id="intro">
<h1>TOPIC: from fundamentals to kernel internals</h1>
<p class="lead">One-paragraph promise of the course.</p>
<div class="cards">
<div class="card"><b>Who it is for</b><br>...</div>
<div class="card"><b>What you need</b><br>Linux x86-64 host with KVM, N GB disk, 4 GB RAM.</div>
<div class="card"><b>Time budget</b><br>About 6&ndash;8 hours a week.</div>
</div>
<h2>Verification status</h2>
<p>State exactly what was executed, what was only compiled or type-checked, and what was only reviewed.</p>
<h2>Package layout</h2>
<pre class="tree"><code>TOPIC-course/ ...</code></pre>
{svg("00_roadmap.svg", "Figure 0 &ndash; Roadmap.")}
<p><span class="tag host">HOST</span> = your machine, <span class="tag guest">GUEST</span> = inside the QEMU VM.</p>
</section>
"""

LAB = f"""
<section id="lab">
<h1>Lab setup: the QEMU environment</h1>
{svg("01_qemu_lab.svg", "Figure L &ndash; The lab VM.")}
<h2>Step 1 &ndash; host packages <span class="tag host">HOST</span></h2>
{sh("cd qemu && ./00-install-host-deps.sh")}
<h2>Step 2 &ndash; create the VM <span class="tag host">HOST</span></h2>
{sh("./01-create-vm.sh")}
<h2>Step 3 &ndash; boot and log in <span class="tag host">HOST</span></h2>
{sh("./02-start-vm.sh      # quit: Ctrl-a x" + chr(10) + "./03-ssh.sh")}
<h2>Step 4 &ndash; guest setup <span class="tag guest">GUEST</span></h2>
{sh("sudo /mnt/course/qemu/guest/guest-setup.sh" + chr(10) + "cd /mnt/course/code && make")}
<h2>Troubleshooting</h2>
<table><tr><th>Symptom</th><th>Fix</th></tr><tr><td>...</td><td>...</td></tr></table>
</section>
"""

week(1, "Fundamentals and first contact", f"""
<div class="goals"><b>Goals.</b> ...</div>
<h2>1.1 Background topic</h2>
<p>Explain the background in your own words.</p>
<h2>Lab 1 <span class="tag guest">GUEST</span></h2>
{sh("cd /mnt/course/code/week1 && make && ./hello")}
<p>Expected output (captured while verifying):</p>
<pre class="out"><code>hello from week 1</code></pre>
{src("code/week1/hello.c", open_=True)}
<h2>Exercises</h2>
<ol><li>...</li></ol>
<div class="check"><b>Checkpoint.</b> ...</div>
<p class="reading"><b>Reading:</b> ...</p>
""")

# week(2, ...) ... week(8, ...)

REFS = """
<section id="refs">
<h1>Reference materials</h1>
<ul><li><a href="https://example.org/">Verified link</a> &ndash; why it is useful</li></ul>
</section>
"""

APPENDIX = """
<section id="appendix">
<h1>Appendix A &ndash; Cheat sheet</h1>
<h1>Appendix B &ndash; Glossary</h1>
</section>
"""
