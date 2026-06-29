#!/bin/bash
# ============================================================
# Post-edit check — verifica regole dopo modifica file codice
# Invocato da: PostToolUse hook (matcher: Write|Edit)
# Input:      JSON su stdin con tool_input.file_path
# Output:     JSON con systemMessage e additionalContext
# ============================================================
set -euo pipefail

INPUT=$(cat 2>/dev/null || echo '{}')
FILE=$(echo "$INPUT" | jq -r '.tool_input.file_path // ""')

# Filtra solo file di codice
case "$FILE" in
  *.ts|*.js|*.py|*.java|*.go|*.rs|*.rb|*.php|*.cs|*.swift|*.kt|*.scala|*.c|*.cpp|*.h|*.hpp)
    ;;
  *)
    exit 0
    ;;
esac

BASENAME=$(basename "$FILE")

# Controlli euristici veloci sul file modificato
WARNINGS=""

if [ -f "$FILE" ]; then
  # RULE-002: Conta funzioni lunghe (>30 righe come warning, target <20)
  LONG_FUNCS=$(grep -n '^\s*\(def\|function\|fn\|func\|class\)' "$FILE" 2>/dev/null | head -10 || true)

  # RULE-005: Cerca input non validati (pattern comuni)
  UNSAFE_INPUT=$(grep -n 'request\.\(body\|params\|query\|form\|args\)\|process\.argv\|os\.environ\|System\.getenv\|readLine\|scanf\|cin\s*>>' "$FILE" 2>/dev/null | head -5 || true)
  if [ -n "$UNSAFE_INPUT" ]; then
    WARNINGS="${WARNINGS}\n- ⚠️  Input esterno rilevato senza validazione visibile (RULE-005): \`${FILE}\`"
  fi
fi

# Costruisci additionalContext
CONTEXT="**[POST-EDIT] Hai modificato \`${BASENAME}\`**\n\nVerifica rapida:\n- **RULE-001**: I nomi sono auto-esplicativi?\n- **RULE-002**: La funzione è <20 righe e fa una cosa?\n- **RULE-003**: La classe ha una singola responsabilità?\n\n${WARNINGS}\nRegole complete: \`knowledge/checklists/claude-rules.md\`"

jq -n \
  --arg sysmsg "📋 Post-edit: verifica naming, size, SRP su ${BASENAME}" \
  --arg ctx "$CONTEXT" \
  '{
    systemMessage: $sysmsg,
    hookSpecificOutput: {
      hookEventName: "PostToolUse",
      additionalContext: $ctx
    }
  }'
