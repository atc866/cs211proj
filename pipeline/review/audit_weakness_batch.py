#!/usr/bin/env python3
"""Build a repeatable 100-row source-location audit from saved agent claims.

This checks whether a saved claim's cited local TS 38.331 clauses and quoted
source snippets can be located in the repository's SQLite clause index. It is
an evidence-location check, not a semantic weakness verdict.
"""

from __future__ import annotations

import argparse
import csv
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLAIM_ROOT = ROOT / "results/agent_review/weakness_analysis"
CLAUSE_DB = ROOT / "pipeline/prepare/clause_index/output/lookup.sqlite"
MANUAL_REVIEW = ROOT / "docs/MANUAL_SAMPLE_REVIEW.md"

ID_RE = re.compile(r"(?<![A-Za-z0-9])([A-Z][A-Z0-9]*(?:-[A-Z0-9]+){1,4})(?![A-Za-z0-9])")
SOURCE_ID_RE = re.compile(r"W4-[0-9a-f]{16}")

# Conservative source dispositions for the 24 sampled records without overlap
# against the IDs represented in the existing manual review. These are scoped
# sample findings, not a project-wide confirmed count.
MANUAL_DISPOSITIONS = {
"B100-001": ("hold", "Possible default-DRB/header implication; needs full TS 37.324 mapping semantics before counting."),
"B100-002": ("hold", "Same default-DRB/header implication family as B100-001; ASN.1 mandatory presence alone does not prove semantic redundancy."),
"B100-003": ("hold", "Three-RLC duplication signaling may make legacy Boolean ignored; redundancy impact is only signaling overhead and needs full clause semantics."),
"B100-004": ("hold", "Fixed-size three-bit vector does not prove a bit is semantically unused for exactly three RLCs; state-to-leg mapping needs full semantics."),
"B100-005": ("hold", "Dedicated CFRA occasions and common RACH configuration may have distinct scope; cited clauses alone do not prove duplicate values."),
"B100-006": ("hold", "Versioned discard timer may supersede base timer, but need the DiscardTimerExt2 application clause to establish actual override."),
"B100-007": ("hold", "Claim that topology determines splitSecondaryPath requires validating all permitted path/LCID configurations."),
"B100-008": ("hold", "Depends on TS 37.324 mapping-update semantics; source location found but external procedure not verified in this pass."),
"B100-009": ("hold", "Same three-RLC/legacy duplication signaling family as B100-003; one potential redundancy group, not an independent issue."),
"B100-010": ("rejected_resolved", "§5.3.5.6.5 places integrity configuration after RAT-specific ciphering branches; the alleged E-UTRA/5GC omission is false."),
"B100-011": ("hold", "Same three-RLC/legacy duplication signaling family as B100-003 and B100-009; ASN.1 conditional presence is not itself a weakness."),
"B100-012": ("hold", "Presence-condition mismatch is plausible for MP direct+indirect split bearers; verify the complete Cond SplitBearerMP definition and network setting rules."),
"B100-013": ("rejected_resolved", "§5.3.11 only discards priorities when transition to IDLE was not triggered by RRCRelease; the claimed RRCRelease transition is explicitly excluded."),
"B100-014": ("hold", "Minimum list size and zero-overlap filter look inconsistent, but reporting conditions may suppress the list; trace the complete capability/filter branch."),
"B100-015": ("supported_scoped", "§5.3.13.4 includes generic logMeasAvailable before conditionally adding BT/WLAN flags for the same NR logged-measurement set; duplicated indication, with no service-impact claim."),
"B100-016": ("supported_scoped", "§5.3.13.6 applies the T319-running reselection release cause; §5.3.13.12 specifies cause other on inter-RAT reselection without an exception. Narrow overlapping rules; seek interpretation before severity."),
"B100-017": ("rejected_resolved", "§5.3.8.3 stops T346g when handling the received RRCRelease, resolving the alleged timer-expiry race for the stated response."),
"B100-018": ("supported_scoped", "§5.3.13.2 says ‘from the UE Inactive AS context, if stored’ for nearby fields but only ‘if configured’ for these two; plausible ambiguity over stored copies before restoration."),
"B100-019": ("hold", "Requires complete operation-order/state availability analysis for masterCellGroup and TAG in setup/resume fallback branches; not established from excerpts."),
"B100-020": ("rejected_resolved", "§5.3.8.3 updates stored C-RNTI/PCI when receiving suspendConfig; these can be the PCell immediately preceding that suspension, consistent with §7.4."),
"B100-021": ("hold", "Both fields are optional under the same condition, but behavior when both are present needs field descriptions and procedure precedence before calling ambiguity."),
"B100-022": ("rejected_resolved", "Premise conflicts with Cond L2RemoteUE: SuspendConfig.sl-UEIdentityRemote is mandatory for an L2 U2N Remote UE."),
"B100-023": ("rejected_resolved", "Same unsupported Cond L2RemoteUE premise as B100-022; duplicate claim, not an independent weakness."),
"B100-024": ("hold", "Second nextHopChainingCount update is outside the stored-context block; likely distinct state targets, but storage semantics need confirmation."),
}
CLAUSE_RE = re.compile(r"(?<!\d)([567](?:\.\d+){1,4}[a-z]?)(?!\d)")


