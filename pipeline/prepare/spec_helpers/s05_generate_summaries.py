#!/usr/bin/env python3
"""Step 5 - Fill in summaries, key endpoints and entities for every epoch.

The summarization logic is deliberately IDENTICAL to the single-version clause
database builder `evolution_graph_construction/construct_spec_db.py`: this
script imports that module's prompts, its Anthropic client and its strict JSON
validator rather than restating them, so the two databases can never drift
apart again. What this script adds is the epoch dimension - the same logic is
applied once per (clause, validity window) instead of once per clause.

Aligned with construct_spec_db.py:

  * LEAF_PROMPT / PARENT_PROMPT           imported verbatim
  * call_anthropic / parse_llm_json       imported verbatim (strict: an
                                          out-of-vocabulary endpoint type is a
                                          hard error, the epoch is marked
                                          FAILED and retried on the next run)
  * the controlled endpoint vocabulary    loaded through endpoint_vocab.py from
                                          audit_config.json.vocab_path, so the
                                          epoch DB and the legacy snapshot are
                                          typed against the same ontology
  * bottom-up generation                  a leaf is summarized from its own
                                          body; a parent from its own intro
                                          text PLUS its children's conclusions
                                          and key endpoints. This is what stops
                                          a body-less parent clause such as
                                          5.4.3.1 from degenerating into a bare
                                          title.
  * conclusion_status / key_endpoints_status drive resume: an epoch is
    regenerated unless BOTH are "OK"; the file is rewritten after every call.

Epoch-specific rules:

  1. Entities: regex extraction over each epoch's body text, for ALL active
     epochs. This feeds the BM25/lexical channel and is independent of the LLM.
  2. status == "void"           -> deterministic void summary, no LLM call.
     needs_summary == True      -> generate (LLM or stub).
     needs_summary == False     -> inherit the SAME clause's previous epoch,
                                   summary AND key endpoints, summary_stale=true.
  3. A parent epoch's children are resolved at the parent epoch's `valid_from`:
     the child epochs in force at that version. Clauses are processed deepest
     clause-number first, and each clause's epochs in ascending `valid_from`,
     so a child conclusion always exists before the parent that consumes it.

Modes (config: summary.mode):
    anthropic - real LLM summaries + key endpoints, called over the API. This
                is the mode that produces a usable database when an API key is
                available.
    agent     - the SAME prompts and the SAME strict validation, but the model
                call is handed off to an agent session instead of the API. No
                key is needed. Two half-steps, run in a loop:

                  --emit-tasks   FILE  writes the ready work items (the exact
                                       prompt string each one would have sent)
                                       plus FILE.md, a compact rendering to
                                       read; deterministic rows (void,
                                       carry-forward) are filled and
                                       checkpointed in the same pass.
                  --apply-decisions FILE
                                       reads {task_id: reply} back, validates
                                       every reply through
                                       construct_spec_db.parse_llm_json against
                                       the controlled vocabulary, and merges it
                                       into clause_summary.jsonl.

                "Ready" means a leaf, or a parent whose children already hold
                OK conclusions at the parent epoch's valid_from - so looping
                emit/apply walks the tree bottom-up exactly as the API mode
                does, and a parent prompt is never built from missing children.
    stub      - offline placeholder: title + first body lines, parents rolled
                up from their children's titles. Stub epochs are marked
                conclusion_status="STUB" and key_endpoints_status="PENDING" so
                they can never be mistaken for finished records, and the script
                exits with a warning naming how many rows are still stubs.

Usage:  python s05_generate_summaries.py [--config config.yaml]
                                         [--mode anthropic|agent|stub]
                                         [--limit N] [--batch-chars N]
                                         [--emit-tasks FILE]
                                         [--apply-decisions FILE]
                                         [--only-clause 5.7] [--model ...]
                                         [--api-key ...] [--sleep 0.3]
                                         [--keep-stale-endpoints]
                                         [--regenerate-all]

A database left over from the pre-alignment stub mode is detected by its
summary template and regenerated automatically; `--regenerate-all` forces a
full rebuild regardless.
"""
import argparse
import difflib
import json
import os
import re
import sys
import time
from pathlib import Path

