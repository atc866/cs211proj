#!/usr/bin/env bash
# One turn of the stage-5 agent loop:
#   ./next_batch.sh <n> <n+1>   apply agent_llm/dec_<n>.txt, emit batch <n+1>,
#                               and render it as compact diffs to /tmp/b<n+1>.txt
# Omit <n> (pass "-") to only emit.
set -euo pipefail
cd "$(dirname "$0")"
DB=/home/wing/chenwei/OAIRan/CR_test/design/spec_db/38321/agent_llm
if [ "$1" != "-" ]; then
  python3 agent_decisions.py "$DB/dec_$1.txt" "$DB/dec_$1.json"
  python3 s05_generate_summaries.py --apply-decisions "$DB/dec_$1.json" 2>&1 \
    | grep -E "conclusions OK|key endpoints OK|REJECTED|awaiting"
fi
python3 s05_generate_summaries.py --emit-tasks "$DB/batch_$2.json" \
    --batch-chars "${3:-400000}" --limit "${4:-45}" 2>&1 | grep -E "emitted|not ready"
python3 batch_diff.py "$DB/batch_$2.json" 240 > "/tmp/b$2.txt"
echo "rendered: $(wc -l < /tmp/b$2.txt) lines, $(wc -c < /tmp/b$2.txt) bytes, $(grep -c '^## TASK' /tmp/b$2.txt) tasks"
