# Lab VM configuration - sourced by every qemu/*.sh script. Edit for each course.
NAME=topic                       # VM and lab directory name: ~/${NAME}-lab
LAB=${LAB:-$HOME/${NAME}-lab}
VM=$LAB/vm
CPUS=4
MEM=4G
SSH_PORT=${PORT:-2222}           # host port forwarded to guest :22
EXTRA_FWD="hostfwd=tcp::8080-:8080"   # more forwards, comma-separated, or empty
SCRATCH_DISKS=0                  # N virtio scratch disks (serial ${NAME}lab1..N) for destructive labs
SCRATCH_SIZE=4G
NVME_SIZE=0                      # e.g. 2G to attach an emulated NVMe SSD (/dev/nvme0n1, /dev/ng0n1)
KERNEL_CMDLINE_EXTRA=""          # e.g. "nvme.poll_queues=2" (custom kernel boot)
IMG_URL=https://cloud-images.ubuntu.com/noble/current/noble-server-cloudimg-amd64.img
COURSE_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)

# QEMU device arguments derived from the settings above (used by start scripts)
qemu_devices() {
  local args="" i
  for ((i = 1; i <= SCRATCH_DISKS; i++)); do
    args="$args -drive file=$VM/scratch$i.img,if=none,id=s$i,format=raw"
    args="$args -device virtio-blk-pci,drive=s$i,serial=${NAME}lab$i"
  done
  if [ "$NVME_SIZE" != 0 ]; then
    args="$args -drive file=$VM/nvme.img,if=none,id=nvm,format=raw -device nvme,serial=${NAME}nvme,drive=nvm"
  fi
  args="$args -virtfs local,path=$COURSE_DIR,mount_tag=course,security_model=none,id=course"
  args="$args -nic user,hostfwd=tcp::$SSH_PORT-:22${EXTRA_FWD:+,$EXTRA_FWD}"
  echo "$args"
}
accel() { if [ -w /dev/kvm ]; then echo "-enable-kvm -cpu host"; else echo "-accel tcg"; fi; }
