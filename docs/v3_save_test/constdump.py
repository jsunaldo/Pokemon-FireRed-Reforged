#!/usr/bin/env python3
"""Dump numeric values of every FLAG_*/VAR_*/TRAINER_* macro in the constants headers.
usage: constdump.py <repo> <out.txt>"""
import re, subprocess, sys, tempfile
repo, out = sys.argv[1], sys.argv[2]
hdrs = ["flags.h", "vars.h", "opponents.h", "trainers.h"]
src = "".join('#include "constants/%s"\n' % h for h in hdrs)
tmp = tempfile.mkdtemp()
open(tmp + "/a.c", "w").write(src)
r = subprocess.run(["cc", "-E", "-dM", "-I", repo + "/include", tmp + "/a.c"], capture_output=True, text=True)
names = sorted(set(m.group(1) for m in re.finditer(r"^#define ((?:FLAG|VAR|TRAINER|SPECIAL_FLAGS|SPECIAL_VARS|FLAGS|VARS|SYS|NUM_|MAX_)\w*)\s", r.stdout, re.M)))
body = src + "#include <stdio.h>\nint main(void){\n"
for n in names:
    body += 'printf("%s %%lld\\n", (long long)(%s));\n' % (n, n)
body += "return 0;}\n"
open(tmp + "/b.c", "w").write(body)
c = subprocess.run(["cc", "-w", "-I", repo + "/include", tmp + "/b.c", "-o", tmp + "/b"], capture_output=True, text=True)
if c.returncode:
    print(c.stderr[:3000]); sys.exit(1)
o = subprocess.run([tmp + "/b"], capture_output=True, text=True).stdout
open(out, "w").write("".join(sorted(o.splitlines(True))))
print(len(o.splitlines()), "constants")
