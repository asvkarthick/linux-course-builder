#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Course diagrams. Edit the CONFIG section and add one function per concept diagram.
Run: python3 make_diagrams.py   then  ../scripts/render_previews.sh .  and LOOK at the PNGs.

svglib API (see svglib.py):
  s = SVG(width, height, "Title")
  s.box(x, y, w, h, ["Bold first line", "second line"], kind, cls="s"|"t"|"m", dash=False)
  s.rect(x, y, w, h, kind, dash=False)          s.text(x, y, "txt", cls="s", anchor="middle")
  s.arrow(x1, y1, x2, y2, label=None, color=..., dash=False, lx=, ly=)
  s.path("M x y C ...", color=..., dash=False, arrow=True)
  legend(s, x, y, [(kind, label), ...])          s.save("NN_name.svg")
kinds: user (blue), kern (orange), shm (purple), ok (green), bad (red), gray, dev (teal)
Layout rules: ~6.5 px per char at 11 px font; keep text out of arrow paths; route long
connections with s.path() or a "bus" line; leave 15 px margins.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svglib import SVG, legend  # noqa: E402

# ----------------------------------------------------------------- CONFIG
ROADMAP_TITLE = "8-Week Roadmap: TOPIC"
WEEKS = [  # (title, [3 bullets], kind)
    ("Foundations", ["background 1", "background 2", "QEMU lab setup"], "gray"),
    ("Core concepts", ["...", "...", "..."], "shm"),
    ("API basics", ["...", "...", "..."], "user"),
    ("Advanced API", ["...", "...", "..."], "user"),
    ("Applied topic", ["...", "...", "..."], "ok"),
    ("Performance", ["...", "...", "..."], "ok"),
    ("Kernel internals", ["source map", "tracing, modules", "debug kernel + gdb"], "kern"),
    ("Capstone", ["project", "kernel patch", "upstream workflow"], "kern"),
]
LEGEND = [("gray", "background"), ("shm", "data structures"), ("user", "user-visible"),
          ("ok", "applied"), ("kern", "kernel side")]
LAB = dict(
    course_dir="TOPIC-course/", lab_dir="~/TOPIC-lab/vm/",
    host_files=["base.img + guest.qcow2", "extra disks", "seed.img (cloud-init)"],
    guest_items=[("/mnt/course", "virtio-9p"), ("/dev/vda", "system disk"),
                 ("extra devices", "e.g. NVMe or scratch disks")],
    guest_right=[("sshd :22", "<- host :2222"), ("tools", "installed by guest-setup.sh"),
                 ("service :8080", "<- host :8080")],
)


# ----------------------------------------------------------------- standard diagrams
def roadmap():
    s = SVG(900, 470, ROADMAP_TITLE)
    for i, (t, items, k) in enumerate(WEEKS):
        col, row = i % 4, i // 4
        x, y = 30 + col * 215, 60 + row * 200
        s.rect(x, y, 195, 170, k)
        s.text(x + 97, y + 26, f"Week {i + 1}", cls="h", anchor="middle")
        s.text(x + 97, y + 48, t, cls="t b", anchor="middle")
        for j, it in enumerate(items):
            s.text(x + 16, y + 82 + j * 24, "• " + it, cls="t")
        if col < 3:
            s.arrow(x + 195, y + 85, x + 215, y + 85)
    s.path("M 785 230 C 840 245, 840 250, 830 255 L 140 250 L 128 258", dash=True)
    legend(s, 120, 445, LEGEND)
    s.save("00_roadmap.svg")


def qemu_lab():
    s = SVG(960, 440, "The QEMU lab")
    s.rect(15, 50, 930, 375, "gray", rx=12)
    s.text(30, 75, "HOST (Linux with KVM)", cls="t b")
    s.box(35, 95, 250, 90, [LAB["course_dir"], "code/ qemu/ index.html", "(shared read-write)"], "user", cls="s")
    s.box(35, 205, 250, 100, [LAB["lab_dir"]] + LAB["host_files"], "dev", cls="s")
    s.box(35, 325, 250, 80, ["custom kernel (week 7)", "bzImage -> -kernel", "vmlinux -> gdb :1234"], "kern", cls="s")
    s.rect(320, 95, 605, 310, "kern", rx=12)
    s.text(335, 118, "qemu-system-x86_64 -enable-kvm  ->  GUEST Ubuntu 24.04", cls="t b", color="#c2570c")
    for i, (a, b) in enumerate(LAB["guest_items"]):
        s.box(345, 135 + i * 85, 260, 65, [a, b], "dev" if i else "user", cls="s")
    for i, (a, b) in enumerate(LAB["guest_right"]):
        s.box(630, 135 + i * 85, 275, 65, [a, b], "ok", cls="s")
    s.arrow(285, 140, 343, 165, color="#1a56db")
    s.arrow(285, 255, 343, 335, color="#0e7490")
    s.save("01_qemu_lab.svg")


# ----------------------------------------------------------------- concept diagrams
def example_concept():
    """Copy this pattern: one idea per diagram, 3-7 boxes, labelled arrows, 2-4 bullet notes."""
    s = SVG(960, 300, "Example: request flow")
    s.rect(15, 45, 930, 80, "user", rx=10)
    s.text(28, 65, "user space", cls="t b", color="#1a56db")
    s.box(60, 75, 180, 40, ["application"], "user", cls="s")
    s.rect(15, 165, 930, 80, "kern", rx=10)
    s.text(28, 185, "kernel", cls="t b", color="#c2570c")
    s.box(60, 195, 180, 40, ["subsystem"], "kern", cls="s")
    s.box(700, 195, 180, 40, ["device"], "dev", cls="s")
    s.arrow(150, 115, 150, 193, label="syscall", lx=156, ly=155, anchor="start")
    s.arrow(240, 215, 698, 215, label="bio / request")
    s.text(30, 280, "• replace with a real concept; keep labels short", cls="s")
    s.save("02_example_concept.svg")


if __name__ == "__main__":
    for fn in (roadmap, qemu_lab, example_concept):
        fn()
    print("diagrams written")
