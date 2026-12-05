#!/bin/bash
# Step 1 (HOST): base image + CoW overlay, optional scratch/NVMe disks, cloud-init seed.
set -euo pipefail
source "$(dirname "$0")/config.sh"
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$VM"; cd "$VM"
[ -f base.img ]    || wget -O base.img "$IMG_URL"
[ -f guest.qcow2 ] || qemu-img create -f qcow2 -F qcow2 -b base.img guest.qcow2 20G
for ((i = 1; i <= SCRATCH_DISKS; i++)); do [ -f scratch$i.img ] || truncate -s "$SCRATCH_SIZE" scratch$i.img; done
if [ "$NVME_SIZE" != 0 ] && [ ! -f nvme.img ]; then qemu-img create -f raw nvme.img "$NVME_SIZE"; fi
KEY=""
for k in ~/.ssh/id_ed25519.pub ~/.ssh/id_rsa.pub; do [ -f "$k" ] && KEY=$(cat "$k") && break; done
if [ -n "$KEY" ]; then sed "s|__SSH_KEY__|${KEY}|; s|__NAME__|${NAME}|" "$HERE/user-data.template" > user-data
else grep -v -e ssh_authorized_keys -e __SSH_KEY__ "$HERE/user-data.template" | sed "s|__NAME__|${NAME}|" > user-data; fi
printf 'instance-id: %s-lab\nlocal-hostname: %s-lab\n' "$NAME" "$NAME" > meta-data
cloud-localds seed.img user-data meta-data
ls -lh "$VM"
