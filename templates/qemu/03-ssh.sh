#!/bin/bash
# Step 3 (HOST): ssh into the guest (ubuntu/ubuntu). PORT=... for a second VM.
source "$(dirname "$0")/config.sh"
exec ssh -p "$SSH_PORT" -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null ubuntu@localhost "$@"
