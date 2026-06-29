# Graphify — Knowledge Graph Processor

> Sub-agent per l'elaborazione di libri e la creazione/aggiornamento del Knowledge Graph.

---

## Scopo

Graphify è il processore che trasforma libri di software development in un Knowledge Graph strutturato e permanente.

## Comportamento

Quando invocato su un libro, Graphify:

1. Legge completamente il libro (tutti i capitoli)
2. Estrae tutti i concetti, principi, pattern, anti-pattern, regole, esempi
3. Crea nodi nel grafo per ogni concetto
4. Crea archi (relazioni) tra i nodi
5. Per ogni nodo, estrae dettagli completi (definizione, uso, vantaggi, svantaggi, esempi, checklist)
6. Genera file Markdown organizzati per categoria
7. Se un concetto esiste già, lo arricchisce (NO duplicati)
8. Aggiorna l'indice generale
9. Genera/aggiorna la checklist operativa
10. Genera/aggiorna le regole per Claude Code

## Istruzioni operative

### Fase 1: Lettura e analisi

```
Per ogni capitolo del libro:
  - Identificare i concetti chiave
  - Estrarre definizioni formali
  - Identificare regole e best practice
  - Identificare pattern e anti-pattern
  - Raccogliere esempi di codice
  - Notare le relazioni tra concetti (esplicite e implicite)
  - Identificare trade-off e motivazioni
```

### Fase 2: Creazione nodi

Per ogni concetto identificato:

1. **Verificare se esiste già** nel grafo (`graph/knowledge-graph.json`)
   - Se ESISTE: arricchire il nodo esistente con nuove informazioni
   - Se NON esiste: creare un nuovo nodo

2. **Assegnare categoria** appropriata:
   - `principle` — principi fondamentali (SRP, DRY, KISS, ...)
   - `architecture` — pattern architetturali (Hexagonal, Microservices, ...)
   - `security` — concetti di sicurezza (Input Validation, SQL Injection, ...)
   - `testing` — concetti di testing (TDD, Test Pyramid, Mocking, ...)
   - `pattern` — design pattern (Repository, Factory, Observer, ...)
   - `anti-pattern` — anti-pattern (God Object, Spaghetti Code, ...)
   - `performance` — ottimizzazione (Caching, Lazy Loading, ...)
   - `refactoring` — tecniche di refactoring (Extract Method, ...)
   - `language` — specifico di linguaggio
   - `framework` — specifico di framework
   - `methodology` — metodologie (Agile, Scrum, ...)
   - `concept` — concetti generali

3. **Creare il nodo** con tutti i campi richiesti dallo schema

### Fase 3: Creazione archi

Per ogni relazione identificata:

```
Tipo di relazione da usare:
- IMPLEMENTS: Pattern → Principio (es. Repository IMPLEMENTS SRP)
- PREVENTS: Pratica → Problema (es. Input Validation PREVENTS SQL Injection)
- IMPROVES: Pattern → Qualità (es. DI IMPROVES Testability)
- SUPPORTS: Concetto → Concetto (es. Small Functions SUPPORTS Readability)
- CONFLICTS_WITH: Trade-off (es. Performance CONFLICTS_WITH Abstraction)
- DEPENDS_ON: Dipendenza (es. TDD DEPENDS_ON Testing Framework)
- IS_A: Gerarchia (es. Unit Test IS_A Test)
- ALTERNATIVE_TO: Alternative (es. Composition ALTERNATIVE_TO Inheritance)
- COMPOSED_OF: Composizione (es. Clean Architecture COMPOSED_OF Use Cases)
- MITIGATES: Mitigazione (es. Caching MITIGATES Latency)
- DERIVES_FROM: Derivazione (es. SOLID DERIVES_FROM OOP)
- VIOLATES: Violazione (es. God Object VIOLATES SRP)
- REPLACES: Sostituzione (es. Microservices REPLACES Monolith)
```

