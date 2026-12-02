#!/usr/bin/env python3
"""Step 4 - Build the clause-epoch database (the pool(b) backbone).

Walks the ordered version list. The FIRST version seeds one open epoch per
clause. For each subsequent version, the corresponding diff file drives
incremental updates:

  modified clause  -> close the open epoch (valid_until = new version),
                      open a new epoch starting at the new version.
                      needs_summary = changed_lines >= regen_min_changed_lines
                      (otherwise the new epoch will inherit the previous
                      summary with summary_stale=true in step 5).
  added clause     -> open a new epoch (born_in = new version).
  voided clause    -> close the open epoch; open a status='void' placeholder
                      epoch (kept so old pools remain complete; excluded from
                      retrieval by the status filter).
  removed clause   -> close the open epoch (no successor).
  untouched clause -> nothing (the common case; this is where the cost saving
                      comes from).

Output: {db_root}/{spec}/epochs.jsonl  (one ClauseEpoch per line)
        {db_root}/{spec}/build_report.json (counters + regen workload)

Invariant checked at the end: for every clause_num, epochs are contiguous and
non-overlapping, so pool(b) matches exactly one epoch per clause for any b.

Usage:  python s04_build_epochs.py [--config config.yaml]
"""
import argparse
import json
from pathlib import Path

from speclib import (load_config, db_paths, read_jsonl, write_jsonl,
                     ClauseEpoch, parse_dotted)


