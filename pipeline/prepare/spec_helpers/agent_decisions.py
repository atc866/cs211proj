#!/usr/bin/env python3
"""Expand the compact agent decision notation into the s05 decisions JSON.

Stage 5 in `--mode agent` reads `{task_id: {"conclusion": ..,
"key_endpoints": [{canonical_label, type, subtype}, ..]}}`. Writing that shape
by hand for ~1300 epochs costs several times more tokens than the answers
themselves, so an agent writes this line format instead and this script
expands it. `s05 --apply-decisions` still performs the real validation
(construct_spec_db.parse_llm_json against the controlled vocabulary); nothing
here decides what is or is not a legal endpoint, it only re-serializes.

    @@ 5.22.1.4.1.1@16.0.0
    > Specifies the sidelink Logical Channel Prioritization procedure ...
    sl-Priority|E|PAR
    sidelink Logical Channel Prioritization procedure|B
    SBj > 0|C
    cap SBj at the sidelink bucket size|O

A `>` line is the conclusion (repeat the marker to continue on a second line).
Every other non-blank line is `canonical_label|type[|subtype]`:

    type     E=ENTITY  B=BEHAVIOR  C=CONDITION  O=OBLIGATION
    subtype  ENTITY only; omitted -> OTHER. MSG CON IE PAR ST TMR EV CH
             PE FEA VAL OTH, or the full vocabulary label.

Usage:  python agent_decisions.py in.txt out.json
"""
import json
import sys
from pathlib import Path

TYPES = {"E": "ENTITY", "B": "BEHAVIOR", "C": "CONDITION", "O": "OBLIGATION"}
SUBTYPES = {
    "MSG": "MESSAGE", "CON": "CONTAINER", "IE": "IE", "PAR": "PARAMETER",
    "ST": "STATE", "TMR": "TIMER", "EV": "EVENT", "CH": "CHANNEL",
    "PE": "PROTOCOL_ENTITY", "FEA": "FEATURE", "VAL": "VALUE", "OTH": "OTHER",
}


def expand(text: str) -> dict:
    out: dict[str, dict] = {}
    task = None
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("@@"):
            task = line[2:].strip()
            if not task:
                raise SystemExit(f"line {n}: '@@' with no task_id")
            out[task] = {"conclusion": "", "key_endpoints": []}
            continue
        if task is None:
            raise SystemExit(f"line {n}: content before the first '@@ task_id'")
        if line.startswith(">"):
            piece = line[1:].strip()
            cur = out[task]["conclusion"]
            out[task]["conclusion"] = (cur + " " + piece).strip() if cur else piece
            continue
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 2:
            raise SystemExit(f"line {n}: expected 'label|type[|subtype]': {raw!r}")
        label, code = parts[0], parts[1].upper()
        etype = TYPES.get(code, code)
        sub = parts[2].upper() if len(parts) > 2 else ""
        subtype = SUBTYPES.get(sub, sub) if sub else (
            "OTHER" if etype == "ENTITY" else etype)
        out[task]["key_endpoints"].append({
            "canonical_label": label, "type": etype, "subtype": subtype})
    return out


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        raise SystemExit(__doc__)
    src, dst = Path(argv[0]), Path(argv[1])
    data = expand(src.read_text(encoding="utf-8"))
    empty = [t for t, d in data.items() if not d["conclusion"]]
    if empty:
        raise SystemExit(f"tasks with no conclusion: {empty}")
    dst.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n",
                   encoding="utf-8")
    n_eps = sum(len(d["key_endpoints"]) for d in data.values())
    print(f"[agent_decisions] {len(data)} tasks, {n_eps} endpoints -> {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
