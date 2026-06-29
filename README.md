# Knowledge Base — Software Development

> Knowledge Graph permanente per lo sviluppo software.
> Fonte di verità per Claude Code nei progetti personali.
> Ogni libro elaborato estende il grafo senza creare duplicati.

---

## Struttura

```
knowledge-base/
│
├── books/                          # Libri sorgente
│   ├── inbox/                      # Nuovi libri da elaborare
│   ├── processing/                 # In elaborazione
│   ├── processed/                  # Elaborati con successo
│   └── failed/                     # Elaborazione fallita + report
│
├── knowledge/                      # Knowledge Base in Markdown
│   ├── principles/                 # Principi fondamentali
│   ├── architecture/               # Pattern architetturali
│   ├── security/                   # Sicurezza
│   ├── testing/                    # Testing
│   ├── patterns/                   # Design Pattern
│   ├── anti-patterns/              # Anti-Pattern
│   ├── performance/                # Performance
│   ├── refactoring/                # Refactoring
│   ├── language/                   # Linguaggi di programmazione
│   ├── frameworks/                 # Framework
│   ├── checklists/                 # Checklist operative
│   └── examples/                   # Esempi di codice
│
├── graph/                          # Knowledge Graph
│   ├── knowledge-graph.json        # Grafo completo (JSON)
│   └── schema.json                 # Schema del grafo
│
├── agents/                         # Definizioni sub-agent
│   └── graphify.md                 # Graphify — processore di libri
│
├── .claude/                        # Configurazione Claude Code
│   └── settings.json               # Impostazioni locali
│
├── CLAUDE.md                       # Istruzioni per Claude Code
└── README.md                       # Questo file
```

---

## Pipeline di elaborazione libri

### STEP 1 — Lettura completa

Leggere interamente il libro. Analizzare:
- Principi, regole, best practice
- Pattern e anti-pattern
- Esempi, motivazioni, trade-off
- Relazioni tra i concetti

### STEP 2 — Creazione grafo (Graphify)

Ogni concetto diventa un nodo con:
- `id` — identificatore univoco (kebab-case)
- `name` — nome del concetto
- `description` — descrizione completa
- `category` — categoria (principle, pattern, anti-pattern, security, testing, ...)
- `rules` — regole associate
- `examples` — esempi di codice
- `common_mistakes` — errori comuni
- `links` — collegamenti ad altri nodi

### STEP 3 — Archi del grafo

Relazioni esplicite tra nodi:
- `IMPLEMENTS` — un pattern implementa un principio
- `PREVENTS` — una pratica previene un problema
- `IMPROVES` — un pattern migliora una qualità
- `SUPPORTS` — un concetto supporta un altro
- `CONFLICTS_WITH` — trade-off / conflitto
- `RELATED_TO` — relazione generica
- `DEPENDS_ON` — dipendenza
- `IS_A` — relazione gerarchica
- `ALTERNATIVE_TO` — alternativa
- `COMPOSED_OF` — composizione

### STEP 4 — Estrazione dettagliata

Per ogni nodo estrarre:
- Definizione
- Quando usarlo / NON usarlo
- Vantaggi / Svantaggi
- Esempi / Contro-esempi
- Checklist specifica

### STEP 5 — File Markdown

Ogni nodo → un file nella categoria appropriata.
Formato standard con: Nome, Descrizione, Regole, Best Practices, Errori comuni, Esempi, Contro-esempi, Collegamenti, Fonti.

### STEP 6 — Aggiornamento grafo

Se un concetto esiste già → arricchirlo, NON duplicarlo.
Mantenere un unico nodo coerente.

### STEP 7 — Checklist

Generare checklist operativa aggregata.

### STEP 8 — Regole Claude Code

Generare regole numerate (RULE-001, RULE-002, ...) con:
- Descrizione, Perché, Eccezioni, Priorità

### STEP 9 — Aggiornamento indice

Aggiornare questo README con tutti i concetti, categorie, relazioni, libri elaborati.

---

## Regole fondamentali

