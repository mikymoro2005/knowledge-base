#!/bin/bash
# ============================================================
# Link Checker — trova link rotti e ambigui nei file .md
# ============================================================
set -euo pipefail

KNOWLEDGE_DIR="knowledge"
REPORT=".claude/inbox/link-check-report.md"
TEMP_LINKS=$(mktemp)
TEMP_FILES=$(mktemp)
TEMP_RESOLVED=$(mktemp)

cleanup() { rm -f "$TEMP_LINKS" "$TEMP_FILES" "$TEMP_RESOLVED"; }
trap cleanup EXIT

echo "🔍 Scanning markdown files..."

# === PASSO 1: Costruisci indice dei file esistenti ===
# Mappa nome-base (senza estensione) → path relativo
find "$KNOWLEDGE_DIR" -name '*.md' ! -name '.gitkeep' ! -name '.node-template.md' > "$TEMP_FILES"

# === PASSO 2: Estrai tutti i link ===
# Formato output: source_file|link_type|link_target|line_content
while IFS= read -r file; do
  lineno=0
  while IFS= read -r line; do
    lineno=$((lineno + 1))

    # Wiki-link [[target]] o [[target|alias]]
    echo "$line" | grep -oP '\[\[\K[^\]|]+(?:\|[^\]]+)?(?=\]\])' 2>/dev/null | while IFS= read -r wlink; do
      # Prendi solo il target (prima della pipe)
      target=$(echo "$wlink" | cut -d'|' -f1 | xargs)
      echo "$file|wiki|$target|$lineno"
    done || true

    # Markdown link [text](target.md) o [text](target.md#anchor)
    echo "$line" | grep -oP '\[[^\]]*\]\([^)]+\)' 2>/dev/null | while IFS= read -r mdlink; do
      target=$(echo "$mdlink" | grep -oP '\(\K[^)]+' | cut -d'#' -f1 | xargs)
      # Salta link esterni (http://, https://, mailto:)
      if echo "$target" | grep -qE '^https?://|^mailto:|^#'; then
        continue
      fi
      # Salta path assoluti
      if echo "$target" | grep -q '^/'; then
        continue
      fi
      echo "$file|mdlink|$target|$lineno"
    done || true

  done < "$file"
done < "$TEMP_FILES" > "$TEMP_LINKS"

TOTAL_LINKS=$(wc -l < "$TEMP_LINKS" | tr -d ' ')
echo "📊 Totale link trovati: $TOTAL_LINKS"

# === PASSO 3: Risolvi ogni link ===
VALID=0
BROKEN=0
AMBIGUOUS=0
BROKEN_LIST=$(mktemp)
AMBIGUOUS_LIST=$(mktemp)
VALID_LIST=$(mktemp)

while IFS='|' read -r source type target lineno; do
  target_clean=$(echo "$target" | xargs)
  [ -z "$target_clean" ] && continue

  source_dir=$(dirname "$source")

  if [ "$type" = "wiki" ]; then
    # [[nome]] → cerca knowledge/**/nome.md
    matches=$(find "$KNOWLEDGE_DIR" -name "${target_clean}.md" 2>/dev/null || true)
    match_count=$(echo "$matches" | grep -c . || echo 0)

    if [ "$match_count" -eq 0 ]; then
      # Prova match case-insensitive
      target_lower=$(echo "$target_clean" | tr '[:upper:]' '[:lower:]')
      matches=$(find "$KNOWLEDGE_DIR" -iname "${target_clean}.md" 2>/dev/null || true)
      match_count=$(echo "$matches" | grep -c . || echo 0)

      if [ "$match_count" -eq 0 ]; then
        echo "$source|$type|$target_clean|$lineno|(nessun match)" >> "$BROKEN_LIST"
        BROKEN=$((BROKEN + 1))
      elif [ "$match_count" -eq 1 ]; then
        echo "$source|$type|$target_clean|$lineno|$matches" >> "$VALID_LIST"
        VALID=$((VALID + 1))
      else
        echo "$source|$type|$target_clean|$lineno|$(echo "$matches" | tr '\n' '|')" >> "$AMBIGUOUS_LIST"
        AMBIGUOUS=$((AMBIGUOUS + 1))
      fi
    elif [ "$match_count" -eq 1 ]; then
      echo "$source|$type|$target_clean|$lineno|$matches" >> "$VALID_LIST"
      VALID=$((VALID + 1))
    else
      echo "$source|$type|$target_clean|$lineno|$(echo "$matches" | tr '\n' '|')" >> "$AMBIGUOUS_LIST"
      AMBIGUOUS=$((AMBIGUOUS + 1))
    fi

  elif [ "$type" = "mdlink" ]; then
    # [text](path.md) → risolvi relativo al file sorgente
    if echo "$target_clean" | grep -q '^\.'; then
      resolved=$(cd "$source_dir" && realpath --relative-to=. "$target_clean" 2>/dev/null || echo "$source_dir/$target_clean")
    else
      resolved="$source_dir/$target_clean"
    fi

    # Normalizza
    resolved=$(echo "$resolved" | sed 's|//|/|g')

    if [ -f "$resolved" ]; then
      echo "$source|$type|$target_clean|$lineno|$resolved" >> "$VALID_LIST"
      VALID=$((VALID + 1))
    else
      # Prova a cercare nel knowledge tree
      basename_target=$(basename "$target_clean")
      matches=$(find "$KNOWLEDGE_DIR" -name "$basename_target" 2>/dev/null || true)
      match_count=$(echo "$matches" | grep -c . || echo 0)

      if [ "$match_count" -eq 1 ]; then
        echo "$source|$type|$target_clean|$lineno|$matches [risolto via search]" >> "$VALID_LIST"
        VALID=$((VALID + 1))
      elif [ "$match_count" -gt 1 ]; then
        echo "$source|$type|$target_clean|$lineno|$(echo "$matches" | tr '\n' '|')" >> "$AMBIGUOUS_LIST"
        AMBIGUOUS=$((AMBIGUOUS + 1))
      else
        echo "$source|$type|$target_clean|$lineno|(nessun match: $resolved)" >> "$BROKEN_LIST"
        BROKEN=$((BROKEN + 1))
      fi
    fi
  fi