def epoch_key(clause_num: str) -> str:
    """Snapshot clause number -> the key the epoch database uses.

    s02 keys an annex by its bare letter ("A"), because that is how the
    heading reads. Every consumer of the epoch DB - clause_index.py,
    clause_subgraph_extract.py, construct_spec_db.py - normalizes an annex
    reference to "Annex A", so that is the key an epoch must carry for a
    clause reference to resolve. The snapshots keep the bare letter; s05
    strips the prefix again when it reads a body out of a snapshot.
    """
    if clause_num and not clause_num[0].isdigit():
        return "Annex " + clause_num
    return clause_num


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=Path(__file__).parent / "config.yaml")
    args = ap.parse_args()

    cfg = load_config(args.config)
    spec = cfg["spec_number"]
    regen_min = cfg["diff"]["regen_min_changed_lines"]
    paths = db_paths(cfg)
    manifest = json.loads(paths["versions"].read_text(encoding="utf-8"))
    versions = manifest["versions"]

    snapshots = {v["tag"]: {c["clause_num"]: c for c in
                            read_jsonl(paths["snapshots"] / v["tag"] / "clauses.jsonl")}
                 for v in versions}

    closed: list[ClauseEpoch] = []
    open_epochs: dict[str, ClauseEpoch] = {}   # clause_num -> open epoch
    born: dict[str, str] = {}                  # clause_num -> dotted born_in

    def open_epoch(num: str, snap_clause: dict, dotted: str, release: str,
                   status: str, needs_summary: bool, changed_by: list) -> None:
        born.setdefault(num, dotted)
        open_epochs[num] = ClauseEpoch(
            spec=spec, clause_num=num,
            clause_title=snap_clause["clause_title"],
            level=snap_clause["level"], is_leaf=snap_clause["is_leaf"],
            valid_from=dotted, valid_until=None, born_in=born[num],
            status=status, release_from=release,
            content_hash=snap_clause["content_hash"],
            body_chars=snap_clause["body_chars"],
            changed_by_versions=changed_by,
            needs_summary=needs_summary, summary=None, summary_stale=False,
            entities=[],
            key_endpoints=[], key_endpoints_status="PENDING",
            conclusion_status="PENDING", conclusion_source_model=None,
        )

    def close_epoch(num: str, dotted_until: str) -> None:
        ep = open_epochs.pop(num)
        ep.valid_until = dotted_until
        closed.append(ep)

    # -- seed with the first version --------------------------------------
    v0 = versions[0]
    for num, c in snapshots[v0["tag"]].items():
        open_epoch(epoch_key(num), c, v0["dotted"], v0["release"],
                   c["status"], needs_summary=(c["status"] == "active"),
                   changed_by=[])

    # -- incremental walk --------------------------------------------------
    n_regen = n_carry = 0
    for a, b in zip(versions, versions[1:]):
        diff = json.loads((paths["diffs"] / f"{a['tag']}__{b['tag']}.json")
                          .read_text(encoding="utf-8"))
        snap_b = snapshots[b["tag"]]

        for m in diff["modified"]:
            num = m["clause_num"]
            regen = m["changed_lines"] >= regen_min
            n_regen += regen
            n_carry += (not regen)
            close_epoch(epoch_key(num), b["dotted"])
            open_epoch(epoch_key(num), snap_b[num], b["dotted"], b["release"],
                       "active", needs_summary=regen, changed_by=[b["tag"]])

        for v_ in diff["voided"]:
            num = v_["clause_num"]
            close_epoch(epoch_key(num), b["dotted"])
            open_epoch(epoch_key(num), snap_b[num], b["dotted"], b["release"],
                       "void", needs_summary=False, changed_by=[b["tag"]])

        for ad in diff["added"]:
            num = ad["clause_num"]
            open_epoch(epoch_key(num), snap_b[num], b["dotted"], b["release"],
                       snap_b[num]["status"], needs_summary=True,
                       changed_by=[b["tag"]])
            n_regen += 1

        for rm in diff["removed"]:
            close_epoch(epoch_key(rm["clause_num"]), b["dotted"])

        # renames are informational; treated as remove+add above unless a
        # manual override maps them (see README).

    epochs = closed + list(open_epochs.values())
    epochs.sort(key=lambda e: (e.clause_num, parse_dotted(e.valid_from)))

    # -- invariant check ---------------------------------------------------
    by_num: dict[str, list[ClauseEpoch]] = {}
    for e in epochs:
        by_num.setdefault(e.clause_num, []).append(e)
    overlaps, gaps, problems = [], [], []
    for num, es in by_num.items():
        for e1, e2 in zip(es, es[1:]):
            if e1.valid_until == e2.valid_from:
                continue
            if e1.valid_until is None:
                # an open epoch followed by another one: pool(b) would be
                # two-valued. Always a real defect.
                overlaps.append(f"{num}: open epoch from {e1.valid_from} "
                                f"precedes {e2.valid_from}")
                problems.append(overlaps[-1])
            elif parse_dotted(e1.valid_until) < parse_dotted(e2.valid_from):
                # the clause was removed and later reintroduced: the version
                # axis is not tiled, but pool(b) is still single-valued.
                gaps.append(f"{num}: absent/reintroduced "
                            f"{e1.valid_until} .. {e2.valid_from}")
            else:
                overlaps.append(f"{num}: overlap {e1.valid_until} "
                                f"vs {e2.valid_from}")
                problems.append(overlaps[-1])
    if problems:
        print("[s04] WARNING: epoch chain overlaps (pool(b) not single-valued):")
        for q in problems[:20]:
            print("   ", q)
    if gaps:
        print(f"[s04] {len(gaps)} clause(s) absent then reintroduced:")
        for q in gaps[:20]:
            print("   ", q)

    write_jsonl(paths["epochs"], [e.to_json() for e in epochs])

    report = {
        "spec": spec,
        "n_versions": len(versions),
        "n_epochs": len(epochs),
        "n_clause_ids": len(by_num),
        "n_needs_summary": sum(e.needs_summary for e in epochs),
        "n_carry_forward": n_carry,
        "n_open_current": sum(e.valid_until is None for e in epochs),
        "chain_overlaps": overlaps,
        "chain_gaps": gaps,
        "chain_problems": problems,
    }
    paths["report"].write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"[s04] {len(epochs)} epochs over {len(by_num)} clauses; "
          f"{report['n_needs_summary']} need summaries, "
          f"{n_carry} carry forward. -> {paths['epochs']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
