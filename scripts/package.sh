#!/bin/bash
# Clean, verify and zip a course:   scripts/package.sh <course-dir>
# Checks: build_html regenerates and parses, all shell scripts pass bash -n, all Python
# compiles, the zip re-extracts into a temp dir and `make` succeeds there.
set -euo pipefail
C=$(cd "${1:?course dir}" && pwd); NAME=$(basename "$C"); PARENT=$(dirname "$C")
echo "== regenerate diagrams + index.html"
[ -f "$C/diagrams/make_diagrams.py" ] && (cd "$C/diagrams" && python3 make_diagrams.py >/dev/null)
python3 "$C/build_html.py"
python3 - "$C/index.html" <<'PY'
import html.parser, re, sys
s = open(sys.argv[1]).read(); html.parser.HTMLParser().feed(s)
print("index.html parses; sections:", len(re.findall(r"<section id=", s)))
PY
echo "== syntax checks"
find "$C" -name '*.sh' -print0 | xargs -0 -r -n1 bash -n
find "$C" -name '*.py' -print0 | xargs -0 -r python3 -m py_compile
echo "== clean"
make -s -C "$C/code" clean 2>/dev/null || true
find "$C" \( -name __pycache__ -o -name '*.pyc' -o -name '*.o' -o -name '*.ko' -o -name '*.mod*' \
  -o -name '.*.cmd' -o -name Module.symvers -o -name modules.order \) -prune -exec rm -rf {} +
echo "== zip"
(cd "$PARENT" && rm -f "$NAME.zip" && zip -qr "$NAME.zip" "$NAME")
T=$(mktemp -d); (cd "$T" && unzip -q "$PARENT/$NAME.zip" && make -s -C "$NAME/code" >/dev/null && echo "fresh extract builds OK")
rm -rf "$T"
ls -l "$PARENT/$NAME.zip"
