#!/bin/bash
# ============================================================
# Stop check — verifica finale alla chiusura della sessione
# Invocato da: Stop hook
# Output:     JSON con systemMessage (opzionale)
# ============================================================
set -euo pipefail

# Verifica se ci sono modifiche non committate
if ! git rev-parse --git-dir >/dev/null 2>&1; then
  exit 0
fi

STAGED=$(git diff --cached --name-only 2>/dev/null | wc -l | tr -d ' ')
UNSTAGED=$(git diff --name-only 2>/dev/null | wc -l | tr -d ' ')
UNTRACKED=$(git ls-files --others --exclude-standard 2>/dev/null | wc -l | tr -d ' ')

TOTAL=$((STAGED + UNSTAGED + UNTRACKED))

if [ "$TOTAL" -gt 0 ]; then
  jq -n \
    --arg msg "⚠️  Sessione terminata con modifiche non committate: ${STAGED} staged, ${UNSTAGED} unstaged, ${UNTRACKED} untracked" \
    '{
      systemMessage: $msg
    }'
else
  jq -n \
    --arg msg "✅ Working tree pulito" \
    '{
      systemMessage: $msg
    }'
fi
