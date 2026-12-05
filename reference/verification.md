# Verification playbook (and sandbox lessons learned)

The goal is that every command in the guide works. Verify in tiers, and label honestly.

## Tier 1 - execute (best)
- Build and run user-space programs locally. Pipe binary output through `cmp` against a reference.
- Kernel features in the sandbox kernel often work: io_uring (check `/proc/sys/kernel/io_uring_disabled`),
  loop devices + `mount -o loop` of filesystem images (btrfs worked), ioctls on a mounted fs.
- Generate real data with the kernel itself (e.g. `BTRFS_IOC_SEND` from your own tool) and feed it to
  your parsers; run parsers on upstream **test images used as data** (btrfs-progs `tests/*/*.raw.xz`).
- Fault injection: corrupt copies with `dd` and check that detection/repair code paths fire.
- Capture outputs for the HTML "expected output" blocks while doing this.

## Tier 2 - compile / type-check
- When a library can't be built (e.g. liburing), fetch its headers as data, create the few generated
  headers (e.g. `compat.h`, `*_version.h`) by hand, and run `gcc -fsyntax-only -Wall -Wextra -I...`.
- Check against the OLDEST library version the guest distro ships (e.g. liburing 2.5 on Ubuntu 24.04)
  and the newest; `git show <tag>:path` extracts old headers from a clone.
- Kernel patches: real commits in a sparse clone of the pinned tag, `git format-patch`, then
  `git apply --check` on a clean tree (`code/kernel/make-patches.sh`).

## Tier 3 - review
- Kernel modules (no headers in the sandbox), host QEMU scripts, scripts that need tools the sandbox lacks:
  `bash -n`, careful reading against the pinned source, `scripts/render_previews.sh` for diagrams.

## Ground truth sources (never memory)
- Struct layouts: `scripts/struct_offsets.py <header> 'struct:field,...'`.
- Constants/enums: grep the UAPI header or the pinned tree (`grep -E '#define BTRFS_.*_KEY'`).
- Function/tracepoint/Kconfig names: grep the pinned tree (`grep -n '^int btrfs_' fs/btrfs/*.c`,
  `include/trace/events/*.h`, `Kconfig`). Mark probes on internal symbols as version-dependent.
- URLs: web search before citing; prefer official docs, source trees, LWN, papers.

## Sandbox rules that held in practice
- Do NOT run downloaded binaries, `configure`, or downloaded Makefiles (these were denied). Clone and
  read sources, extract headers and test data, but build only code you wrote.
- `git clone` from GitHub works; distro package mirrors and pip usually don't.
- Run Python that reads downloaded data with `python3 -I` (the tools insert their own dir in sys.path).
- Clean up: unmount loop mounts, `losetup -D`.

## Gotchas found while building the reference courses
- A tool that writes binary data to stdout must print diagnostics to stderr (`cmp` caught it).
- `cp` reflinks by default on btrfs with recent coreutils: use `cp --reflink=never` for real copies.
- liburing's `io_uring_prep_statx` with `AT_EMPTY_PATH` on an fd is fragile; stat by dirfd + path.
- Several in-flight sends on one socket may complete out of order: serialise per connection.
- Simulators must model "freed blocks stay pinned until commit" or crash demos break.
- `struct btrfs_chunk` sizeof includes one stripe (80); the base is 48 bytes. Check sizeof semantics.
- Transaction/state enums: copy the order from the source, not from memory.
