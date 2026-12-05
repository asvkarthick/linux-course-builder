#!/bin/bash
# Week 7 (HOST): build an upstream kernel for QEMU + gdb.  ./build-kernel.sh [tag]
# Edit TOPIC_CONFIGS for the subsystem under study (verify names in the tree's Kconfig!).
set -euo pipefail
TAG=${1:-v6.12}
LAB=${LAB:-$HOME/topic-lab}
TOPIC_CONFIGS="-e IO_URING"          # e.g. "-e BTRFS_FS -e BTRFS_DEBUG -e BTRFS_ASSERT"
mkdir -p "$LAB"; cd "$LAB"
[ -d linux ] || git clone --branch "$TAG" https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git linux
cd linux
make defconfig
make kvm_guest.config
./scripts/config $TOPIC_CONFIGS \
  -e VIRTIO_BLK -e VIRTIO_PCI -e VIRTIO_NET -e EXT4_FS -e BLK_DEV_NVME \
  -e NET_9P -e NET_9P_VIRTIO -e 9P_FS -e 9P_FS_POSIX_ACL \
  -e MODULES -e MODULE_UNLOAD -e KPROBES -e KPROBE_EVENTS -e FTRACE -e FUNCTION_TRACER \
  -e BPF_SYSCALL -e BPF_EVENTS -e DEBUG_INFO_DWARF5 -e DEBUG_INFO_BTF -e GDB_SCRIPTS \
  -d RANDOMIZE_BASE -e DEBUG_KERNEL -e DEBUG_ATOMIC_SLEEP
# Optional: -e KASAN -e PROVE_LOCKING (slower, catches bugs)
make olddefconfig
make -j"$(nproc)"
echo "built $PWD/arch/x86/boot/bzImage ($(make -s kernelrelease)); boot: qemu/05-run-custom-kernel.sh"
