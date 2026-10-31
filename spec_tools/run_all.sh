#!/usr/bin/env bash
# Run the whole extraction pipeline for the spec configured in config.yaml.
#   ./run_all.sh                # default config.yaml
#   ./run_all.sh my_38331.yaml  # another spec's config
set -euo pipefail
cd "$(dirname "$0")"
CFG="${1:-config.yaml}"

python3 s01_discover_versions.py  --config "$CFG"
python3 s02_parse_snapshots.py    --config "$CFG"
python3 s03_diff_versions.py      --config "$CFG"
python3 s04_build_epochs.py       --config "$CFG"
python3 s05_generate_summaries.py --config "$CFG"

echo "---- done. sanity check: ----"
SPEC=$(python3 -c "import yaml,sys;print(yaml.safe_load(open('$CFG'))['spec_number'])")
DB=$(python3 -c "import yaml;c=yaml.safe_load(open('$CFG'));print(c['paths']['db_root'])")/"$SPEC"
FIRST=$(python3 -c "import json;print(json.load(open('$DB/versions.json'))['versions'][0]['dotted'])")
python3 s06_pool_query.py --db "$DB" --base "$FIRST" --leaves