done < "$TEMP_LINKS"

echo "✅ Valid:  $VALID"
echo "❌ Broken: $BROKEN"
echo "⚠️  Ambigui: $AMBIGUOUS"

# === PASSO 4: Genera report ===
cat > "$REPORT" << REPORTHEADER
# Link Check Report — Knowledge Base

> Generato: $(date '+%Y-%m-%d %H:%M')
> File analizzati: $(wc -l < "$TEMP_FILES" | tr -d ' ') .md in \`knowledge/\`

---

## Riepilogo

| Categoria | Count |
|-----------|-------|
| 🔍 Link totali | $TOTAL_LINKS |
| ✅ Valid | $VALID |
| ❌ Broken | $BROKEN |
| ⚠️  Ambigui | $AMBIGUOUS |

---

## ❌ Link Rotti

REPORTHEADER

if [ "$BROKEN" -gt 0 ]; then
  echo "| # | File Origine | Linea | Tipo | Target | Note |" >> "$REPORT"
  echo "|---|-------------|-------|------|--------|------|" >> "$REPORT"
  sort "$BROKEN_LIST" | head -100 | awk -F'|' '{
    printf "| %d | `%s` | %s | %s | `%s` | %s |\n", NR, $1, $4, $2, $3, $5
  }' >> "$REPORT"

  if [ "$BROKEN" -gt 100 ]; then
    echo "" >> "$REPORT"
    echo "*...e altri $((BROKEN - 100)) link rotti (vedi lista completa nello script)*" >> "$REPORT"
  fi
else
  echo "🎉 Nessun link rotto trovato!" >> "$REPORT"
fi

cat >> "$REPORT" << AMBIGHEADER

---

## ⚠️ Link Ambigui

Link che matchano più file. Da disambiguare con path esplicito.

AMBIGHEADER

if [ "$AMBIGUOUS" -gt 0 ]; then
  echo "| # | File Origine | Linea | Tipo | Target | Possibili Match |" >> "$REPORT"
  echo "|---|-------------|-------|------|--------|-----------------|" >> "$REPORT"
  sort "$AMBIGUOUS_LIST" | head -50 | awk -F'|' '{
    printf "| %d | `%s` | %s | %s | `%s` | %s |\n", NR, $1, $4, $2, $3, $5
  }' >> "$REPORT"

  if [ "$AMBIGUOUS" -gt 50 ]; then
    echo "" >> "$REPORT"
    echo "*...e altri $((AMBIGUOUS - 50)) link ambigui*" >> "$REPORT"
  fi
else
  echo "🎉 Nessun link ambiguo trovato!" >> "$REPORT"
fi

cat >> "$REPORT" << TOPFIX

---

## 🔧 Top 20 da Fixare

I primi 20 link rotti da correggere (ordinati per file):

TOPFIX

if [ "$BROKEN" -gt 0 ]; then
  echo "| # | File Origine | Linea | Target Mancante | Suggerimento |" >> "$REPORT"
  echo "|---|-------------|-------|-----------------|--------------|" >> "$REPORT"

  sort "$BROKEN_LIST" | head -20 | awk -F'|' '{
    sug = ""
    target = $3
    # Suggerisci alternative simili
    printf "| %d | `%s` | %s | `%s` | Cerca file simile: \`find knowledge -iname \"*%s*\"\` |\n", NR, $1, $4, target, target
  }' >> "$REPORT"
fi

cat >> "$REPORT" << DETAIL

---

## 📋 Dettaglio Link per Tipo

| Tipo | Count |
|------|-------|
DETAIL

WIKI_COUNT=$(grep -c '|wiki|' "$TEMP_LINKS" || echo 0)
MDLINK_COUNT=$(grep -c '|mdlink|' "$TEMP_LINKS" || echo 0)
echo "| Wiki-link \`[[...]]\` | $WIKI_COUNT |" >> "$REPORT"
echo "| Markdown link \`[...](...)\` | $MDLINK_COUNT |" >> "$REPORT"

echo "" >> "$REPORT"
echo "---" >> "$REPORT"
echo "*Report generato da link-check.sh*" >> "$REPORT"

# Cleanup temp files
rm -f "$BROKEN_LIST" "$AMBIGUOUS_LIST" "$VALID_LIST"

echo "📄 Report salvato in: $REPORT"
echo "DONE" > .claude/inbox/link-check-done.md
