# Code guidelines for course material

## All files
- Header comment: week, purpose, what to observe, build line, run line.
- SPDX line: user space `MIT`, kernel modules/patches `GPL-2.0`.
- One concept per program; 50-350 lines; no dead code.

## C (user space)
- `-O2 -g -Wall -Wextra -Wno-unused-parameter` clean. Only `#define _GNU_SOURCE` in files that need it.
- Use UAPI headers (`<linux/...>`) and little-endian accessors (`le64toh` + `memcpy`) for packed data.
- Check every syscall; print `strerror(-res)` for io_uring-style negative errno results.
- Diagnostics to stderr when stdout carries data.

## Python
- Standard library only; `sys.path.insert(0, dirname(__file__))` so `python3 -I` works.
- argparse with a docstring usage that also names the equivalent upstream tool to compare with.
- Read-only on devices/images; say so in the docstring.

## Shell (lab scripts)
- `set -euo pipefail`, source `lab.env`, use `step "..."` headers, `check_lab_disk`/`guarded` before anything destructive.
- Idempotent where possible (unmount/wipe first); print what the learner should notice.

## Kernel modules
- Start from `templates/code/module_template/course_probe.c`.
- kprobes with fallback symbol names; never fail the whole load if one symbol is missing.
- `/proc` via `proc_create_single` + seq_file; no sleeping under spinlocks; GPL license.
- Makefile with `KDIR ?= /lib/modules/$(uname -r)/build` and a note on building against the custom tree.

## Kernel patches
- Pinned tag (latest LTS). One logical change per patch, `Subject: subsys: ...`, body explains why and how to test,
  "Not intended for upstream" for teaching patches. Produce with `make-patches.sh`; include a test script for the guest.
