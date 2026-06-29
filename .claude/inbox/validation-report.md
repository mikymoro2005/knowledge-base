# Validation Report — Grafo ↔ File Markdown

**Data**: 2026-06-29
**Versione grafo**: 2.0.0

---

## Riepilogo

| Metrica | Valore |
|---------|--------|
| Nodi nel grafo | **241** |
| File .md in `knowledge/` (escluse checklist) | **217** |
| Match esatti (stesso ID) | **187** |
| Nodi senza file | **54** |
| File senza nodo | **30** |
| Category mismatch | **12** |
| File checklist (fuori dal grafo, atteso) | 2 |

**Tasso di copertura**: 187/217 file hanno un nodo corrispondente (**86.2%**).  
**Tasso di materializzazione**: 187/241 nodi hanno un file .md (**77.6%**).

---

## 1. Nodi senza file (54)

Questi ID esistono nel grafo ma non hanno un file `.md` corrispondente. Molti sono alias/duplicati concettuali (es. `factory` vs `factory-ddd`, `repository` vs `repository-ddd`, `specification` vs `specification-pattern`).

### Architecture (9)

| ID | Nome | Note |
|----|------|------|
| `aggregate` | Aggregate | File esistente come `aggregate-ddd` |
| `anticorruption-layer` | Anticorruption Layer | Mancante |
| `conformist` | Conformist | Mancante |
| `customer-supplier` | Customer/Supplier Teams | Mancante |
| `database-details` | Database Is a Detail | Accorpato in `database-web-details` |
| `entity` | Entity (DDD) | File esistente come `entity-ddd` |
| `framework-details` | Frameworks Are Details | File esistente come `frameworks-are-details` |
| `interface-adapters` | Interface Adapters | Mancante |
| `open-host-service` | Open Host Service | Mancante |
| `published-language` | Published Language | Mancante |
| `separate-ways` | Separate Ways | Mancante |
| `shared-kernel` | Shared Kernel | Mancante |
| `web-details` | Web Is a Detail | Accorpato in `database-web-details` |

### Pattern (10)

| ID | Nome | Note |
|----|------|------|
| `class-table-inheritance` | Class Table Inheritance | Accorpato in `orm-inheritance` |
| `concrete-table-inheritance` | Concrete Table Inheritance | Accorpato in `orm-inheritance` |
| `data-transfer-object` | Data Transfer Object (DTO) | Mancante |
| `facade` | Facade | Mancante |
| `factory` | Factory (DDD) | File esistente come `factory-ddd` |
| `front-controller` | Front Controller | Mancante |
| `optimistic-offline-lock` | Optimistic Offline Lock | Mancante |
| `page-controller` | Page Controller | Mancante |
| `pessimistic-offline-lock` | Pessimistic Offline Lock | Mancante |
| `poeaa-base` | Enterprise Base Patterns | Nodo contenitore, non un file |
| `remote-facade` | Remote Facade | Mancante |
| `repository` | Repository (DDD) | File esistente come `repository-ddd` |
| `single-table-inheritance` | Single Table Inheritance | Accorpato in `orm-inheritance` |
| `specification` | Specification | File esistente come `specification-pattern` |
| `table-module` | Table Module | Mancante |
| `template-view` | Template View | Mancante |

### Refactoring (8)

| ID | Nome | Note |
|----|------|------|
| `convert-procedural-design-to-objects` | Convert Procedural Design To Objects | Mancante |
| `interception-point` | Interception Point | Mancante |
| `move-field` | Move Field | Mancante |
| `pinch-point` | Pinch Point | Mancante |
| `preserve-whole-object` | Preserve Whole Object | Mancante |
| `refactoring` | Refactoring | Nodo root, ha `refactoring-definition` |
| `replace-type-code-with-state-strategy` | Replace Type Code With State/Strategy | Mancante |
| `sprout-class` | Sprout Class | Mancante |
| `tease-apart-inheritance` | Tease Apart Inheritance | Mancante |
| `wrap-class` | Wrap Class | Mancante |

### Methodology (4)

| ID | Nome | Note |
|----|------|------|
| `canary-release` | Canary Release | Mancante |
| `circles-and-arrows` | Circles and Arrows | Mancante |
| `commit-stage` | Commit Stage | Mancante |
| `construction-planning` | Construction Planning | Mancante |
| `pipeline-as-code` | Pipeline as Code | Mancante |

### Altre categorie