from speclib import (load_config, db_paths, epoch_input_path, read_jsonl,
                     write_jsonl, parse_dotted)

# The clause-conclusion builder is the single source of truth for the prompts,
# the API client and the endpoint validation. It lives in a sibling package.
_SCRIPTS_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_SCRIPTS_ROOT / "evolution_graph_construction"))
sys.path.insert(0, str(_SCRIPTS_ROOT))
import construct_spec_db as CSD          # noqa: E402
import endpoint_vocab as EV              # noqa: E402


def clause_depth(num: str) -> int:
    """Structural depth from the clause number itself ('5.4.3.1' -> 4).

    Used for the bottom-up order instead of the heading-derived `level`,
    because `parent` in the snapshots is computed lexically too, so depth by
    dots is what actually guarantees children before parents.
    """
    return len(str(num).split("."))


def extract_entities(text: str, cfg: dict) -> list[str]:
    ents: list[str] = []
    seen = set()
    for pat in cfg["entities"]["patterns"]:
        for m in re.finditer(pat, text):
            tok = m.group(0)
            if tok.lower() not in seen:
                seen.add(tok.lower())
                ents.append(tok)
    return ents[: cfg["entities"]["max_entities_per_clause"]]


def stub_summary(num: str, title: str, body: str, children: list[dict]) -> str:
    """Offline placeholder. Never passed off as a generated summary.

    A parent with no body of its own is rolled up from its children's titles,
    so it does not degenerate into `Clause 5.4.3.1 (Logical channel
    prioritization).` the way a body-only stub does.
    """
    first = " ".join(body.split("\n")[:2])[:300].strip()
    if first:
        return f"Clause {num} ({title}). {first}"
    if children:
        kids = "; ".join(f"{c['clause_num']} {c['clause_title']}"
                         for c in children[:12])
        return (f"Clause {num} ({title}). Covers the following sub-clauses: "
                f"{kids}.")
    return f"Clause {num} ({title})."


def looks_like_stub(ep: dict) -> bool:
    """True when a summary is the offline placeholder, not a generated one.

    The pre-alignment s05 ran in stub mode and wrote `Clause {num} ({title}).
    {first two body lines}` with no status field to say so. Those rows must be
    regenerated, not mistaken for finished conclusions, so they are detected by
    their template. A generated conclusion never opens with that exact prefix.
    """
    summary = (ep.get("summary") or "").strip()
    if not summary:
        return False
    prefix = "Clause %s (%s)." % (ep.get("clause_num"), ep.get("clause_title"))
    return summary.startswith(prefix)


def migrate(ep: dict) -> dict:
    """Bring a row written by an older s05 up to the aligned record shape.

    Mirrors `construct_spec_db.load_or_init_db`: a row that already holds a
    generated conclusion keeps it and only its endpoints are refilled. A row
    holding a stub is marked STUB so this run replaces it.
    """
    ep.setdefault("key_endpoints", [])
    ep.setdefault("key_endpoints_status",
                  "OK" if ep.get("key_endpoints") else "PENDING")
    if "conclusion_status" not in ep:
        if not ep.get("summary"):
            ep["conclusion_status"] = "PENDING"
        elif looks_like_stub(ep):
            ep["conclusion_status"] = "STUB"
            ep.setdefault("conclusion_source_model", "stub")
        else:
            ep["conclusion_status"] = "OK"
    ep.setdefault("conclusion_source_model", None)
    ep.setdefault("entities", [])
    ep.setdefault("summary_stale", False)
    return ep