1. **Massimo dettaglio** — non sintetizzare troppo, mantenere tutte le informazioni
2. **Collegamenti** — ogni concetto deve essere collegato ad altri concetti
3. **Niente duplicati** — preferire collegare a concetti esistenti
4. **Incrementale** — ogni libro estende, non sostituisce
5. **Motivato** — ogni decisione deve avere una motivazione
6. **Tracciabile** — ogni regola → principio → pattern → anti-pattern → soluzione → esempio

---

## Libri elaborati

| # | Libro | Autore | Data | Nodi | Archi | Stato |
|---|-------|--------|------|------|-------|-------|
| 1 | **Clean Code** | Robert C. Martin | 2026-06-29 | 49 | 74 | ✅ Completato |
| 2 | **Clean Architecture** | Robert C. Martin | 2026-06-29 | 23 | 38 | ✅ Completato |
| 3 | **Refactoring** | Martin Fowler | 2026-06-29 | 23 | 26 | ✅ Completato |

---

## Indice dei concetti

### Principles (19)
| ID | Concetto | File |
|----|----------|------|
| `clean-code` | Clean Code | [naming.md](knowledge/principles/naming.md) |
| `bad-code` | Bad Code | (nel grafo) |
| `boy-scout-rule` | Boy Scout Rule | [boy-scout-rule.md](knowledge/principles/boy-scout-rule.md) |
| `broken-windows-theory` | Broken Windows Theory | (nel grafo) |
| `professionalism` | Professionalism | [professionalism.md](knowledge/principles/professionalism.md) |
| `readability` | Readability | [readability.md](knowledge/principles/readability.md) |
| `code-sense` | Code Sense | (nel grafo) |
| `naming` | Meaningful Names | [naming.md](knowledge/principles/naming.md) |
| `small-functions` | Small Functions | [small-functions.md](knowledge/principles/small-functions.md) |
| `do-one-thing` | Do One Thing | [do-one-thing.md](knowledge/principles/do-one-thing.md) |
| `one-level-of-abstraction` | One Level of Abstraction | [one-level-of-abstraction.md](knowledge/principles/one-level-of-abstraction.md) |
| `command-query-separation` | Command Query Separation | [command-query-separation.md](knowledge/principles/command-query-separation.md) |
| `no-side-effects` | No Side Effects | [no-side-effects.md](knowledge/principles/no-side-effects.md) |
| `dry` | Don't Repeat Yourself | [dry.md](knowledge/principles/dry.md) |
| `single-responsibility-principle` | SRP | [single-responsibility-principle.md](knowledge/principles/single-responsibility-principle.md) |
| `open-closed-principle` | OCP | [open-closed-principle.md](knowledge/principles/open-closed-principle.md) |
| `dependency-inversion-principle` | DIP | [dependency-inversion-principle.md](knowledge/principles/dependency-inversion-principle.md) |
| `kiss` | KISS | [kiss.md](knowledge/principles/kiss.md) |
| `emergent-design` | Emergent Design | [emergent-design.md](knowledge/principles/emergent-design.md) |

### Architecture (8)
| ID | Concetto | File |
|----|----------|------|
| `data-abstraction` | Data Abstraction | [data-abstraction.md](knowledge/architecture/data-abstraction.md) |
| `data-object-anti-symmetry` | Data/Object Anti-Symmetry | [data-object-anti-symmetry.md](knowledge/architecture/data-object-anti-symmetry.md) |
| `law-of-demeter` | Law of Demeter | [law-of-demeter.md](knowledge/architecture/law-of-demeter.md) |
| `boundaries` | Boundaries | [boundaries.md](knowledge/architecture/boundaries.md) |
| `classes` | Classes | [classes.md](knowledge/architecture/classes.md) |
| `systems` | Systems | [systems.md](knowledge/architecture/systems.md) |
| `cross-cutting-concerns` | Cross-Cutting Concerns | [cross-cutting-concerns.md](knowledge/architecture/cross-cutting-concerns.md) |
| `cohesion` | Cohesion | [cohesion.md](knowledge/principles/cohesion.md) |

