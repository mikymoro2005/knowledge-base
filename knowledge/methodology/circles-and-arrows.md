---
dg-publish: true
graph-id: "circles-and-arrows"
category: "methodology"
tags: [methodology]
created: 2026-06-29
---

# Circles and Arrows

> **Categoria**: methodology
> **Priorità**: HIGH
> **ID Grafo**: `circles-and-arrows`

---

## Descrizione

Design tools (UML, diagrams) are aids to communication, not the design itself. "Dont be a slave to formal methods." Diagrams should clarify, not replace, thinking. Whiteboard over CASE tool.

## Quando usarlo

See .md

## Quando NON usarlo

See .md

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```text
# Circles and Arrows: diagramma pre-architettura per ragionare sul design
# Non e codice: e la pratica di disegnare per chiarire la struttura.

# Esempio di ragionamento visuale:
#   [Web UI] ---> [API Gateway] ---> [Order Service] ---> [Database]
#                       |                  |
#                       v                  v
#                  [Auth Service]    [Payment Provider]
#
# Domande da porsi prima di scrivere codice:
# 1. Chi chiama chi? (frecce)
# 2. Dove sono i confini? (cerchi)
# 3. Cosa succede se un nodo va giu? (resilienza)
# 4. Ci sono dipendenze circolari? (anti-pattern)

# PlantUML equivalente (generabile automaticamente da CI):
# @startuml
# [Web UI] --> [API Gateway]
# [API Gateway] --> [Order Service]
# [API Gateway] --> [Auth Service]
# [Order Service] --> [Database]
# [Order Service] --> [Payment Provider]
# @enduml
```

### ❌ Cattivo esempio

```text
# CATTIVO: iniziare a scrivere codice senza diagramma
# "Non serve il diagramma, so gia come fare" -> 2 settimane dopo:
# "Perche Payment Provider chiama direttamente Web UI?!"
# "Chi ha aggiunto questa dipendenza circolare Order<->Auth?!"
#
# Regola: 10 minuti di cerchi-e-frecce risparmiano 10 ore di debugging
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| The Pragmatic Programmer |  | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
