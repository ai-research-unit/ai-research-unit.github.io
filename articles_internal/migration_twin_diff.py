#!/usr/bin/env python3
"""Diff every _simplified mirror against its parent, on the letter c.

    python3 articles_internal/migration_twin_diff.py [--json OUT]

A mirror is written to say the same physics in fewer words, so the two pages
share their equations and, with them, every c.  A conversion applied to one
side and not the other is therefore a defect that no per-page census can see:
each page is self-consistent, and the pair is not.  This is the check that
found a real miss in each of the two passes before it was written.

The comparison is on shapes, not on tokens, because the twin paraphrases the
sentences while it copies the displays.  A shape that appears on one side and
not the other is the signal; the counts only rank it.

Only pairs where at least one side is `open` are work; a `medium`, `ghost` or
`stated` pair disagrees about a c that neither side is converting, and an
`exempt` pair disagrees on purpose.  Those are printed under --all, never as
findings.
"""
import json
import pathlib
import sys

from migration_c_scan import SHAPES, scan

SHAPE_NAMES = [name for name, _ in SHAPES]


ROOT = pathlib.Path(__file__).resolve().parent.parent


def pairs(root=ROOT):
    for twin in sorted(pathlib.Path(root, "articles_physics_simplified").glob("*_simplified.md")):
        parent = pathlib.Path(root, "articles_physics") / twin.name.replace("_simplified", "")
        if parent.exists():
            yield parent, twin


def shapes_of(path):
    row = scan(path)
    if row is None:
        return None, {name: 0 for name in SHAPE_NAMES}
    return row, {name: row["counts"].get(name, 0) for name in SHAPE_NAMES}


def main(argv):
    verbose = "--all" in argv
    out = []
    for parent, twin in pairs():
        p_row, p_s = shapes_of(parent)
        t_row, t_s = shapes_of(twin)
        p_work = sum(p_s[n] for n in ("c2", "ct", "quo", "mc", "bare"))
        t_work = sum(t_s[n] for n in ("c2", "ct", "quo", "mc", "bare"))
        only_p = sorted(n for n in SHAPE_NAMES if p_s[n] and not t_s[n])
        only_t = sorted(n for n in SHAPE_NAMES if t_s[n] and not p_s[n])
        roles = (p_row["role"] if p_row else "clean", t_row["role"] if t_row else "clean")
        live = "open" in roles and "exempt" not in roles
        out.append(
            {
                "parent": str(parent),
                "twin": str(twin),
                "roles": roles,
                "work": (p_work, t_work),
                "only_parent": only_p,
                "only_twin": only_t,
                "live": live,
            }
        )
    findings = [r for r in out if r["live"] and (r["only_parent"] or r["only_twin"])]
    findings.sort(key=lambda r: -(abs(r["work"][0] - r["work"][1])))
    for r in findings if verbose else findings[:40]:
        print(
            f"{r['roles'][0]:7s}{r['work'][0]:5d} | {r['roles'][1]:7s}{r['work'][1]:5d}"
            f"  only parent: {','.join(r['only_parent']) or '-':28s}"
            f"  only twin: {','.join(r['only_twin']) or '-':28s}"
            f"  {pathlib.Path(r['parent']).name}"
        )
    print(f"pairs {len(out)}  findings {len(findings)}  live pairs {sum(1 for r in out if r['live'])}")
    if "--json" in argv:
        pathlib.Path(argv[argv.index("--json") + 1]).write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]) or 0)