### Security (3)
| ID | Concetto | File |
|----|----------|------|
| `error-handling` | Error Handling | [error-handling.md](knowledge/security/error-handling.md) |
| `exceptions-over-error-codes` | Exceptions Over Error Codes | [exceptions-over-error-codes.md](knowledge/principles/exceptions-over-error-codes.md) |
| `special-case-pattern` | Special Case Pattern | [special-case-pattern.md](knowledge/patterns/special-case-pattern.md) |

### Testing (6)
| ID | Concetto | File |
|----|----------|------|
| `unit-tests` | Unit Tests | [unit-tests.md](knowledge/testing/unit-tests.md) |
| `clean-tests` | Clean Tests | [clean-tests.md](knowledge/testing/clean-tests.md) |
| `first-principles` | F.I.R.S.T. Principles | [first-principles.md](knowledge/testing/first-principles.md) |
| `tdd` | Test-Driven Development | [tdd.md](knowledge/testing/tdd.md) |
| `test-structure` | Test Structure | [test-structure.md](knowledge/testing/test-structure.md) |

### Patterns (4)
| ID | Concetto | File |
|----|----------|------|
| `dependency-injection` | Dependency Injection | [dependency-injection.md](knowledge/patterns/dependency-injection.md) |
| `factory-pattern` | Factory Pattern | [factory-pattern.md](knowledge/patterns/factory-pattern.md) |
| `adapter-pattern` | Adapter Pattern | [adapter-pattern.md](knowledge/patterns/adapter-pattern.md) |
| `special-case-pattern` | Special Case Pattern | [special-case-pattern.md](knowledge/patterns/special-case-pattern.md) |

### Anti-Patterns (4)
| ID | Concetto | File |
|----|----------|------|
| `bad-code` | Bad Code | (nel grafo) |
| `duplication` | Duplication | (nel grafo) |
| `god-object` | God Object | [god-object.md](knowledge/anti-patterns/god-object.md) |
| `spaghetti-code` | Spaghetti Code | [spaghetti-code.md](knowledge/anti-patterns/spaghetti-code.md) |
| `code-smells` | Code Smells | [code-smells.md](knowledge/anti-patterns/code-smells.md) |

### Performance (1)
| ID | Concetto | File |
|----|----------|------|
| `concurrency` | Concurrency | [concurrency.md](knowledge/performance/concurrency.md) |

### Refactoring (3)
| ID | Concetto | File |
|----|----------|------|
| `extract-method` | Extract Method | [extract-method.md](knowledge/refactoring/extract-method.md) |
| `extract-class` | Extract Class | [extract-class.md](knowledge/refactoring/extract-class.md) |
| `rename-variable` | Rename Variable | [rename-variable.md](knowledge/refactoring/rename-variable.md) |

