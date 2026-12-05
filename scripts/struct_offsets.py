#!/usr/bin/env python3
"""Print offsetof()/sizeof() for UAPI structs so on-disk/ABI layouts are never guessed.
usage: struct_offsets.py <header> 'struct_name:field1,field2' ...
  e.g. struct_offsets.py linux/btrfs_tree.h 'btrfs_super_block:generation,root,label' btrfs_header
A spec without ':' prints only sizeof. Needs gcc."""
import os
import subprocess
import sys
import tempfile

if len(sys.argv) < 3:
    sys.exit(__doc__)
hdr, specs = sys.argv[1], sys.argv[2:]
lines = ["#include <stdio.h>", "#include <stddef.h>", f"#include <{hdr}>", "int main(void){"]
for spec in specs:
    name, _, fields = spec.partition(":")
    lines.append(f'printf("%-32s %-28s %5zu\\n", "{name}", "SIZEOF", sizeof(struct {name}));')
    for f in filter(None, fields.split(",")):
        lines.append(f'printf("%-32s %-28s %5zu\\n", "{name}", "{f}", offsetof(struct {name}, {f}));')
lines.append("return 0;}")
with tempfile.TemporaryDirectory() as d:
    c, exe = os.path.join(d, "o.c"), os.path.join(d, "o")
    open(c, "w").write("\n".join(lines))
    subprocess.run(["gcc", c, "-o", exe], check=True)
    subprocess.run([exe], check=True)
