# linux-course-builder

A Claude skill (plus templates) for producing multi-week, hands-on courses on Linux systems
topics: one HTML guide with SVG block diagrams, complete user-space and kernel-space code,
QEMU lab scripts, all packaged as a single zip.

Built from two real courses produced with this workflow (included in `examples/`):
**io_uring/liburing** and **btrfs**.

## Using it

**Point Claude at this repo** in a future request, for example:

> Using the skill in github.com/<you>/linux-course-builder, prepare an 8-week course on the
> Linux page cache with code, QEMU steps, SVG diagrams, an HTML file and a zip.

Claude reads `SKILL.md`, then the files in `reference/`, scaffolds with `scripts/new_course.sh`,
and follows the workflow.

**Or install it as a skill:**
- Claude Code: copy the folder to `~/.claude/skills/linux-course-builder/` (or `.claude/skills/` in a project).
- claude.ai: upload the folder as a skill (zip it), or save `SKILL.md` from the review card.
  Without the templates folder, Claude follows the same workflow and fetches templates from this repo.

## Layout

| Path | What it is |
|------|------------|
| `SKILL.md` | the skill: deliverables, 10-step workflow, non-negotiables |
| `reference/course-structure.md` | week-by-week arc and the sections every week must have |
| `reference/verification.md` | verification tiers, ground-truth sources, sandbox lessons, gotchas |
| `reference/code-guidelines.md` | conventions for C, Python, shell, kernel modules, patches |
| `templates/coursekit/` | `coursekit.py` (HTML engine), `build_html.py`, `course_content.py` stub |
| `templates/diagrams/` | `svglib.py` + `make_diagrams.py` (roadmap, QEMU lab, example concept) |
| `templates/qemu/` | parameterised VM scripts (`config.sh`: name, scratch disks, NVMe, ports), guest setup, custom-kernel boot with gdb |
| `templates/code/` | Makefile, `lab.env` disk-serial guard, kernel build + patch export scripts, kprobe module template |
| `scripts/` | `new_course.sh`, `render_previews.sh`, `screenshot.py`, `struct_offsets.py`, `package.sh` |
| `examples/` | the two finished reference courses (zip) |

## Quick test

```bash
scripts/new_course.sh demo /tmp
cd /tmp/demo-course && (cd diagrams && python3 make_diagrams.py) && python3 build_html.py
../path/to/linux-course-builder/scripts/package.sh /tmp/demo-course
```

Requirements on the authoring machine: Python 3, gcc, make, zip; optional rsvg-convert +
ImageMagick (diagram previews) and Playwright + Chrome (screenshots).

License: MIT (templates and scripts). Generated kernel-space code is GPL-2.0.