### Architecture — Clean Architecture additions (23 nuovi concetti)
| ID | Concetto | File |
|----|----------|------|
| `clean-architecture` | Clean Architecture (4 cerchi) | [clean-architecture.md](knowledge/architecture/clean-architecture.md) |
| `dependency-rule` | Dependency Rule | [clean-architecture.md](knowledge/architecture/clean-architecture.md) |
| `entities` | Entities (Core Business) | [entities.md](knowledge/architecture/entities.md) |
| `use-cases` | Use Cases (Application) | [use-cases.md](knowledge/architecture/use-cases.md) |
| `screaming-architecture` | Screaming Architecture | [screaming-architecture.md](knowledge/architecture/screaming-architecture.md) |
| `plugin-architecture` | Plugin Architecture | [plugin-architecture.md](knowledge/architecture/plugin-architecture.md) |
| `policy-level` | Policy and Level | [policy-level.md](knowledge/architecture/policy-level.md) |
| `framework-details` | Frameworks Are Details | [frameworks-are-details.md](knowledge/architecture/frameworks-are-details.md) |
| `database-details` | Database Is a Detail | [database-web-details.md](knowledge/architecture/database-web-details.md) |
| `web-details` | Web Is a Detail | [database-web-details.md](knowledge/architecture/database-web-details.md) |
| `partial-boundaries` | Partial Boundaries | [partial-boundaries.md](knowledge/architecture/partial-boundaries.md) |
| `boundary-anatomy` | Boundary Anatomy | [boundary-anatomy.md](knowledge/architecture/boundary-anatomy.md) |
| `event-sourcing` | Event Sourcing | [event-sourcing.md](knowledge/architecture/event-sourcing.md) |
| `component-principles` | Component Principles (REP, CCP, CRP, ADP, SDP, SAP) | [component-principles.md](knowledge/architecture/component-principles.md) |
| `packaging-principles` | Packaging and Code Organization | [packaging-principles.md](knowledge/architecture/packaging-principles.md) |
| `humble-object-pattern` | Humble Object Pattern | [humble-object-pattern.md](knowledge/patterns/humble-object-pattern.md) |
| `presenter-view` | Presenter and View | [presenter-view.md](knowledge/patterns/presenter-view.md) |
| `database-gateway` | Database Gateway | [database-gateway.md](knowledge/patterns/database-gateway.md) |
| `test-boundary` | Test Boundary | [test-boundary.md](knowledge/testing/test-boundary.md) |
| `liskov-substitution-principle` | Liskov Substitution Principle | [liskov-substitution-principle.md](knowledge/principles/liskov-substitution-principle.md) |
| `interface-segregation-principle` | Interface Segregation Principle | [interface-segregation-principle.md](knowledge/principles/interface-segregation-principle.md) |
| `immutability-architecture` | Immutability and Architecture | [immutability-architecture.md](knowledge/principles/immutability-architecture.md) |
| `architecture-goal` | Goal of Architecture | [architecture-goal.md](knowledge/principles/architecture-goal.md) |
| `polymorphism-power` | Polymorphism as Dep. Inversion | [polymorphism-dependency-inversion.md](knowledge/principles/polymorphism-dependency-inversion.md) |
| `srp-actors` | SRP (Actor-based) | [srp-actors.md](knowledge/principles/srp-actors.md) |
| `paradigms-architecture` | Paradigms and Architecture | [paradigms-architecture.md](knowledge/principles/paradigms-architecture.md) |

### Altre categorie (da Clean Code)
| ID | Concetto | File |
|----|----------|------|
| `comments` | Comments | [comments.md](knowledge/principles/comments.md) |
| `formatting` | Formatting | [formatting.md](knowledge/principles/formatting.md) |
| `function-arguments` | Function Arguments | [function-arguments.md](knowledge/principles/function-arguments.md) |
| `switch-polymorphism` | Switch / Polymorphism | [switch-polymorphism.md](knowledge/principles/switch-polymorphism.md) |

---

## Indice delle relazioni

Il grafo contiene **74 relazioni** tra i 49 concetti. Ecco le relazioni principali per tipo:

### IMPLEMENTS (pattern → principio)
- `small-functions` → `do-one-thing`
- `small-functions` → `single-responsibility-principle`
- `naming` → `clean-code`
- `dependency-injection` → `dependency-inversion-principle`
- `factory-pattern` → `switch-polymorphism`
- `adapter-pattern` → `boundaries`
- `extract-method` → `small-functions`
- `extract-class` → `single-responsibility-principle`
- `switch-polymorphism` → `open-closed-principle`
- `error-handling` → `exceptions-over-error-codes`

### PREVENTS (pratica → problema)
- `dry` → `duplication`
- `professionalism` → `bad-code`

### IMPROVES (pattern → qualità)
- `naming` → `readability`
- `naming` → `maintainability`
- `small-functions` → `readability`
- `small-functions` → `testability`
- `formatting` → `readability`

### VIOLATES (anti-pattern → principio)
- `bad-code` → `clean-code`
- `duplication` → `dry`
- `god-object` → `single-responsibility-principle`
- `spaghetti-code` → `small-functions`

---

## Manutenzione

- **Aggiungere un libro**: posizionare il PDF in `books/inbox/`
- **Forzare rielaborazione**: spostare da `processed/` a `inbox/`
- **Libro fallito**: controllare `books/failed/` per il report dell'errore
- **Verificare il grafo**: `graph/knowledge-graph.json`
- **Istruzioni per Claude**: `CLAUDE.md` e `.claude/settings.json`

---

*Knowledge Base iniziata il 2026-06-29*