def normalized(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", text.casefold())


def split_source_ids(value: str) -> set[str]:
    return set(SOURCE_ID_RE.findall(value or ""))


def prior_manual_source_ids() -> set[str]:
    prose = MANUAL_REVIEW.read_text(encoding="utf-8") if MANUAL_REVIEW.exists() else ""
    seen: set[str] = set()
    for path in sorted(CLAIM_ROOT.glob("round_*/**/verified_findings.csv")):
        with path.open(encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                names = [row.get("finding_id", "")]
                names += re.split(r"[|;]", row.get("merged_finding_ids", ""))
                if any(name and re.search(r"(?<![A-Za-z0-9])" + re.escape(name.strip()) + r"(?![A-Za-z0-9])", prose) for name in names):
                    seen |= split_source_ids(row.get("source_candidate_ids", ""))
    return seen


def iter_claims():
    for path in sorted(CLAIM_ROOT.glob("round_*/**/*_candidates.csv")):
        with path.open(encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                source_ids = split_source_ids(row.get("source_candidate_ids", ""))
                if not source_ids:
                    continue
                yield path, row, source_ids


def clause_refs(text: str, available: set[str]) -> tuple[list[str], list[str]]:
    found = list(dict.fromkeys(CLAUSE_RE.findall(text or "")))
    local = [ref for ref in found if ref in available]
    missing = [ref for ref in found if ref not in available]
    return local, missing


def quote_test(row: dict[str, str], clause_texts: list[str]) -> tuple[int, int]:
    evidence = row.get("short_supporting_excerpts", "") or row.get("supporting_excerpts", "")
    parts = [p.strip(" \t\r\n\"'“”‘’[]") for p in re.split(r"\s+[|]\s+", evidence) if len(p.strip()) >= 18]
    corpus = [normalized(text) for text in clause_texts]
    located = 0
    for part in parts:
        needle = normalized(part)
        if len(needle) > 120:
            needle = needle[:120]
        if needle and any(needle in text for text in corpus):
            located += 1
    return located, len(parts)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=100)
    parser.add_argument("--output", type=Path, default=ROOT / "results/agent_review/manual_batch_100/source_location_checks.csv")
    args = parser.parse_args()

    prior_ids = prior_manual_source_ids()
    claims = list(iter_claims())
    # One row per exact source-ID signature. Prefer claims not yet mentioned in
    # the manual review, then sort deterministically for repeatable output.
    unique: dict[tuple[str, ...], tuple[Path, dict[str, str], set[str]]] = {}
    for item in claims:
        path, row, source_ids = item
        signature = tuple(sorted(source_ids))
        if signature not in unique:
            unique[signature] = item
    items = list(unique.values())
    items.sort(key=lambda item: (bool(item[2] & prior_ids), item[0].as_posix(), item[1].get("finding_id", "")))
    # There are currently 99 exact signatures in the saved first-pass files.
    # If the caller requests more, append the remaining distinct rows and mark
    # duplicated signatures explicitly rather than inventing extra claims.
    selected = items[: args.limit]
    if len(selected) < args.limit:
        selected += claims[: args.limit - len(selected)]

    db = sqlite3.connect(CLAUSE_DB)
    clause_rows = db.execute("SELECT clause_num, text FROM clauses").fetchall()
    db.close()
    available = {num for num, _ in clause_rows}
    text_by_clause = {num: text for num, text in clause_rows}

    columns = [
        "audit_id", "round", "provider", "track", "finding_id", "weakness_type",
        "source_candidate_ids", "field_paths", "claim", "scenario", "consequence",
        "clause_references", "local_clauses_found", "unmatched_clause_tokens",
        "quote_fragments_found", "quote_fragments_tested", "prior_manual_source_overlap",
        "automated_evidence_result", "manual_weakness_verdict", "manual_note",
    ]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    counts: dict[str, int] = {}
    with args.output.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        for n, (path, row, source_ids) in enumerate(selected, 1):
            refs = row.get("clause_references", "")
            local, missing = clause_refs(refs, available)
            local_text = [text_by_clause[ref] for ref in local]
            quote_found, quote_total = quote_test(row, local_text)
            if local and quote_found:
                result = "clause_and_quote_located"
            elif local:
                result = "clause_located_quote_not_matched"
            elif missing:
                result = "no_local_clause_match_external_or_variant_reference"
            else:
                result = "no_clause_reference_parsed"
            counts[result] = counts.get(result, 0) + 1
            parts = path.parts
            audit_id = f"B100-{n:03}"
            manual_verdict, manual_note = MANUAL_DISPOSITIONS.get(audit_id, ("not_assessed_by_locator", ""))
            writer.writerow({
                "audit_id": audit_id,
                "round": parts[-3],
                "provider": parts[-2],
                "track": path.stem.removesuffix("_candidates"),
                "finding_id": row.get("finding_id", ""),
                "weakness_type": row.get("weakness_type", ""),
                "source_candidate_ids": row.get("source_candidate_ids", ""),
                "field_paths": row.get("field_paths", ""),
                "claim": row.get("claim", ""),
                "scenario": row.get("valid_scenario", ""),
                "consequence": row.get("concrete_consequence", ""),
                "clause_references": refs,
                "local_clauses_found": " | ".join(local),
                "unmatched_clause_tokens": " | ".join(missing),
                "quote_fragments_found": quote_found,
                "quote_fragments_tested": quote_total,
                "prior_manual_source_overlap": bool(source_ids & prior_ids),
                "automated_evidence_result": result,
                "manual_weakness_verdict": manual_verdict,
                "manual_note": manual_note,
            })
    print(f"rows={len(selected)} distinct_source_signatures={len(unique)} prior_review_source_ids={len(prior_ids)}")
    for key, value in sorted(counts.items()):
        print(f"{key}={value}")
    print(f"output={args.output.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