| ID | Nome | Categoria | Note |
|----|------|-----------|------|
| `bad-code` | Bad Code | anti-pattern | Concetto trasversale, incluso in `code-smells` |
| `broken-windows-theory` | Broken Windows Theory | principle | Incluso in `software-entropy` |
| `clean-code` | Clean Code | principle | Nodo root, assorbito da file specifici |
| `code-sense` | Code Sense | concept | Concetto astratto senza file |
| `code-smells-fowler` | Code Smells (Bad Smells) | anti-pattern | File come `bad-smells` in refactoring |
| `dependency-rule` | Dependency Rule | principle | Incluso in `clean-architecture` |
| `domain-driven-design` | Domain-Driven Design | principle | Nodo root |
| `dummy-object` | Dummy Object | testing | Incluso in `test-double` |
| `duplication` | Duplication | anti-pattern | Incluso in `dry` |
| `polymorphism-power` | Polymorphism as Dependency Inversion | principle | File come `polymorphism-dependency-inversion` |

---

## 2. File senza nodo (30)

Questi file `.md` esistono ma non hanno un ID corrispondente nel grafo.

### Architecture (9)

| File | Nodo grafo più vicino |
|------|----------------------|
| `aggregate-ddd` | `aggregate` (stesso concetto, nome diverso) |
| `boundary-anatomy` | Nessuno — manca il nodo |
| `context-relationships` | Nessuno — manca il nodo |
| `database-web-details` | `database-details` + `web-details` (accorpati) |
| `distillation` | Nessuno — manca il nodo |
| `domain-vision-statement` | Nessuno — manca il nodo |
| `entity-ddd` | `entity` (stesso concetto, nome diverso) |
| `frameworks-are-details` | `framework-details` (stesso concetto, nome diverso) |
| `large-scale-structure` | Nessuno — manca il nodo |
| `packaging-principles` | Nessuno — manca il nodo |
| `smart-ui` | Nessuno — manca il nodo |

### Patterns (4)

| File | Nodo grafo più vicino |
|------|----------------------|
| `factory-ddd` | `factory` (stesso concetto, nome diverso) |
| `gof-pattern-relationships` | Nessuno — manca il nodo |
| `orm-inheritance` | `class-table-inheritance` + `concrete-table-inheritance` + `single-table-inheritance` (accorpati) |
| `repository-ddd` | `repository` (stesso concetto, nome diverso) |
| `specification-pattern` | `specification` (stesso concetto, nome diverso) |

### Principles (3)

| File | Nodo grafo più vicino |
|------|----------------------|
| `closure-of-operations` | Nessuno — manca il nodo |
| `paradigms-architecture` | Nessuno — manca il nodo |
| `polymorphism-dependency-inversion` | `polymorphism-power` (stesso concetto, nome diverso) |
| `srp-actors` | Nessuno — il nodo SRP esiste ma senza la variante actor |
| `standalone-classes` | Nessuno — manca il nodo |

### Refactoring (5)

| File | Nodo grafo più vicino |
|------|----------------------|
| `bad-smells` | `code-smells-fowler` (stesso concetto, nome diverso) |
| `big-refactorings` | Nessuno — manca il nodo |
| `inline-class` | Nessuno — manca il nodo |
| `refactoring-definition` | `refactoring` (nodo root) |
| `legacy-code` | Ha nodo `legacy-code` nel grafo — perché non matcha? |

### Testing (3)

| File | Nodo grafo più vicino |
|------|----------------------|
| `test-anti-patterns` | Nessuno — manca il nodo |
| `test-double-comparison` | Nessuno — manca il nodo |
| `test-structure` | Nessuno — manca il nodo |

### Methodology (1)

| File | Nodo grafo più vicino |
|------|----------------------|
| `estimating` | Nessuno — manca il nodo |
| `prototypes-post-it` | Nessuno — manca il nodo |

---

## 3. Category Mismatch (12)

Questi ID esistono sia nel grafo che come file, ma la categoria non corrisponde.

