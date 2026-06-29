#!/bin/bash
# ============================================================
# Pre-commit check — verifica regole CRITICAL prima di commit
# Invocato da: PreToolUse hook (matcher: Bash, if: git commit*)
# Input:      JSON su stdin con tool_input.command
# Output:     JSON con systemMessage e additionalContext
# ============================================================
set -euo pipefail

INPUT=$(cat 2>/dev/null || echo '{}')
CMD=$(echo "$INPUT" | jq -r '.tool_input.command // ""')

# Solo per git commit / git push
if ! echo "$CMD" | grep -qE 'git commit|git push'; then
  exit 0
fi

# Verifica che siamo in un repo git
if ! git rev-parse --git-dir >/dev/null 2>&1; then
  exit 0
fi

# Diff: prima staged, poi working tree
DIFF=$(git diff --cached --stat 2>/dev/null)
if [ -z "$DIFF" ]; then
  DIFF=$(git diff --stat 2>/dev/null)
fi
if [ -z "$DIFF" ]; then
  DIFF="(nessuna modifica rilevata)"
fi

# Controlli euristici veloci (robusti su macOS/GNU)
WARNINGS=""

# RULE-004: cerca duplicazione banale (linee identiche consecutive nel diff)
DUPS=$(git diff --cached 2>/dev/null | grep '^+' | grep -v '^+++' | sort | uniq -d | head -5 || true)
if [ -n "$DUPS" ]; then
  WARNINGS="${WARNINGS}\n- **RULE-004 (DRY)**: Possibile duplicazione rilevata"
fi

# RULE-005: cerca pattern di input non validati
UNSAFE=$(git diff --cached 2>/dev/null | grep -E '^\+.*(request\.body|request\.params|request\.query|process\.argv|os\.environ|System\.getenv|readLine|scanf|cin\s*>>)' | head -3 || true)
if [ -n "$UNSAFE" ]; then
  WARNINGS="${WARNINGS}\n- **RULE-005 (Input Validation)**: Input esterno senza validazione visibile"
fi

# Costruisci additionalContext
if [ -n "$WARNINGS" ]; then
  CONTEXT="**⚠️ PRE-COMMIT: Possibili violazioni rilevate**\n\nFile modificati:\n\`\`\`\n${DIFF}\n\`\`\`${WARNINGS}\n\n**Verifica le 6 regole CRITICAL prima di committare:**\n- **RULE-001**: Nomi auto-esplicativi\n- **RULE-002**: Funzioni <20 righe, fanno una cosa\n- **RULE-003**: Ogni classe/modulo ha singola responsabilità\n- **RULE-004**: Nessuna duplicazione di logica (DRY)\n- **RULE-005**: Input esterni validati\n- **RULE-006**: Errori gestiti esplicitamente\n\nRegole complete: \`knowledge/checklists/claude-rules.md\`\nChecklist: \`knowledge/checklists/master-checklist.md\`"
else
  CONTEXT="**✅ PRE-COMMIT: Verifica regole CRITICAL**\n\nFile modificati:\n\`\`\`\n${DIFF}\n\`\`\`\n\n**Verifica le 6 regole CRITICAL prima di committare:**\n- **RULE-001**: Nomi auto-esplicativi\n- **RULE-002**: Funzioni <20 righe, fanno una cosa\n- **RULE-003**: Ogni classe/modulo ha singola responsabilità\n- **RULE-004**: Nessuna duplicazione di logica (DRY)\n- **RULE-005**: Input esterni validati\n- **RULE-006**: Errori gestiti esplicitamente\n\nRegole complete: \`knowledge/checklists/claude-rules.md\`\nChecklist: \`knowledge/checklists/master-checklist.md\`"
fi

# Output JSON per Claude Code
jq -n \
  --arg sysmsg "🔴 Pre-commit: verifica RULE-001..006 sul diff (${CMD})" \
  --arg ctx "$CONTEXT" \
  '{
    systemMessage: $sysmsg,
    hookSpecificOutput: {
      hookEventName: "PreToolUse",
      additionalContext: $ctx
    }
  }'
