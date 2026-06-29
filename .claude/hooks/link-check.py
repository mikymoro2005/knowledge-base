#!/usr/bin/env python3
"""
Link Checker — trova link rotti e ambigui nei file .md della knowledge base.
"""
import os, re, sys
from collections import defaultdict
from pathlib import Path

KNOWLEDGE_DIR = Path("knowledge")
REPORT_PATH = Path(".claude/inbox/link-check-report.md")
DONE_PATH = Path(".claude/inbox/link-check-done.md")

EXCLUDE = {'.gitkeep', '.node-template.md', 'README.md'}

def find_md_files():
    """Trova tutti i file .md in knowledge/ escludendo i file speciali."""
    files = []
    for f in KNOWLEDGE_DIR.rglob("*.md"):
        if f.name not in EXCLUDE:
            files.append(f)
    return sorted(files)

def build_file_index(md_files):
    """Costruisce indice: nome_base → [path_relativi] e path_assoluto → esiste."""
    by_name = defaultdict(list)
    all_paths = set()
    for f in md_files:
        stem = f.stem  # nome senza .md
        by_name[stem].append(str(f))
        all_paths.add(str(f))
        # Anche con path completo relativo a knowledge/
        all_paths.add(str(f))
    return by_name, all_paths

def extract_links(filepath):
    """Estrae wiki-link [[...]] e markdown link [...](...) da un file."""
    links = []
    with open(filepath, 'r', encoding='utf-8', errors='replace') as fh:
        for lineno, line in enumerate(fh, 1):
            # Wiki-link: [[target]] o [[target|alias]]
            for m in re.finditer(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]', line):
                target = m.group(1).strip()
                if target and not target.startswith(('http://', 'https://')):
                    links.append(('wiki', target, lineno, line.strip()[:120]))

            # Markdown link: [text](target)
            for m in re.finditer(r'\[[^\]]*\]\(([^)]+)\)', line):
                target = m.group(1).strip()
                # Salta link esterni, ancore, mailto
                if not target:
                    continue
                if target.startswith(('http://', 'https://', 'mailto:', '#')):
                    continue
                if target.startswith('/'):
                    continue
                # Rimuovi anchor (#section)
                target = target.split('#')[0]
                links.append(('mdlink', target, lineno, line.strip()[:120]))
    return links

def resolve_wiki_link(target, source_file, by_name):
    """Risolve [[target]] cercando knowledge/**/target.md"""
    matches = by_name.get(target, [])
    # Case-insensitive fallback
    if not matches:
        target_lower = target.lower()
        for name, paths in by_name.items():
            if name.lower() == target_lower:
                matches = paths
                break
    return matches

def resolve_mdlink(target, source_file, by_name, all_paths):
    """Risolve [text](target) relativo al file sorgente."""
    source_dir = source_file.parent
    resolved = str((source_dir / target).resolve().relative_to(Path.cwd()))

    if resolved in all_paths or os.path.isfile(resolved):
        return [resolved]

    # Fallback: cerca per nome file in tutto knowledge/
    basename = Path(target).name
    if basename.endswith('.md'):
        stem = basename[:-3]
        matches = by_name.get(stem, [])
        if matches:
            return matches

    return []