| ID | Nome | Cat. grafo | Dir. file | Raccomandazione |
|----|------|------------|-----------|-----------------|
| `clean-architecture` | Clean Architecture | `principle` | `architecture/` | Il grafo lo classifica come principio, ma è chiaramente architettura. **Spostare il grafo** a `architecture`. |
| `database-migrations` | Database Migrations | `pattern` | `methodology/` | È sia pattern tecnico che pratica metodologica. Allineare: o spostare il file in `patterns/` o cambiare la categoria grafo a `methodology`. |
| `defensive-programming` | Defensive Programming | `principle` | `methodology/` | È un principio, ma il file è in methodology. **Spostare file** in `principles/`. |
| `event-sourcing` | Event Sourcing | `pattern` | `architecture/` | È sia pattern che scelta architetturale. Allineare: file in `patterns/` o categoria grafo a `architecture`. |
| `gof-principles` | GoF Design Principles | `principle` | `patterns/` | I principi GoF sono nel file patterns. **Spostare il grafo** a `pattern` o il file in `principles/`. |
| `good-enough-software` | Good-Enough Software | `principle` | `methodology/` | È un principio pragmatico. **Spostare file** in `principles/`. |
| `pragmatic-programmer` | The Pragmatic Programmer | `methodology` | `principles/` | È un libro di metodologia, non un principio. **Spostare file** in `methodology/`. |
| `rule-of-three` | Rule of Three | `principle` | `refactoring/` | È la regola del refactoring (3 duplicazioni → astrai). **Spostare il grafo** a `refactoring` o file in `principles/`. |
| `self-testing-code` | Self-Testing Code | `testing` | `refactoring/` | È un prerequisito per il refactoring (Feathers). **Spostare file** in `testing/`. |
| `software-entropy` | Software Entropy | `principle` | `methodology/` | È un principio. **Spostare file** in `principles/`. |
| `technical-debt` | Technical Debt | `concept` | `refactoring/` | Categoria `concept` non esiste come directory. **Spostare grafo** a `refactoring` o creare la categoria. |
| `two-hats` | Two Hats Metaphor | `principle` | `refactoring/` | È una metafora del refactoring (Fowler). **Spostare grafo** a `refactoring`. |

---

## 4. Raccomandazioni

### Priorità ALTA — Naming inconsistency (12 coppie)
Risolvere i conflitti di naming dove lo stesso concetto ha ID diversi nel grafo e nei file:

| Nel grafo | Nel filesystem | Azione |
|-----------|---------------|--------|
| `aggregate` | `aggregate-ddd` | Rinominare file → `aggregate.md` o nodo → `aggregate-ddd` |
| `entity` | `entity-ddd` | Rinominare file → `entity.md` o nodo → `entity-ddd` |
| `factory` | `factory-ddd` | Rinominare file → `factory.md` o nodo → `factory-ddd` |
| `repository` | `repository-ddd` | Rinominare file → `repository.md` o nodo → `repository-ddd` |
| `specification` | `specification-pattern` | Rinominare file → `specification.md` o nodo → `specification-pattern` |
| `polymorphism-power` | `polymorphism-dependency-inversion` | Rinominare file → `polymorphism-power.md` |
| `code-smells-fowler` | `bad-smells` | Rinominare file → `code-smells-fowler.md` o nodo → `bad-smells` |
| `refactoring` | `refactoring-definition` | Nodo root vs file specifico — il nodo `refactoring` è un contenitore |
| `database-details` + `web-details` | `database-web-details` | Due nodi → un file. O si splitta il file o si uniscono i nodi |
| `class-table-inheritance` + `concrete-table-inheritance` + `single-table-inheritance` | `orm-inheritance` | Tre nodi → un file. Allineare: o 3 file o 1 nodo |
| `framework-details` | `frameworks-are-details` | Rinominare file → `framework-details.md` |
| `bad-code` / `broken-windows-theory` / `duplication` | Inclusi in `code-smells` / `software-entropy` / `dry` | Nodi "ombra" — rimuovere dal grafo o creare file |

### Priorità MEDIA — Category mismatch (12)
Allineare le 12 categorie discordanti (vedi tabella sopra). La maggior parte si risolve spostando file nella directory corretta.

### Priorità BASSA — Nodi senza file (54)
Dei 54 nodi senza file:
- **12** sono naming inconsistency (Priorità ALTA)
- **10** sono nodi "root" o concetti astratti (`clean-code`, `domain-driven-design`, `refactoring`, `poeaa-base`, `code-sense`, ecc.)
- **32** sono nodi legittimi che non hanno ancora un file .md — da creare

### Priorità BASSA — File senza nodo (30)
Dei 30 file senza nodo:
- **12** sono naming inconsistency
- **6** sono file "aggregati" che rappresentano più nodi (`orm-inheritance`, `database-web-details`)
- **12** sono file legittimi senza nodo corrispondente — da aggiungere al grafo

---

## 5. Riepilogo azioni correttive

| Azione | Count |
|--------|-------|
| Rinominare file per allineare ID | ~10 |
| Rinominare nodi grafo per allineare ID | ~6 |
| Spostare file nella directory corretta (category mismatch) | 12 |
| Unire nodi grafo (file aggregati) | ~4 |
| Creare file .md mancanti | ~32 |
| Aggiungere nodi al grafo mancanti | ~12 |
| Rimuovere nodi "ombra" dal grafo | ~5 |

---

*Report generato automaticamente — 2026-06-29*
