#!/bin/bash
# Step 0 (HOST): install QEMU + helpers. Ubuntu/Debian host.
# Fedora: sudo dnf install qemu-system-x86 qemu-img cloud-utils wget rsync
set -euo pipefail
sudo apt-get update
sudo apt-get install -y qemu-system-x86 qemu-utils cloud-image-utils wget openssh-client rsync
if [ -e /dev/kvm ]; then sudo usermod -aG kvm "$USER" && echo "added $USER to kvm (log out/in once)"
else echo "WARNING: no /dev/kvm - QEMU will use slow TCG emulation"; fi