def main():
    md_files = find_md_files()
    by_name, all_paths = build_file_index(md_files)

    print(f"📁 File .md trovati: {len(md_files)}")

    valid, broken, ambiguous = [], [], []
    total_links = 0

    for source_file in md_files:
        links = extract_links(source_file)
        total_links += len(links)

        for link_type, target, lineno, context in links:
            if link_type == 'wiki':
                matches = resolve_wiki_link(target, source_file, by_name)
            else:  # mdlink
                matches = resolve_mdlink(target, source_file, by_name, all_paths)

            entry = (str(source_file), link_type, target, lineno, context)

            if len(matches) == 0:
                broken.append((*entry, None))
            elif len(matches) == 1:
                valid.append((*entry, matches[0]))
            else:
                ambiguous.append((*entry, matches))

    print(f"🔍 Totale link trovati: {total_links}")
    print(f"✅ Valid:        {len(valid)}")
    print(f"❌ Broken:       {len(broken)}")
    print(f"⚠️  Ambigui:     {len(ambiguous)}")

    # === Genera report ===
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(REPORT_PATH, 'w', encoding='utf-8') as r:
        r.write(f"""# Link Check Report — Knowledge Base

> Generato: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M')}
> File analizzati: {len(md_files)} .md in `knowledge/`

---

## Riepilogo

| Categoria | Count |
|-----------|-------|
| 🔍 Link totali | {total_links} |
| ✅ Valid | {len(valid)} |
| ❌ Broken | {len(broken)} |
| ⚠️  Ambigui | {len(ambiguous)} |

---

## ❌ Link Rotti

""")
        if broken:
            r.write("| # | File Origine | Linea | Tipo | Target Mancante |\n")
            r.write("|---|-------------|-------|------|----------------|\n")
            for i, (src, ltype, target, lineno, ctx, _) in enumerate(broken[:200], 1):
                r.write(f"| {i} | `{src}` | {lineno} | {ltype} | `{target}` |\n")
            if len(broken) > 200:
                r.write(f"\n*...e altri {len(broken)-200} link rotti*\n")
        else:
            r.write("🎉 Nessun link rotto trovato!\n")

        r.write("""

---

## ⚠️ Link Ambigui

Link che matchano più file. Da disambiguare con path esplicito.

""")
        if ambiguous:
            r.write("| # | File Origine | Linea | Tipo | Target | Possibili Match |\n")
            r.write("|---|-------------|-------|------|--------|----------------|\n")
            for i, (src, ltype, target, lineno, ctx, matches) in enumerate(ambiguous[:100], 1):
                match_str = ", ".join(f"`{m}`" for m in matches[:5])
                if len(matches) > 5:
                    match_str += f" +{len(matches)-5} altri"
                r.write(f"| {i} | `{src}` | {lineno} | {ltype} | `{target}` | {match_str} |\n")
            if len(ambiguous) > 100:
                r.write(f"\n*...e altri {len(ambiguous)-100} link ambigui*\n")
        else:
            r.write("🎉 Nessun link ambiguo trovato!\n")

        r.write("""

---

## 🔧 Top 20 da Fixare

""")
        if broken:
            r.write("| # | File Origine | Linea | Target Mancante | Suggerimento |\n")
            r.write("|---|-------------|-------|-----------------|-------------|\n")
            for i, (src, ltype, target, lineno, ctx, _) in enumerate(broken[:20], 1):
                # Suggerisci ricerca file simile
                suggest = f"`find knowledge -iname \"*{target}*\"`"
                r.write(f"| {i} | `{src}` | {lineno} | `{target}` | {suggest} |\n")
        else:
            r.write("Nessun link da fixare.\n")

        # Ricalcolo conteggi per tipo (ogni entry ha 6 valori)
        wiki_broken = sum(1 for _, lt, *_ in broken if lt == 'wiki')
        md_broken = sum(1 for _, lt, *_ in broken if lt == 'mdlink')
        wiki_ambiguous = sum(1 for _, lt, *_ in ambiguous if lt == 'wiki')
        md_ambiguous = sum(1 for _, lt, *_ in ambiguous if lt == 'mdlink')
        wiki_valid = sum(1 for _, lt, *_ in valid if lt == 'wiki')
        md_valid = sum(1 for _, lt, *_ in valid if lt == 'mdlink')

        r.write(f"""

---

## 📊 Breakdown

| | Wiki-link `[[...]]` | Markdown link `[...](...)` |
|---|---|---|
| Totali | {wiki_broken + wiki_ambiguous + wiki_valid} | {md_broken + md_ambiguous + md_valid} |
| Rotti | {wiki_broken} | {md_broken} |
| Ambigui | {wiki_ambiguous} | {md_ambiguous} |
""")

        # File con più link rotti
        broken_by_file = defaultdict(int)
        for src, *_ in broken:
            broken_by_file[src] += 1

        if broken_by_file:
            r.write("""
## 📁 File con più Link Rotti

| File | Link Rotti |
|------|-----------|
""")
            for fname, count in sorted(broken_by_file.items(), key=lambda x: -x[1])[:15]:
                r.write(f"| `{fname}` | {count} |\n")

        r.write("\n---\n*Report generato da link-check.py*\n")

    print(f"📄 Report salvato in: {REPORT_PATH}")

    # Segnale di completamento
    DONE_PATH.write_text("DONE\n")
    print("✅ Fatto.")

if __name__ == '__main__':
    main()
