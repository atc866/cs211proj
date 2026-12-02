#!/usr/bin/env python3
"""Print a batch's tasks as compact diffs against the previous epoch.

`s05 --emit-tasks` already writes a .md whose successive same-clause tasks are
rendered as diffs, but the FIRST task of each clause is rendered in full. When
an agent has already summarized earlier epochs of that clause, re-reading the
whole body buys nothing. This prints diff-only for every task that has a
predecessor in the batch, with long lines elided in the middle so a 20 kB
normative paragraph does not swamp the change that matters.

Usage:  python batch_diff.py agent_llm/batch_009.json [max_line_chars]
"""
import difflib
import signal
import json
import sys
from pathlib import Path


def span(t):
    p = t["prompt"]
    if t["is_leaf"]:
        a, b = p.index("<clause_text>"), p.index("</clause_text>")
    else:
        a, b = p.index("<intro_text>"), p.index("</subclauses>")
    return p[a:b].splitlines()


def elide(line, limit):
    if len(line) <= limit:
        return line
    half = limit // 2
    return f"{line[:half]} …[{len(line) - limit} chars]… {line[-half:]}"


def main(argv):
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    path = Path(argv[0])
    limit = int(argv[1]) if len(argv) > 1 else 300
    tasks = json.loads(path.read_text(encoding="utf-8"))["tasks"]
    # Seed the diff base with the epoch immediately preceding the batch's first
    # task, so a clause already summarized in an earlier batch is still shown as
    # a delta rather than in full.
    prev_num = prev = None
    if tasks:
        first = tasks[0]
        db = path.parent.parent
        vers = json.loads((db / "versions.json").read_text())["versions"]
        def pd(v): return tuple(int(x) for x in v.split("."))
        want = pd(first["valid_from"])
        base = None
        for v in vers:
            if pd(v["dotted"]) < want:
                base = v
        if base is not None:
            key = first["clause_num"]
            key = key[6:] if key.startswith("Annex ") else key
            for ln in (db / "snapshots" / base["tag"] / "clauses.jsonl").open():
                c = json.loads(ln)
                if c["clause_num"] == key:
                    prev_num = first["clause_num"]
                    prev = ("<clause_text>\n" + c["text"]).splitlines()
                    print(f"(diff base: {key}@{base['dotted']})")
                    break
    for t in tasks:
        cur = span(t)
        print(f"\n## TASK {t['task_id']}  \"{t['clause_title']}\"  "
              f"{t['release_from']}  {'leaf' if t['is_leaf'] else 'PARENT'}")
        if t["clause_num"] == prev_num and prev is not None:
            d = list(difflib.unified_diff(prev, cur, lineterm="", n=0))
            print(f"(diff vs previous epoch, {len(d)} lines)")
            for line in d[2:]:
                print(elide(line, limit))
        else:
            for line in cur:
                print(elide(line, limit))
        prev_num, prev = t["clause_num"], cur
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
