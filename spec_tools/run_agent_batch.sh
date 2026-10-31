#!/usr/bin/env bash
# Emit the next stage-5 batch for the in-session agent to answer.
#   ./run_agent_batch.sh emit  <n>     -> agent_llm/batch_<n>.{json,md}
#   ./run_agent_batch.sh apply <n>     -> merge agent_llm/dec_<n>.json
set -euo pipefail
cd "$(dirname "$0")"
DB=/home/wing/chenwei/OAIRan/CR_test/design/spec_db/38321/agent_llm
mkdir -p "$DB"
case "$1" in
  emit)  python3 s05_generate_summaries.py --emit-tasks "$DB/batch_$2.json" \
             --batch-chars "${3:-400000}" --limit "${4:-45}" 2>&1 | grep -vE "^      (types|ENTITY subtypes)" ;;
  apply)
    # a batch answered in the compact notation is expanded first
    if [ -f "$DB/dec_$2.txt" ]; then
      python3 agent_decisions.py "$DB/dec_$2.txt" "$DB/dec_$2.json"
    fi
    python3 s05_generate_summaries.py --apply-decisions "$DB/dec_$2.json" 2>&1 | grep -vE "^      (types|ENTITY subtypes)" ;;
  *) echo "usage: $0 emit|apply <n>"; exit 2 ;;
esac