def load_decisions(path: Path) -> dict:
    """{task_id: reply} from an agent decision file.

    Three shapes are accepted, because they are the three an agent naturally
    writes: a bare mapping, a mapping under a "decisions" key, and a list of
    objects each carrying its own task_id. A reply may be the raw model text
    or the already-parsed object; `parse_llm_json` validates either.
    """
    raw = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(raw, dict) and "decisions" in raw:
        raw = raw["decisions"]
    if isinstance(raw, list):
        out = {}
        for i, item in enumerate(raw):
            if not isinstance(item, dict) or not item.get("task_id"):
                raise SystemExit(f"[s05] decisions[{i}] has no task_id")
            tid = item["task_id"]
            out[tid] = item.get("reply", item)
        return out
    if not isinstance(raw, dict):
        raise SystemExit(f"[s05] {path}: expected an object or a list")
    return raw


def write_tasks(path: Path, tasks: list[dict], cfg: dict, vocab, model: str,
                n_epochs: int) -> None:
    """Write the batch as JSON (the audit record) and .md (the reading view).

    The JSON holds each task's exact prompt string, so the handoff can be
    replayed against the API and compared. The .md carries the shared
    instruction block once and then only what differs per task, so an agent
    reading the batch does not pay for the same 600-token preamble N times.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({
        "spec": cfg["spec_number"],
        "model": model,
        "vocab_path": vocab.path,
        "vocab_hash": vocab.vocab_hash,
        "max_key_endpoints": cfg["summary"].get("max_key_endpoints"),
        "n_epochs": n_epochs,
        "n_tasks": len(tasks),
        "tasks": tasks,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    ts = cfg["spec_number"]
    ts = f"TS {ts[:2]}.{ts[2:]}" if len(ts) == 5 and ts.isdigit() else ts
    lines = [
        f"# s05 batch - {ts} - {len(tasks)} tasks",
        "",
        "Answer EVERY task below. Write one JSON object per task into the",
        "decisions file, keyed by task_id:",
        "",
        '    {"<task_id>": {"conclusion": "...", "key_endpoints": [',
        '       {"canonical_label": "...", "type": "...", "subtype": "..."}]}}',
        "",
        "## Shared requirements (identical to the API prompt)",
        "",
        "- conclusion: at most 120 tokens, 1-3 sentences, present tense, no",
        "  marketing language; state the clause's function and scope, not a",
        "  paraphrase of every rule; preserve specification-native identifiers",
        "  exactly; do not mention information absent from the input.",
        "- For a PARENT task, summarize the common function of the sub-clauses",
        "  from the supplied child conclusions; do not enumerate every one.",
        f"- key_endpoints: up to {cfg['summary'].get('max_key_endpoints')} stable"
        " dependency-edge endpoints",
        "  defined or centrally used in the clause. canonical_label must name a",
        "  stable semantic endpoint, not a sentence fragment or a local",
        "  Boolean/timing/value qualifier. Do not invent endpoints absent from",
        "  the text. Use every top-level type the clause supports.",
        f"- type MUST be one of: {', '.join(vocab.types)}",
        f"- when type is ENTITY, subtype MUST be one of: "
        f"{', '.join(vocab.entity_subtypes)}",
        "- for every other top-level type, subtype equals the type.",
        "",
        "---",
        "",
    ]
    prev_num = prev_span = None
    for t in tasks:
        kind = "leaf" if t["is_leaf"] else "PARENT"
        lines.append(f"## TASK {t['task_id']}")
        lines.append(f"clause {t['clause_num']} \"{t['clause_title']}\" | "
                     f"version {t['valid_from']} | {t['release_from']} | {kind}")
        lines.append("")
        # the task-specific span of the prompt: everything the shared block
        # above does not already state.
        span = task_span(t)
        if t["is_leaf"] and t["clause_num"] == prev_num and prev_span:
            # Successive epochs of one clause are the common case (a clause is
            # re-summarized at every version whose body moved by >= 3 lines)
            # and they differ by a handful of lines. Rendering the delta keeps
            # the batch readable without re-stating a 20 kB body per version;
            # the exact full prompt stays in the JSON beside this file.
            delta = list(difflib.unified_diff(
                prev_span.splitlines(), span.splitlines(),
                fromfile=f"{t['clause_num']}@previous task",
                tofile=f"{t['clause_num']}@{t['valid_from']}",
                lineterm="", n=1))
            if delta and len("\n".join(delta)) < len(span) * 0.9:
                lines.append("SAME CLAUSE as the previous task. Changes only:")
                lines.append("```diff")
                lines.extend(delta)
                lines.append("```")
                lines.append("")
                prev_span = span
                continue
        lines.append(span)
        lines.append("")
        prev_num, prev_span = t["clause_num"], span
    path.with_suffix(".md").write_text("\n".join(lines), encoding="utf-8")


def task_span(t: dict) -> str:
    """The part of a task's prompt that is specific to the clause epoch."""
    prompt = t["prompt"]
    if t["is_leaf"]:
        a = prompt.index("<clause_text>")
        b = prompt.index("</clause_text>") + len("</clause_text>")
    else:
        a = prompt.index("<intro_text>")
        b = prompt.index("</subclauses>") + len("</subclauses>")
    return prompt[a:b]


