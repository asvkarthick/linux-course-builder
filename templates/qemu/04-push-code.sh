#!/bin/bash
# Fallback (HOST): copy the course to guest:~/course when the 9p share is not available.
set -euo pipefail
source "$(dirname "$0")/config.sh"
rsync -az -e "ssh -p $SSH_PORT -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null" \
  "$COURSE_DIR/" ubuntu@localhost:course/
echo "copied to guest:~/course"
