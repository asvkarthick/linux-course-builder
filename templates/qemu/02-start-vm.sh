#!/bin/bash
# Step 2 (HOST): boot the VM with the distro kernel. Quit QEMU: Ctrl-a x
set -euo pipefail
source "$(dirname "$0")/config.sh"
exec qemu-system-x86_64 $(accel) -smp "$CPUS" -m "$MEM" \
  -drive file="$VM/guest.qcow2",if=virtio,format=qcow2 \
  -drive file="$VM/seed.img",if=virtio,format=raw \
  $(qemu_devices) -nographic
