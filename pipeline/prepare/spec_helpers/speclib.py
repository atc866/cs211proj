"""Shared helpers for the spec clause-epoch extraction pipeline."""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, asdict
from pathlib import Path

import yaml

# ---------------------------------------------------------------- config ----

def load_config(config_path: str | Path) -> dict:
    cfg = yaml.safe_load(Path(config_path).read_text(encoding="utf-8"))
    spec = cfg["spec_number"]
    cfg["_specs_dir"] = Path(cfg["paths"]["specs_root"]) / spec
    cfg["_db_dir"] = Path(cfg["paths"]["db_root"]) / spec
    return cfg


def db_paths(cfg: dict) -> dict:
    d = cfg["_db_dir"]
    return {
        "versions": d / "versions.json",
        "snapshots": d / "snapshots",
        "diffs": d / "diffs",
        # s04 writes the epoch backbone here; s05 fills summaries and key
        # endpoints and writes `clause_summary`, which is the file every
        # consumer reads (clause_epoch_db.py, v3lib.py, load_inputs.py).
        "epochs": d / "epochs.jsonl",
        "clause_summary": d / "clause_summary.jsonl",
        "report": d / "build_report.json",
    }


def epoch_input_path(paths: dict):
    """The epoch file s05 resumes from: its own output if it exists, else s04's."""
    return (paths["clause_summary"] if paths["clause_summary"].is_file()
            else paths["epochs"])

# --------------------------------------------------------------- versions ----

VERSION_FILE_RE = re.compile(r"^v(\d+)_(\d+)_(\d+)\.docx$", re.IGNORECASE)


def parse_version_filename(name: str) -> tuple[int, int, int] | None:
    """'v16_07_00.docx' -> (16, 7, 0); None if the name doesn't match."""
    m = VERSION_FILE_RE.match(name)
    return tuple(int(g) for g in m.groups()) if m else None


def version_tag(v: tuple[int, int, int]) -> str:
    """(16, 7, 0) -> 'v16_07_00' (canonical tag used in all outputs)."""
    return f"v{v[0]:02d}_{v[1]:02d}_{v[2]:02d}"


def version_dotted(v: tuple[int, int, int]) -> str:
    """(16, 7, 0) -> '16.7.0' (matches CR cover-sheet `base` field)."""
    return ".".join(str(x) for x in v)


def parse_dotted(s: str) -> tuple[int, int, int]:
    """'16.7.0' -> (16, 7, 0)."""
    parts = [int(x) for x in s.strip().split(".")]
    while len(parts) < 3:
        parts.append(0)
    return tuple(parts[:3])


def release_of(v: tuple[int, int, int]) -> str:
    return f"Rel-{v[0]}"

# ----------------------------------------------------------------- clause ----

# "5", "5.4", "5.4.3.1.3", "6.1.3a" and annexes "A", "A.1" (normalized).
CLAUSE_NUM_RE = re.compile(r"^(\d+[a-z]?(?:\.\d+[a-z]?)*)\s*[\t ]\s*(\S.*)$")
ANNEX_RE = re.compile(
    r"^Annex\s+([A-Z])\s*(?:\((?:informative|normative)\)\s*)?:?\s*(.*)$",
    re.IGNORECASE,
)


def normalize_text(s: str) -> str:
    """Whitespace-normalize a clause body so cosmetic edits don't change hashes."""
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in s.splitlines()]
    return "\n".join(ln for ln in lines if ln)


def content_hash(s: str) -> str:
    return hashlib.sha256(normalize_text(s).encode("utf-8")).hexdigest()[:16]


def clause_sort_key(num: str):
    """Sort '5.4.10' after '5.4.9'; annex letters after numeric chapters."""
    parts = []
    for p in num.split("."):
        m = re.match(r"^(\d+)([a-z]?)$", p)
        if m:
            parts.append((0, int(m.group(1)), m.group(2)))
        else:
            parts.append((1, 0, p))  # annex letter
    return parts


def parent_of(num: str) -> str | None:
    return num.rsplit(".", 1)[0] if "." in num else None

# ------------------------------------------------------------------- IO -----

def write_jsonl(path: Path, records: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def read_jsonl(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        return [json.loads(ln) for ln in f if ln.strip()]

# ------------------------------------------------------------- epoch model --

@dataclass
class ClauseEpoch:
    spec: str
    clause_num: str
    clause_title: str
    level: int
    is_leaf: bool
    valid_from: str          # dotted version, inclusive
    valid_until: str | None  # dotted version, exclusive; None = still current
    born_in: str             # dotted version where clause_num first appeared
    status: str              # "active" | "void"
    release_from: str
    content_hash: str
    body_chars: int
    changed_by_versions: list  # versions whose diff opened this epoch
    needs_summary: bool
    summary: str | None
    summary_stale: bool
    entities: list
    # Filled by s05, with the same semantics construct_spec_db.py gives them:
    # `key_endpoints` are typed against the controlled endpoint vocabulary
    # (schemas/vocab.json) and the two status fields drive resume — an epoch is
    # regenerated unless BOTH are "OK".
    key_endpoints: list | None = None
    key_endpoints_status: str = "PENDING"   # OK | PENDING | FAILED | STALE_VOCAB
    conclusion_status: str = "PENDING"      # OK | PENDING | FAILED
    conclusion_source_model: str | None = None

    def __post_init__(self):
        if self.key_endpoints is None:
            self.key_endpoints = []

    def to_json(self) -> dict:
        return asdict(self)