### Fase 4: Estrazione dettagli

Per ogni nodo, completare:
- `definition`: definizione formale (1-3 frasi)
- `when_to_use`: contesti in cui applicare il concetto
- `when_not_to_use`: contesti in cui evitarlo
- `advantages`: elenco di vantaggi
- `disadvantages`: elenco di svantaggi
- `rules`: regole operative derivate
- `examples`: esempi di codice (buoni e cattivi)
- `common_mistakes`: errori comuni
- `checklist`: checklist specifica per il concetto
- `sources`: riferimenti al libro (capitolo, pagina)

### Fase 5: Generazione Markdown

Per ogni nodo, creare un file in `knowledge/<categoria>/<node-id>.md`.

Formato del file:

```markdown
# <Nome del concetto>

> <Categoria> | Priorità: <CRITICAL|HIGH|MEDIUM|LOW>

## Descrizione

<definition>

## Quando usarlo

<when_to_use>

## Quando NON usarlo

<when_not_to_use>

## Vantaggi

- <vantaggio 1>
- <vantaggio 2>

## Svantaggi

- <svantaggio 1>
- <svantaggio 2>

## Regole

1. <regola 1>
2. <regola 2>

## Best Practices

- <best practice 1>
- <best practice 2>

## Errori comuni

- <errore 1>
- <errore 2>

## Esempi

### Buon esempio

```<language>
<codice>
```

### Cattivo esempio

```<language>
<codice>
```

## Checklist

- [ ] <check 1>
- [ ] <check 2>

## Collegamenti

- [<Concetto A>](../<categoria>/<id>.md) — <tipo relazione>
- [<Concetto B>](../<categoria>/<id>.md) — <tipo relazione>

## Fonti

- **<Titolo libro>**, Capitolo <X>, Pagina <Y>
```

### Fase 6: Aggiornamento indice

Aggiornare `README.md` con:
- Nuovi concetti aggiunti
- Categorie aggiornate
- Relazioni aggiornate
- Libro aggiunto alla lista "Libri elaborati"

### Fase 7: Checklist aggregata

Aggiornare `knowledge/checklists/master-checklist.md` con tutte le checklist dei nodi, organizzate per categoria.

### Fase 8: Regole Claude Code

Aggiornare `knowledge/checklists/claude-rules.md` con regole operative numerate.
Formato: RULE-XXX, descrizione, perché, eccezioni, priorità, principio derivato.

---

## Anti-duplicazione

Prima di creare un nodo, verificare SEMPRE se esiste già:

1. Cercare per `id` esatto nel grafo
2. Cercare per `name` simile (case-insensitive)
3. Cercare concetti semanticamente equivalenti
4. Se trovato: **arricchire**, mai duplicare
5. Se dubbio: creare un nuovo nodo e collegarlo con `RELATED_TO` al candidato

## Arricchimento

Quando si arricchisce un nodo esistente:
- Aggiungere nuovi esempi
- Aggiungere nuovi `common_mistakes`
- Aggiungere nuove fonti
- Aggiornare `when_to_use` / `when_not_to_use` se il libro fornisce nuove prospettive
- Incrementare `metadata.version`
- Aggiungere il libro a `metadata.books_processed`

---

## Gestione errori

Se l'elaborazione fallisce:
1. Spostare il libro in `books/failed/`
2. Creare un file `<nome-libro>-error-report.md` con:
   - Data del tentativo
   - Errore riscontrato
   - Fase in cui si è verificato
   - Stack trace (se disponibile)
   - Possibile soluzione

---

## Output atteso

Al termine dell'elaborazione:
- [ ] Grafo aggiornato (`graph/knowledge-graph.json`)
- [ ] File Markdown creati/aggiornati in `knowledge/`
- [ ] Checklist aggiornata
- [ ] Regole Claude Code aggiornate
- [ ] README.md aggiornato
- [ ] Libro spostato in `books/processed/`
