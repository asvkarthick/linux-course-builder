#!/bin/bash
# Step 4 (GUEST): sudo /mnt/course/qemu/guest/guest-setup.sh
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
# Edit per course: topic packages go into TOPIC_PACKAGES.
BASE_PACKAGES="build-essential git python3 pkg-config strace bpftrace linux-headers-$(uname -r)"
TOPIC_PACKAGES=""
apt-get update
apt-get install -y $BASE_PACKAGES $TOPIC_PACKAGES
mkdir -p /mnt/course
mountpoint -q /mnt/course || mount -t 9p -o trans=virtio,version=9p2000.L,msize=262144 course /mnt/course \
  || echo "9p mount failed: run qemu/04-push-code.sh on the host and use ~/course"
# Kernel command-line additions (e.g. nvme.poll_queues=2) for the distro kernel:
CMDLINE_EXTRA=""
if [ -n "$CMDLINE_EXTRA" ] && ! grep -q "$CMDLINE_EXTRA" /proc/cmdline; then
  echo "GRUB_CMDLINE_LINUX_DEFAULT=\"\$GRUB_CMDLINE_LINUX_DEFAULT $CMDLINE_EXTRA\"" > /etc/default/grub.d/99-course.cfg
  update-grub && echo ">>> reboot once to activate: $CMDLINE_EXTRA"
fi
echo "kernel $(uname -r)"; lsblk -d -o NAME,SIZE,SERIAL
