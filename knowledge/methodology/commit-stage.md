---
dg-publish: true
graph-id: "commit-stage"
category: "methodology"
tags: [methodology]
created: 2026-06-29
---

# Commit Stage

> **Categoria**: methodology
> **Priorità**: HIGH
> **ID Grafo**: `commit-stage`

---

## Descrizione

First pipeline stage. Compile, run unit tests, run code analysis, build binaries. Should complete in <10 minutes. "Stop the line" if fails — fix immediately. Produces deployable artifact. Covers 60-70% of bugs.

## Quando usarlo

See .md

## Quando NON usarlo

See .md

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```yaml
# Commit Stage: pipeline CI che gira a ogni push. Deve finire in <10 minuti.
name: Commit Stage
on: [push]
jobs:
  commit-stage:
    runs-on: ubuntu-latest
    timeout-minutes: 10  # Hard limit
    steps:
      - uses: actions/checkout@v4
      - name: Compile
        run: ./gradlew compileJava
      - name: Unit Tests
        run: ./gradlew test
      - name: Lint
        run: ./gradlew checkstyleMain
      - name: Security Scan
        run: trivy fs --severity HIGH,CRITICAL .
      - name: Build & Archive
        run: |
          ./gradlew bootJar
          # Archive artifact per gli stage successivi
```

### ❌ Cattivo esempio

```yaml
# CATTIVO: commit stage che dura 45 minuti -> non e piu una commit stage!
name: CI Pipeline
on: [push]
jobs:
  everything-in-one:
    runs-on: ubuntu-latest
    steps:
      - run: ./gradlew compileJava
      - run: ./gradlew test
      - run: ./gradlew integrationTest     # 15 minuti!
      - run: ./gradlew e2eTest             # 20 minuti!
      - run: ./gradlew performanceTest     # 10 minuti!
      # Totale >45 minuti. Non e commit stage, e un monolite CI
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Continuous Delivery (Humble & Farley) |  | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
