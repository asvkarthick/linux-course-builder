#!/bin/bash
# Scaffold a new course from the templates.
#   scripts/new_course.sh <name> [dest-dir]      e.g. scripts/new_course.sh btrfs ~/work
# Creates <dest>/<name>-course with coursekit, diagrams, qemu and code templates, with
# the VM name / disk serial prefix set to <name>.
set -euo pipefail
NAME=${1:?usage: new_course.sh <name> [dest-dir]}
[[ $NAME =~ ^[a-z0-9]+$ ]] || { echo "name must be lowercase letters/digits (used in disk serials)"; exit 1; }
DEST=${2:-.}/${NAME}-course
SKILL=$(cd "$(dirname "$0")/.." && pwd)
T=$SKILL/templates
[ -e "$DEST" ] && { echo "$DEST exists"; exit 1; }
mkdir -p "$DEST"
cp "$T"/coursekit/*.py "$DEST/"
cp -r "$T/diagrams" "$T/qemu" "$T/code" "$DEST/"
mv "$DEST/code/module_template" "$DEST/code/week7_module_template"
sed -i "s/^NAME=topic /NAME=$NAME /" "$DEST/qemu/config.sh"
sed -i "s/^NAME=\${NAME:-topic}/NAME=\${NAME:-$NAME}/" "$DEST/code/lab.env"
sed -i "s/topic-lab/${NAME}-lab/g" "$DEST/code/kernel/build-kernel.sh" "$DEST/code/week7_module_template/Makefile"
sed -i "s/TOPIC/$NAME/g" "$DEST/course_content.py" "$DEST/diagrams/make_diagrams.py"
chmod +x "$DEST"/qemu/*.sh "$DEST"/qemu/guest/*.sh "$DEST"/code/kernel/*.sh
cat > "$DEST/README.md" <<MD
# $NAME - N-week course

Open **index.html** (generated: \`python3 build_html.py\`).

Quick start: \`qemu/00-install-host-deps.sh\`, \`01-create-vm.sh\`, \`02-start-vm.sh\`, \`03-ssh.sh\`;
in the guest: \`sudo /mnt/course/qemu/guest/guest-setup.sh && cd /mnt/course/code && make\`.
MD
echo "created $DEST"
echo "next: edit qemu/config.sh, diagrams/make_diagrams.py, course_content.py, code/ ..."
