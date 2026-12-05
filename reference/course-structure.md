# Course structure

## Default arc (8 weeks; scale linearly for other lengths)

| Week | Purpose | Typical content |
|------|---------|-----------------|
| 1 | Foundations + lab | the background the topic depends on (syscalls, VFS, page cache, block layer, memory ordering, ...), history and motivation, QEMU lab, first hands-on contact |
| 2 | Core mechanism | the central data structure / ABI, explained from first principles, often with a simulator or "no library" implementation |
| 3 | Primary API or format | the main user-facing API or on-disk/wire format, with a tool that reads/uses it directly |
| 4 | Advanced features I | ordering, composition, edge cases |
| 5 | Applied use | networking / snapshots / a realistic workload |
| 6 | Performance or scale | tuning knobs, multi-device, benchmarks with honest methodology |
| 7 | Kernel internals | source map, request/data path, tracepoints, bpftrace, a kprobe module, custom debug kernel + gdb |
| 8 | Capstone | integrating project and/or kernel patches, testing (fstests, selftests), upstream workflow, security |

Week 7-8 should go deeper when the user is a kernel developer (memory-management, filesystem and storage
angles: page pinning, page cache, writeback, IOCB_NOWAIT, block layer).

## Every week contains, in this order

1. `<div class="goals">` - 2-3 sentence learning goals
2. Background sections (`h2` numbered N.1, N.2, ...) in your own words, with tables for comparisons
3. 1-3 diagrams via `svg()`; each diagram explains ONE idea
4. `Lab N` with `HOST`/`GUEST` tags and exact commands (`sh()`)
5. Expected output: real output captured while verifying (`<pre class="out">`), trimmed
6. Full source listings via `src()` (key file `open_=True`)
7. 3-4 exercises that extend the code (not trivia)
8. `<div class="check">` checkpoint question the learner must be able to answer
9. `<p class="reading">` reading list for the week

## Front and back matter
- Intro: who it is for, prerequisites, time budget, **verification status**, package tree, roadmap diagram, conventions
- Lab setup section: QEMU steps 0-4, troubleshooting table
- References: primary sources first (docs, source trees, man pages, mailing lists), then papers/articles, then books
- Appendices: cheat sheet, feature/version timeline or key tables, glossary

## Writing style
- Explain mechanisms precisely; name real functions/structs (verified against the pinned source).
- Prefer tables for comparisons, short paragraphs elsewhere.
- Kernel version facts: state the version (e.g. "since 5.19") only when verified.
- Never paste long text from sources; paraphrase and link.