def mark_stale_vocab(epochs: list[dict], report_path: Path, vocab,
                     keep: bool) -> int:
    """Flag endpoints typed against a different vocabulary for regeneration."""
    previous = None
    if report_path.is_file():
        try:
            previous = json.loads(report_path.read_text(encoding="utf-8")).get(
                "endpoint_vocab_hash")
        except ValueError:
            previous = None
    if previous is None or previous == vocab.vocab_hash:
        return 0
    stale = [e for e in epochs if e.get("key_endpoints_status") == "OK"]
    if keep:
        print(f"[s05] WARNING: endpoints were built against vocab_hash "
              f"{previous}; {len(stale)} rows keep the old typing "
              f"(--keep-stale-endpoints)", file=sys.stderr)
        return 0
    for e in stale:
        e["key_endpoints_status"] = "STALE_VOCAB"
    print(f"[s05] NOTE: endpoint vocabulary changed ({previous} -> "
          f"{vocab.vocab_hash}); {len(stale)} rows marked STALE_VOCAB and will "
          f"be regenerated", file=sys.stderr)
    return len(stale)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=Path(__file__).parent / "config.yaml")
    ap.add_argument("--mode", choices=["stub", "anthropic", "agent"],
                    default=None)
    ap.add_argument("--limit", type=int, default=None,
                    help="max LLM calls this run (resume later)")
    ap.add_argument("--emit-tasks", default=None,
                    help="agent mode: write ready work items to this JSON file "
                         "(and a compact .md rendering beside it)")
    ap.add_argument("--apply-decisions", default=None,
                    help="agent mode: merge {task_id: reply} from this JSON "
                         "file into the database")
    ap.add_argument("--batch-chars", type=int, default=55000,
                    help="agent mode --emit-tasks: stop the batch once this "
                         "many characters of clause body have been emitted")
    ap.add_argument("--only-clause", default=None,
                    help="regenerate one clause number only")
    ap.add_argument("--model", default=None)
    ap.add_argument("--api-key", default=None)
    ap.add_argument("--sleep", type=float, default=None)
    ap.add_argument("--max-key-endpoints", type=int, default=None)
    ap.add_argument("--audit-config", default=None,
                    help="audit_config.json holding vocab_path "
                         f"(default: {EV.DEFAULT_CONFIG_PATH})")
    ap.add_argument("--keep-stale-endpoints", action="store_true",
                    help="keep endpoints typed with a superseded vocabulary "
                         "instead of regenerating them")
    ap.add_argument("--regenerate-all", action="store_true",
                    help="ignore existing conclusions and rebuild every "
                         "non-void epoch from scratch")
    args = ap.parse_args()

    cfg = load_config(args.config)
    scfg = cfg["summary"]
    mode = args.mode or scfg["mode"]
    if (args.emit_tasks or args.apply_decisions) and mode != "agent":
        mode = "agent"
    if mode == "agent" and not (args.emit_tasks or args.apply_decisions):
        sys.exit("[s05] ERROR: --mode agent needs --emit-tasks FILE or "
                 "--apply-decisions FILE")
    if args.emit_tasks and args.apply_decisions:
        sys.exit("[s05] ERROR: --emit-tasks and --apply-decisions are separate "
                 "half-steps; run them one at a time")
    model = args.model or scfg.get("model") or CSD.DEFAULT_MODEL
    sleep_s = args.sleep if args.sleep is not None else scfg.get("batch_sleep_s", 0.3)
    max_body = scfg.get("max_body_chars", 12000)
    max_eps = (args.max_key_endpoints or scfg.get("max_key_endpoints")
               or CSD.DEFAULT_MAX_KEY_ENDPOINTS)
    audit_config = (args.audit_config or scfg.get("audit_config")
                    or EV.DEFAULT_CONFIG_PATH)

    paths = db_paths(cfg)
    manifest = json.loads(paths["versions"].read_text(encoding="utf-8"))
    src = epoch_input_path(paths)
    epochs = [migrate(e) for e in read_jsonl(src)]
    if args.regenerate_all:
        for e in epochs:
            if e["status"] != "void":
                e["conclusion_status"] = "PENDING"
                e["key_endpoints_status"] = "PENDING"
    n_stub = sum(1 for e in epochs if e["conclusion_status"] == "STUB")
    print(f"[s05] {len(epochs)} epochs from {src}")
    if n_stub:
        print(f"[s05] {n_stub} rows carry offline stub summaries and will be "
              f"regenerated")

    # -- the controlled endpoint vocabulary, shared with construct_spec_db ---
    try:
        vocab = EV.load_endpoint_vocab(audit_config)
    except EV.VocabError as exc:
        sys.exit(f"[s05] ERROR: {exc}")
    endpoint_ontology = {
        "vocab_path": vocab.path,
        "type_hints": vocab.type_hints_block(),
        "entity_subtypes": ", ".join(vocab.entity_subtypes),
        "type_union": vocab.type_union(),
    }
    print(f"[s05] endpoint vocabulary {vocab.path} ({vocab.vocab_hash})\n"
          f"      types           : {', '.join(vocab.types)}\n"
          f"      ENTITY subtypes : {', '.join(vocab.entity_subtypes)}")
    mark_stale_vocab(epochs, paths["report"], vocab, args.keep_stale_endpoints)

    spec = cfg["spec_number"]
    ts = f"{spec[:2]}.{spec[2:]}" if len(spec) == 5 and spec.isdigit() else spec

    # -- snapshot access ----------------------------------------------------
    snap_cache: dict[str, dict] = {}

    def snapshot_at(valid_from: str) -> tuple[str, dict]:
        """(version tag, {clause_num: record}) of the first version >= valid_from."""
        want = parse_dotted(valid_from)
        for v in manifest["versions"]:
            if parse_dotted(v["dotted"]) >= want:
                tag = v["tag"]
                if tag not in snap_cache:
                    snap_cache[tag] = {c["clause_num"]: c for c in read_jsonl(
                        paths["snapshots"] / tag / "clauses.jsonl")}
                return tag, snap_cache[tag]
        return "", {}

    def snapshot_key(clause_num: str) -> str:
        """Epoch clause number -> the key the snapshots use.

        s04 stores an annex as "Annex A" because that is what every consumer
        of the epoch DB resolves a reference to; the snapshots keep the bare
        heading letter "A". Strip the prefix on the way in.
        """
        return (clause_num[len("Annex "):]
                if clause_num.startswith("Annex ") else clause_num)

    def body_of(ep: dict) -> str:
        """An epoch's own text: the snapshot whose content_hash it carries."""
        _, snap = snapshot_at(ep["valid_from"])
        c = snap.get(snapshot_key(ep["clause_num"]))
        if c is not None and c["content_hash"] == ep["content_hash"]:
            return c["text"]
        return ""

    def children_of(ep: dict) -> list[dict]:
        """Child clause records of this epoch, as of its own valid_from."""
        _, snap = snapshot_at(ep["valid_from"])
        key = snapshot_key(ep["clause_num"])
        kids = [c for c in snap.values() if c.get("parent") == key]
        kids.sort(key=lambda c: [int(p) if p.isdigit() else p
                                 for p in re.split(r"(\d+)", c["clause_num"])
                                 if p])
        return kids

    # epoch of one clause in force at `version` - how a parent reads a child
    by_clause: dict[str, list[dict]] = {}
    for ep in epochs:
        by_clause.setdefault(ep["clause_num"], []).append(ep)
    for es in by_clause.values():
        es.sort(key=lambda e: parse_dotted(e["valid_from"]))

    def epoch_at(clause_num: str, version: str) -> dict | None:
        """The epoch of `clause_num` (snapshot or epoch spelling) at `version`."""
        b = parse_dotted(version)
        if clause_num not in by_clause and not clause_num[0].isdigit():
            clause_num = "Annex " + clause_num
        for e in by_clause.get(clause_num, []):
            if parse_dotted(e["valid_from"]) <= b and (
                    e["valid_until"] is None
                    or b < parse_dotted(e["valid_until"])):
                return e
        return None

    # -- 1) entities for all active epochs ----------------------------------
    for ep in epochs:
        if ep["status"] == "active" and not ep["entities"]:
            ep["entities"] = extract_entities(body_of(ep), cfg)

    # -- 2) summaries + key endpoints ---------------------------------------
    api_key = None
    if mode == "anthropic":
        api_key = (args.api_key or CSD.API_TOKEN
                   or os.environ.get("ANTHROPIC_API_KEY"))
        if not api_key:
            sys.exit("[s05] ERROR: no API key. Set ANTHROPIC_API_KEY or pass "
                     "--api-key (or run --mode agent --emit-tasks for the "
                     "in-session handoff, or --mode stub for a dry run).")

    decisions: dict[str, object] = {}
    if args.apply_decisions:
        decisions = load_decisions(Path(args.apply_decisions))
        print(f"[s05] {len(decisions)} decisions from {args.apply_decisions}")

    # Deepest clause number first, so a parent always reads finished children;
    # within a clause, ascending valid_from, so a carry-forward epoch inherits
    # from an already-filled predecessor.
    order = sorted(by_clause, key=lambda n: (-clause_depth(n), n))
    if args.only_clause:
        order = [n for n in order if n == args.only_clause]
        if not order:
            sys.exit(f"[s05] clause {args.only_clause} not found")

    def build_prompt(num: str, ep: dict) -> tuple[str, list[str], int]:
        """(prompt, children missing a conclusion, body chars).

        The single place a prompt is built, so the API mode and the agent
        handoff can never send different text for the same epoch.
        """
        body = body_of(ep)
        release = ep.get("release_from") or ""
        if ep["is_leaf"]:
            prompt = CSD.LEAF_PROMPT.format(
                ts="TS " + ts, release=release, version=ep["valid_from"],
                clause=num, title=ep["clause_title"],
                body=CSD.truncate(body or "(no body text)", max_body),
                max_key_endpoints=max_eps, **endpoint_ontology)
            return prompt, [], len(body)

        block, missing = [], []
        for c in children_of(ep):
            kep = epoch_at(c["clause_num"], ep["valid_from"])
            if kep and kep.get("summary") and kep["conclusion_status"] == "OK":
                keps = json.dumps(kep.get("key_endpoints") or [],
                                  ensure_ascii=False)
                block.append(f"{c['clause_num']}  {c['clause_title']}\n"
                             f"  -> {kep['summary']}\n  endpoints: {keps}")
            else:
                missing.append(c["clause_num"])
                block.append(f"{c['clause_num']}  {c['clause_title']}\n"
                             f"  -> (no conclusion yet)")
        prompt = CSD.PARENT_PROMPT.format(
            ts="TS " + ts, release=release, version=ep["valid_from"],
            clause=num, title=ep["clause_title"],
            body=CSD.truncate(body or "(none)", 8000),
            children_block="\n".join(block),
            max_key_endpoints=max_eps, **endpoint_ontology)
        return prompt, missing, len(body)

    def accept(ep: dict, reply) -> bool:
        """Validate one model reply and write it into the epoch.

        Exactly the validation the API mode applies: an out-of-vocabulary
        endpoint type or an empty conclusion is a hard error, the epoch is
        marked FAILED and a later run retries it.
        """
        text = reply if isinstance(reply, str) else json.dumps(
            reply, ensure_ascii=False)
        conclusion, endpoints = CSD.parse_llm_json(
            text, vocab, max_key_endpoints=max_eps)
        ep["summary"] = conclusion
        ep["key_endpoints"] = endpoints
        ep["key_endpoints_status"] = "OK"
        ep["conclusion_status"] = "OK"
        ep["conclusion_source_model"] = model
        ep["summary_stale"] = False
        return True

    calls = 0
    failed: list[str] = []
    tasks: list[dict] = []
    emitted_chars = 0
    emit_open = bool(args.emit_tasks)
    not_ready: list[str] = []
    unanswered: list[str] = []
    budget_hit = False
    for num in order:
        prev = None                      # previous epoch of THIS clause
        for ep in by_clause[num]:
            if ep["status"] == "void":
                ep["summary"] = f"Clause {num} is void in this range."
                ep["key_endpoints"] = []
                ep["key_endpoints_status"] = "OK"
                ep["conclusion_status"] = "OK"
                prev = ep
                continue
            if (ep["conclusion_status"] == "OK"
                    and ep["key_endpoints_status"] == "OK"):
                prev = ep
                continue

            # carry-forward: content barely changed, inherit the predecessor
            if not ep["needs_summary"] and prev is not None and prev.get("summary"):
                ep["summary"] = prev["summary"]
                ep["key_endpoints"] = list(prev.get("key_endpoints") or [])
                ep["key_endpoints_status"] = prev["key_endpoints_status"]
                ep["conclusion_status"] = prev["conclusion_status"]
                ep["conclusion_source_model"] = prev.get("conclusion_source_model")
                ep["summary_stale"] = True
                prev = ep
                continue

            if args.limit is not None and calls >= args.limit:
                budget_hit = True
                if mode == "agent" and args.emit_tasks:
                    emit_open = False
                    prev = ep
                    continue
                break

            body = body_of(ep)
            kids = [] if ep["is_leaf"] else children_of(ep)

            if mode == "stub":
                ep["summary"] = stub_summary(num, ep["clause_title"], body, kids)
                ep["key_endpoints"] = []
                ep["key_endpoints_status"] = "PENDING"
                ep["conclusion_status"] = "STUB"
                ep["conclusion_source_model"] = "stub"
                calls += 1
                prev = ep
                continue

            task_id = f"{num}@{ep['valid_from']}"

            # ---------------------------------------------------- agent mode
            if mode == "agent":
                if args.emit_tasks:
                    if not emit_open:
                        prev = ep
                        continue
                    if not ep["needs_summary"] and prev is not None:
                        # This epoch will inherit `prev` once `prev` is filled
                        # (the carry-forward branch above). Emitting it now
                        # would buy an answer the next pass throws away.
                        prev = ep
                        continue
                    prompt, missing, n_body = build_prompt(num, ep)
                    if missing:
                        # a parent whose children are not summarized yet: it
                        # becomes ready on a later pass, once they are.
                        not_ready.append(task_id)
                        prev = ep
                        continue
                    tasks.append({
                        "task_id": task_id,
                        "clause_num": num,
                        "clause_title": ep["clause_title"],
                        "valid_from": ep["valid_from"],
                        "valid_until": ep["valid_until"],
                        "release_from": ep.get("release_from") or "",
                        "is_leaf": ep["is_leaf"],
                        "body_chars": n_body,
                        "prompt": prompt,
                    })
                    emitted_chars += n_body
                    calls += 1
                    if emitted_chars >= args.batch_chars:
                        # stop adding work, but keep walking so the
                        # deterministic void / carry-forward rows this pass
                        # unlocked are still filled in.
                        emit_open = False
                    prev = ep
                    continue

                reply = decisions.get(task_id)
                if reply is None:
                    unanswered.append(task_id)
                    prev = ep
                    continue
                try:
                    accept(ep, reply)
                except Exception as exc:
                    print(f"  REJECTED {task_id}: {exc}", file=sys.stderr)
                    ep["conclusion_status"] = "FAILED"
                    ep["key_endpoints_status"] = "FAILED"
                    failed.append(task_id)
                calls += 1
                prev = ep
                continue

            # ------------------------------------------------ anthropic mode
            prompt, missing, _ = build_prompt(num, ep)
            if missing:
                print(f"  NOTE {task_id}: children missing conclusions: "
                      f"{missing}", file=sys.stderr)
            print(f"[{calls + 1}] {task_id}  {ep['clause_title']}")
            try:
                reply = CSD.call_anthropic(api_key, model, prompt)
                accept(ep, reply)
            except Exception as exc:      # keep going; a rerun retries it
                print(f"  FAILED {task_id}: {exc}", file=sys.stderr)
                ep["conclusion_status"] = "FAILED"
                ep["key_endpoints_status"] = "FAILED"
                failed.append(task_id)
            calls += 1
            prev = ep
            write_jsonl(paths["clause_summary"], epochs)   # checkpoint
            time.sleep(sleep_s)
        if budget_hit and not (mode == "agent" and args.emit_tasks):
            break

    if args.emit_tasks:
        out = Path(args.emit_tasks)
        write_tasks(out, tasks, cfg, vocab, model, len(epochs))
        remaining = sum(1 for e in epochs
                        if e["conclusion_status"] not in ("OK", "STUB")
                        or e["key_endpoints_status"] != "OK")
        print(f"[s05] emitted {len(tasks)} tasks "
              f"({emitted_chars} body chars) -> {out}\n"
              f"      compact rendering        -> {out.with_suffix('.md')}\n"
              f"      parents not ready yet    : {len(not_ready)}\n"
              f"      epochs still incomplete  : {remaining}")

    write_jsonl(paths["clause_summary"], epochs)

    # -- report -------------------------------------------------------------
    done = sum(1 for e in epochs if e["conclusion_status"] == "OK")
    stubs = sum(1 for e in epochs if e["conclusion_status"] == "STUB")
    eps_ok = sum(1 for e in epochs if e["key_endpoints_status"] == "OK")
    pending = [e for e in epochs
               if e["conclusion_status"] not in ("OK", "STUB")
               or e["key_endpoints_status"] != "OK"]
    if paths["report"].is_file():
        try:
            report = json.loads(paths["report"].read_text(encoding="utf-8"))
        except ValueError:
            report = {}
    else:
        report = {}
    report.update({
        "summary_mode": mode,
        "summary_model": model if mode in ("anthropic", "agent") else "stub",
        "endpoint_vocab_path": vocab.path,
        "endpoint_vocab_hash": vocab.vocab_hash,
        "n_epochs": len(epochs),
        "n_conclusion_ok": done,
        "n_conclusion_stub": stubs,
        "n_key_endpoints_ok": eps_ok,
        "n_incomplete": len(pending),
        "failed": failed[:50],
    })
    paths["report"].write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"\n[s05] mode={mode}: {calls} epochs processed this run\n"
          f"      conclusions OK   : {done}/{len(epochs)}\n"
          f"      key endpoints OK : {eps_ok}/{len(epochs)}\n"
          f"      -> {paths['clause_summary']}")
    if unanswered:
        print(f"[s05] {len(unanswered)} rows are still awaiting a decision "
              f"(not answered in this file), e.g. {unanswered[:5]}")
    if failed:
        print(f"[s05] failed (rerun to retry): {failed[:20]}"
              f"{' ...' if len(failed) > 20 else ''}")
    if stubs:
        print(f"[s05] WARNING: {stubs} rows are offline STUBS with no key "
              f"endpoints. This database is NOT usable for retrieval or clause "
              f"anchoring; rerun with --mode anthropic to fill them.",
              file=sys.stderr)
    if pending and not budget_hit and mode in ("anthropic", "agent"):
        print(f"[s05] {len(pending)} rows still incomplete; rerun to resume.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
