#!/usr/bin/env python3
"""Gate: numbers stored in save files keep their meaning.

A save stores map (group, num), extended flag and var numbers, and layout ids. This compares
the tree with the committed baseline tools_hns/save_compat_baseline.json (beta 91) and fails
if any existing number changes meaning. Adding at the end is fine.

  check_save_compat.py                       check the working tree
  check_save_compat.py --tree REF            check a git ref instead
  check_save_compat.py --baseline FILE       use another baseline
  check_save_compat.py --write-baseline REF  rewrite the baseline from a git ref. Only after a
                                             release, and only when the check passes against it.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BASELINE = os.path.join(HERE, "save_compat_baseline.json")


def read(path, ref=None):
    if ref is None:
        with open(os.path.join(ROOT, path), encoding="utf-8") as f:
            return f.read()
    return subprocess.check_output(["git", "-C", ROOT, "show", "%s:%s" % (ref, path)]).decode("utf-8")


def snapshot(ref=None):
    groups = json.loads(read("data/maps/map_groups.json", ref))
    maps = {}
    for g, group in enumerate(groups["group_order"]):
        for n, name in enumerate(groups[group]):
            maps["%d,%d" % (g, n)] = name
    layouts = {}
    for i, lay in enumerate(json.loads(read("data/layouts/layouts.json", ref))["layouts"]):
        if lay.get("id"):
            layouts[str(i + 1)] = lay["id"]
    ids = {"flags": {}, "vars": {}}
    for key, path, macro in (("flags", "include/constants/flags.h", "FLAG_EXT_GENERAL"),
                             ("vars", "include/constants/vars.h", "VAR_EXT")):
        seen = set()   # the first definition wins (later ones sit behind #ifndef)
        for name, n in re.findall(r"^#define\s+(\w+)\s+%s\(\s*(\d+)\s*\)" % macro, read(path, ref), re.M):
            if name not in seen:
                seen.add(name)
                ids[key].setdefault(n, []).append(name)
    return {"maps": maps, "layouts": layouts, "flags": ids["flags"], "vars": ids["vars"]}


def compare(old, new):
    errors = []
    for kind, label in (("maps", "map (group,num)"), ("layouts", "layout id")):
        for num, name in old[kind].items():
            now = new[kind].get(num)
            if now != name:
                errors.append("%s %s was %s, is now %s" % (label, num, name, now or "gone"))
    for kind, label in (("flags", "FLAG_EXT_GENERAL"), ("vars", "VAR_EXT")):
        where = dict((name, n) for n, names in new[kind].items() for name in names)
        for n, names in old[kind].items():
            for name in names:
                if name in where and where[name] != n:
                    errors.append("%s moved from %s(%s) to %s(%s)" % (name, label, n, label, where[name]))
            now = new[kind].get(n)
            if now and not set(now) & set(names):
                errors.append("%s(%s) was %s, is now %s" % (label, n, "/".join(names), "/".join(now)))
    return errors


def main(argv):
    def opt(name):
        return argv[argv.index(name) + 1] if name in argv else None

    path = opt("--baseline") or BASELINE
    if "--write-baseline" in argv:
        with open(path, "w") as f:
            json.dump(snapshot(opt("--write-baseline")), f, indent=0, sort_keys=True)
            f.write("\n")
        return 0
    with open(path) as f:
        old = json.load(f)
    errors = compare(old, snapshot(opt("--tree")))
    for e in errors[:60]:
        print("FAIL", e)
    print("check_save_compat: %d maps, %d layouts, %d flags, %d vars in baseline, %d error(s)"
          % (len(old["maps"]), len(old["layouts"]), len(old["flags"]), len(old["vars"]), len(errors)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
