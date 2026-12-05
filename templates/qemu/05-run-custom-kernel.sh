#!/bin/bash
# Week 7/8 (HOST): boot the same disks with YOUR kernel (built by code/kernel/build-kernel.sh).
#   ./05-run-custom-kernel.sh        normal boot (ssh on port SSH_PORT+1)
#   ./05-run-custom-kernel.sh gdb    halted, gdb stub on :1234:
#      gdb vmlinux -ex 'target remote :1234' -ex 'hbreak <function>' -ex c
set -euo pipefail
source "$(dirname "$0")/config.sh"
SSH_PORT=$((SSH_PORT + 1))
KERNEL=${KERNEL:-$LAB/linux/arch/x86/boot/bzImage}
EXTRA=""; [ "${1:-}" = gdb ] && EXTRA="-s -S"
exec qemu-system-x86_64 $(accel) -smp "$CPUS" -m "$MEM" $EXTRA \
  -kernel "$KERNEL" -append "root=/dev/vda1 rw console=ttyS0 nokaslr $KERNEL_CMDLINE_EXTRA" \
  -drive file="$VM/guest.qcow2",if=virtio,format=qcow2 \
  -drive file="$VM/seed.img",if=virtio,format=raw \
  $(qemu_devices) -nographic
