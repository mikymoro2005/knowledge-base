# Knowledge Base — Software Development

> Knowledge Graph permanente per lo sviluppo software.
> Fonte di verità per Claude Code nei progetti personali.
> Ogni libro elaborato estende il grafo senza creare duplicati.

---

## Statistiche

| Metrica | Valore |
|---------|--------|
| **Libri elaborati** | 13 |
| **Nodi nel grafo** | 241 |
| **Archi (relazioni)** | 268 |
| **File Markdown** | 217 |
| **Categorie** | 10 |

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
│   ├── methodology/                # Metodologia e processi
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

| # | Libro | Autore | Nodi | Archi |
|---|-------|--------|------|-------|
| 1 | **Clean Code** | Robert C. Martin | 49 | 74 |
| 2 | **Clean Architecture** | Robert C. Martin | 23 | 38 |
| 3 | **Refactoring** | Martin Fowler | 23 | 26 |
| 4 | **Design Patterns** | GoF (Gamma, Helm, Johnson, Vlissides) | 31 | 42 |
| 5 | **Test-Driven Development** | Kent Beck | 18 | 22 |
| 6 | **Code Complete** | Steve McConnell | 20 | 24 |
| 7 | **Domain-Driven Design** | Eric Evans | 24 | 30 |
| 8 | **The Pragmatic Programmer** | Hunt & Thomas | 17 | 20 |
| 9 | **Patterns of Enterprise Application Architecture** | Martin Fowler | 18 | 22 |
| 10 | **Continuous Delivery** | Humble & Farley | 15 | 18 |
| 11 | **Working Effectively with Legacy Code** | Michael Feathers | 14 | 16 |
| 12 | **xUnit Test Patterns** | Gerard Meszaros | 16 | 19 |
| 13 | **Building Microservices** | Sam Newman | 10 | 12 |

> **Nota**: I conteggi nodi/archi sono approssimativi — ogni libro ha esteso nodi esistenti anziché crearne di nuovi (regola #3: niente duplicati). Il grafo risultante ha **241 nodi** e **268 archi** totali.

---

## Indice dei concetti

### Principles (40)

| ID | Concetto | File |
|----|----------|------|
| `architecture-goal` | Goal of Software Architecture | [knowledge/principles/architecture-goal.md](knowledge/principles/architecture-goal.md) |
| `assertion-ddd` | Assertions (DDD) | [knowledge/principles/assertion-ddd.md](knowledge/principles/assertion-ddd.md) |
| `boy-scout-rule` | Boy Scout Rule | [knowledge/principles/boy-scout-rule.md](knowledge/principles/boy-scout-rule.md) |
| `closure-of-operations` | Closure of Operations | [knowledge/principles/closure-of-operations.md](knowledge/principles/closure-of-operations.md) |
| `cohesion` | Cohesion | [knowledge/principles/cohesion.md](knowledge/principles/cohesion.md) |
| `command-query-separation` | Command Query Separation | [knowledge/principles/command-query-separation.md](knowledge/principles/command-query-separation.md) |
| `comments` | Commenti | [knowledge/principles/comments.md](knowledge/principles/comments.md) |
| `conceptual-contours` | Conceptual Contours | [knowledge/principles/conceptual-contours.md](knowledge/principles/conceptual-contours.md) |
| `dependency-inversion-principle` | Dependency Inversion Principle | [knowledge/principles/dependency-inversion-principle.md](knowledge/principles/dependency-inversion-principle.md) |
| `design-by-contract` | Design by Contract (DbC) | [knowledge/principles/design-by-contract.md](knowledge/principles/design-by-contract.md) |
| `do-one-thing` | Do One Thing | [knowledge/principles/do-one-thing.md](knowledge/principles/do-one-thing.md) |
| `dry` | Don't Repeat Yourself | [knowledge/principles/dry.md](knowledge/principles/dry.md) |
| `emergent-design` | Emergent Design | [knowledge/principles/emergent-design.md](knowledge/principles/emergent-design.md) |
| `exceptions-over-error-codes` | Exceptions Over Error Codes | [knowledge/principles/exceptions-over-error-codes.md](knowledge/principles/exceptions-over-error-codes.md) |
| `formatting` | Formattazione | [knowledge/principles/formatting.md](knowledge/principles/formatting.md) |
| `function-arguments` | Function Arguments | [knowledge/principles/function-arguments.md](knowledge/principles/function-arguments.md) |
| `immutability-architecture` | Immutability and Architecture | [knowledge/principles/immutability-architecture.md](knowledge/principles/immutability-architecture.md) |
| `intention-revealing-interface` | Intention-Revealing Interface | [knowledge/principles/intention-revealing-interface.md](knowledge/principles/intention-revealing-interface.md) |
| `interface-segregation-principle` | Interface Segregation Principle (ISP) | [knowledge/principles/interface-segregation-principle.md](knowledge/principles/interface-segregation-principle.md) |
| `kiss` | KISS (Keep It Simple, Stupid) | [knowledge/principles/kiss.md](knowledge/principles/kiss.md) |
| `liskov-substitution-principle` | Liskov Substitution Principle (LSP) | [knowledge/principles/liskov-substitution-principle.md](knowledge/principles/liskov-substitution-principle.md) |
| `model-driven-design` | Model-Driven Design | [knowledge/principles/model-driven-design.md](knowledge/principles/model-driven-design.md) |
| `naming` | Meaningful Names | [knowledge/principles/naming.md](knowledge/principles/naming.md) |
| `no-side-effects` | No Side Effects | [knowledge/principles/no-side-effects.md](knowledge/principles/no-side-effects.md) |
| `one-level-of-abstraction` | One Level of Abstraction per Function | [knowledge/principles/one-level-of-abstraction.md](knowledge/principles/one-level-of-abstraction.md) |
| `open-closed-principle` | Open-Closed Principle | [knowledge/principles/open-closed-principle.md](knowledge/principles/open-closed-principle.md) |
| `orthogonality` | Orthogonality | [knowledge/principles/orthogonality.md](knowledge/principles/orthogonality.md) |
| `paradigms-architecture` | Three Programming Paradigms and Architecture | [knowledge/principles/paradigms-architecture.md](knowledge/principles/paradigms-architecture.md) |
| `polymorphism-dependency-inversion` | Polymorphism as the Foundation of Architecture | [knowledge/principles/polymorphism-dependency-inversion.md](knowledge/principles/polymorphism-dependency-inversion.md) |
| `pragmatic-programmer` | The Pragmatic Programmer | [knowledge/principles/pragmatic-programmer.md](knowledge/principles/pragmatic-programmer.md) |
| `professionalism` | Professionalism | [knowledge/principles/professionalism.md](knowledge/principles/professionalism.md) |
| `readability` | Readability | [knowledge/principles/readability.md](knowledge/principles/readability.md) |
| `reversibility` | Reversibility | [knowledge/principles/reversibility.md](knowledge/principles/reversibility.md) |
| `side-effect-free-function` | Side-Effect-Free Function | [knowledge/principles/side-effect-free-function.md](knowledge/principles/side-effect-free-function.md) |
| `single-responsibility-principle` | Single Responsibility Principle | [knowledge/principles/single-responsibility-principle.md](knowledge/principles/single-responsibility-principle.md) |
| `small-functions` | Small Functions | [knowledge/principles/small-functions.md](knowledge/principles/small-functions.md) |
| `srp-actors` | Single Responsibility Principle (SRP) — Actor Version | [knowledge/principles/srp-actors.md](knowledge/principles/srp-actors.md) |
| `standalone-classes` | Standalone Classes | [knowledge/principles/standalone-classes.md](knowledge/principles/standalone-classes.md) |
| `switch-polymorphism` | Switch/Polymorphism | [knowledge/principles/switch-polymorphism.md](knowledge/principles/switch-polymorphism.md) |
| `ubiquitous-language` | Ubiquitous Language | [knowledge/principles/ubiquitous-language.md](knowledge/principles/ubiquitous-language.md) |

### Architecture (34)

| ID | Concetto | File |
|----|----------|------|
| `aggregate-ddd` | Aggregate (DDD) | [knowledge/architecture/aggregate-ddd.md](knowledge/architecture/aggregate-ddd.md) |
| `boundaries` | Boundaries | [knowledge/architecture/boundaries.md](knowledge/architecture/boundaries.md) |
| `boundary-anatomy` | Boundary Anatomy | [knowledge/architecture/boundary-anatomy.md](knowledge/architecture/boundary-anatomy.md) |
| `bounded-context` | Bounded Context | [knowledge/architecture/bounded-context.md](knowledge/architecture/bounded-context.md) |
| `classes` | Classes | [knowledge/architecture/classes.md](knowledge/architecture/classes.md) |
| `clean-architecture` | Clean Architecture | [knowledge/architecture/clean-architecture.md](knowledge/architecture/clean-architecture.md) |
| `component-principles` | Component Principles | [knowledge/architecture/component-principles.md](knowledge/architecture/component-principles.md) |
| `context-map` | Context Map | [knowledge/architecture/context-map.md](knowledge/architecture/context-map.md) |
| `context-relationships` | Relationships Between Bounded Contexts | [knowledge/architecture/context-relationships.md](knowledge/architecture/context-relationships.md) |
| `core-domain` | Core Domain | [knowledge/architecture/core-domain.md](knowledge/architecture/core-domain.md) |
| `cross-cutting-concerns` | Cross-Cutting Concerns | [knowledge/architecture/cross-cutting-concerns.md](knowledge/architecture/cross-cutting-concerns.md) |
| `data-abstraction` | Data Abstraction | [knowledge/architecture/data-abstraction.md](knowledge/architecture/data-abstraction.md) |
| `data-object-anti-symmetry` | Data Object Anti-Symmetry | [knowledge/architecture/data-object-anti-symmetry.md](knowledge/architecture/data-object-anti-symmetry.md) |
| `database-web-details` | Database and Web Are Details | [knowledge/architecture/database-web-details.md](knowledge/architecture/database-web-details.md) |
| `distillation` | Distillation | [knowledge/architecture/distillation.md](knowledge/architecture/distillation.md) |
| `domain-service` | Domain Service (DDD) | [knowledge/architecture/domain-service.md](knowledge/architecture/domain-service.md) |
| `domain-vision-statement` | Domain Vision Statement | [knowledge/architecture/domain-vision-statement.md](knowledge/architecture/domain-vision-statement.md) |
| `entities` | Entities | [knowledge/architecture/entities.md](knowledge/architecture/entities.md) |
| `entity-ddd` | Entity (DDD) | [knowledge/architecture/entity-ddd.md](knowledge/architecture/entity-ddd.md) |
| `event-sourcing` | Event Sourcing | [knowledge/architecture/event-sourcing.md](knowledge/architecture/event-sourcing.md) |
| `frameworks-are-details` | Frameworks Are Details | [knowledge/architecture/frameworks-are-details.md](knowledge/architecture/frameworks-are-details.md) |
| `generic-subdomain` | Generic Subdomain | [knowledge/architecture/generic-subdomain.md](knowledge/architecture/generic-subdomain.md) |
| `large-scale-structure` | Large-Scale Structure | [knowledge/architecture/large-scale-structure.md](knowledge/architecture/large-scale-structure.md) |
| `law-of-demeter` | Law of Demeter | [knowledge/architecture/law-of-demeter.md](knowledge/architecture/law-of-demeter.md) |
| `microservice-architecture` | Microservice Architecture | [knowledge/architecture/microservice-architecture.md](knowledge/architecture/microservice-architecture.md) |
| `packaging-principles` | Packaging and Code Organization | [knowledge/architecture/packaging-principles.md](knowledge/architecture/packaging-principles.md) |
| `partial-boundaries` | Partial Boundaries | [knowledge/architecture/partial-boundaries.md](knowledge/architecture/partial-boundaries.md) |
| `plugin-architecture` | Plugin Architecture | [knowledge/architecture/plugin-architecture.md](knowledge/architecture/plugin-architecture.md) |
| `policy-level` | Policy and Level | [knowledge/architecture/policy-level.md](knowledge/architecture/policy-level.md) |
| `screaming-architecture` | Screaming Architecture | [knowledge/architecture/screaming-architecture.md](knowledge/architecture/screaming-architecture.md) |
| `smart-ui` | Smart UI Anti-Pattern | [knowledge/architecture/smart-ui.md](knowledge/architecture/smart-ui.md) |
| `systems` | Systems | [knowledge/architecture/systems.md](knowledge/architecture/systems.md) |
| `use-cases` | Use Cases | [knowledge/architecture/use-cases.md](knowledge/architecture/use-cases.md) |
| `value-object` | Value Object (DDD) | [knowledge/architecture/value-object.md](knowledge/architecture/value-object.md) |

### Patterns (50)

| ID | Concetto | File |
|----|----------|------|
| `abstract-factory` | Abstract Factory | [knowledge/patterns/abstract-factory.md](knowledge/patterns/abstract-factory.md) |
| `active-record` | Active Record | [knowledge/patterns/active-record.md](knowledge/patterns/active-record.md) |
| `adapter-pattern` | Adapter Pattern | [knowledge/patterns/adapter-pattern.md](knowledge/patterns/adapter-pattern.md) |
| `api-gateway` | API Gateway | [knowledge/patterns/api-gateway.md](knowledge/patterns/api-gateway.md) |
| `bridge` | Bridge | [knowledge/patterns/bridge.md](knowledge/patterns/bridge.md) |
| `builder` | Builder | [knowledge/patterns/builder.md](knowledge/patterns/builder.md) |
| `chain-of-responsibility` | Chain of Responsibility | [knowledge/patterns/chain-of-responsibility.md](knowledge/patterns/chain-of-responsibility.md) |
| `circuit-breaker` | Circuit Breaker | [knowledge/patterns/circuit-breaker.md](knowledge/patterns/circuit-breaker.md) |
| `command` | Command | [knowledge/patterns/command.md](knowledge/patterns/command.md) |
| `composite` | Composite | [knowledge/patterns/composite.md](knowledge/patterns/composite.md) |
| `cqrs-pattern` | CQRS — Command Query Responsibility Segregation | [knowledge/patterns/cqrs-pattern.md](knowledge/patterns/cqrs-pattern.md) |
| `data-mapper` | Data Mapper | [knowledge/patterns/data-mapper.md](knowledge/patterns/data-mapper.md) |
| `database-gateway` | Database Gateway | [knowledge/patterns/database-gateway.md](knowledge/patterns/database-gateway.md) |
| `decorator` | Decorator | [knowledge/patterns/decorator.md](knowledge/patterns/decorator.md) |
| `dependency-injection` | Dependency Injection | [knowledge/patterns/dependency-injection.md](knowledge/patterns/dependency-injection.md) |
| `domain-model` | Domain Model | [knowledge/patterns/domain-model.md](knowledge/patterns/domain-model.md) |
| `factory-ddd` | Factory (DDD) | [knowledge/patterns/factory-ddd.md](knowledge/patterns/factory-ddd.md) |
| `factory-method` | Factory Method | [knowledge/patterns/factory-method.md](knowledge/patterns/factory-method.md) |
| `factory-pattern` | Factory Pattern | [knowledge/patterns/factory-pattern.md](knowledge/patterns/factory-pattern.md) |
| `flyweight` | Flyweight | [knowledge/patterns/flyweight.md](knowledge/patterns/flyweight.md) |
| `gof-pattern-relationships` | Pattern Relationships and Categories | [knowledge/patterns/gof-pattern-relationships.md](knowledge/patterns/gof-pattern-relationships.md) |
| `gof-principles` | GoF Design Principles | [knowledge/patterns/gof-principles.md](knowledge/patterns/gof-principles.md) |
| `humble-object-pattern` | Humble Object Pattern | [knowledge/patterns/humble-object-pattern.md](knowledge/patterns/humble-object-pattern.md) |
| `identity-map` | Identity Map | [knowledge/patterns/identity-map.md](knowledge/patterns/identity-map.md) |
| `interpreter` | Interpreter | [knowledge/patterns/interpreter.md](knowledge/patterns/interpreter.md) |
| `iterator` | Iterator | [knowledge/patterns/iterator.md](knowledge/patterns/iterator.md) |
| `lazy-load` | Lazy Load | [knowledge/patterns/lazy-load.md](knowledge/patterns/lazy-load.md) |
| `mediator` | Mediator | [knowledge/patterns/mediator.md](knowledge/patterns/mediator.md) |
| `memento` | Memento | [knowledge/patterns/memento.md](knowledge/patterns/memento.md) |
| `observer` | Observer | [knowledge/patterns/observer.md](knowledge/patterns/observer.md) |
| `orm-inheritance` | ORM Inheritance Patterns | [knowledge/patterns/orm-inheritance.md](knowledge/patterns/orm-inheritance.md) |
| `presenter-view` | Presenter e View | [knowledge/patterns/presenter-view.md](knowledge/patterns/presenter-view.md) |
| `prototype` | Prototype | [knowledge/patterns/prototype.md](knowledge/patterns/prototype.md) |
| `proxy` | Proxy | [knowledge/patterns/proxy.md](knowledge/patterns/proxy.md) |
| `repository-ddd` | Repository (DDD) | [knowledge/patterns/repository-ddd.md](knowledge/patterns/repository-ddd.md) |
| `row-data-gateway` | Row Data Gateway | [knowledge/patterns/row-data-gateway.md](knowledge/patterns/row-data-gateway.md) |
| `saga-pattern` | Saga Pattern | [knowledge/patterns/saga-pattern.md](knowledge/patterns/saga-pattern.md) |
| `service-discovery` | Service Discovery | [knowledge/patterns/service-discovery.md](knowledge/patterns/service-discovery.md) |
| `service-layer` | Service Layer | [knowledge/patterns/service-layer.md](knowledge/patterns/service-layer.md) |
| `singleton` | Singleton | [knowledge/patterns/singleton.md](knowledge/patterns/singleton.md) |
| `special-case-pattern` | Special Case Pattern | [knowledge/patterns/special-case-pattern.md](knowledge/patterns/special-case-pattern.md) |
| `specification-pattern` | Specification | [knowledge/patterns/specification-pattern.md](knowledge/patterns/specification-pattern.md) |
| `state` | State | [knowledge/patterns/state.md](knowledge/patterns/state.md) |
| `strangler-fig` | Strangler Fig Pattern | [knowledge/patterns/strangler-fig.md](knowledge/patterns/strangler-fig.md) |
| `strategy` | Strategy | [knowledge/patterns/strategy.md](knowledge/patterns/strategy.md) |
| `table-data-gateway` | Table Data Gateway | [knowledge/patterns/table-data-gateway.md](knowledge/patterns/table-data-gateway.md) |
| `template-method` | Template Method | [knowledge/patterns/template-method.md](knowledge/patterns/template-method.md) |
| `transaction-script` | Transaction Script | [knowledge/patterns/transaction-script.md](knowledge/patterns/transaction-script.md) |
| `unit-of-work` | Unit of Work | [knowledge/patterns/unit-of-work.md](knowledge/patterns/unit-of-work.md) |
| `visitor` | Visitor | [knowledge/patterns/visitor.md](knowledge/patterns/visitor.md) |

### Anti-Patterns (6)

| ID | Concetto | File |
|----|----------|------|
| `code-smells` | Code Smells | [knowledge/anti-patterns/code-smells.md](knowledge/anti-patterns/code-smells.md) |
| `evil-wizards` | Evil Wizards | [knowledge/anti-patterns/evil-wizards.md](knowledge/anti-patterns/evil-wizards.md) |
| `god-object` | God Object | [knowledge/anti-patterns/god-object.md](knowledge/anti-patterns/god-object.md) |
| `programming-by-coincidence` | Programming by Coincidence | [knowledge/anti-patterns/programming-by-coincidence.md](knowledge/anti-patterns/programming-by-coincidence.md) |
| `spaghetti-code` | Spaghetti Code | [knowledge/anti-patterns/spaghetti-code.md](knowledge/anti-patterns/spaghetti-code.md) |
| `temporal-coupling` | Temporal Coupling | [knowledge/anti-patterns/temporal-coupling.md](knowledge/anti-patterns/temporal-coupling.md) |

### Testing (30)

| ID | Concetto | File |
|----|----------|------|
| `behavior-verification` | Behavior Verification | [knowledge/testing/behavior-verification.md](knowledge/testing/behavior-verification.md) |
| `characterization-tests` | Characterization Tests | [knowledge/testing/characterization-tests.md](knowledge/testing/characterization-tests.md) |
| `clean-tests` | Clean Tests | [knowledge/testing/clean-tests.md](knowledge/testing/clean-tests.md) |
| `creation-method` | Creation Method | [knowledge/testing/creation-method.md](knowledge/testing/creation-method.md) |
| `custom-assertion` | Custom Assertion | [knowledge/testing/custom-assertion.md](knowledge/testing/custom-assertion.md) |
| `data-driven-test` | Data-Driven Test | [knowledge/testing/data-driven-test.md](knowledge/testing/data-driven-test.md) |
| `database-sandbox` | Database Sandbox | [knowledge/testing/database-sandbox.md](knowledge/testing/database-sandbox.md) |
| `delta-assertion` | Delta Assertion | [knowledge/testing/delta-assertion.md](knowledge/testing/delta-assertion.md) |
| `fake-object` | Fake Object | [knowledge/testing/fake-object.md](knowledge/testing/fake-object.md) |
| `first-principles` | F.I.R.S.T. Principles | [knowledge/testing/first-principles.md](knowledge/testing/first-principles.md) |
| `four-phase-test` | Four-Phase Test | [knowledge/testing/four-phase-test.md](knowledge/testing/four-phase-test.md) |
| `fresh-fixture` | Fresh Fixture | [knowledge/testing/fresh-fixture.md](knowledge/testing/fresh-fixture.md) |
| `guard-assertion` | Guard Assertion | [knowledge/testing/guard-assertion.md](knowledge/testing/guard-assertion.md) |
| `mock-object` | Mock Object | [knowledge/testing/mock-object.md](knowledge/testing/mock-object.md) |
| `ruthless-testing` | Ruthless Testing | [knowledge/testing/ruthless-testing.md](knowledge/testing/ruthless-testing.md) |
| `shared-fixture` | Shared Fixture | [knowledge/testing/shared-fixture.md](knowledge/testing/shared-fixture.md) |
| `state-verification` | State Verification | [knowledge/testing/state-verification.md](knowledge/testing/state-verification.md) |
| `tdd-money-example` | TDD Money Example | [knowledge/testing/tdd-money-example.md](knowledge/testing/tdd-money-example.md) |
| `tdd-patterns` | TDD Patterns | [knowledge/testing/tdd-patterns.md](knowledge/testing/tdd-patterns.md) |
| `tdd-process` | TDD Process (Red-Green-Refactor) | [knowledge/testing/tdd-process.md](knowledge/testing/tdd-process.md) |
| `tdd-xunit` | TDD and xUnit | [knowledge/testing/tdd-xunit.md](knowledge/testing/tdd-xunit.md) |
| `tdd` | TDD — Test-Driven Development | [knowledge/testing/tdd.md](knowledge/testing/tdd.md) |
| `test-anti-patterns` | Test Anti-Patterns | [knowledge/testing/test-anti-patterns.md](knowledge/testing/test-anti-patterns.md) |
| `test-boundary` | Test Boundary | [knowledge/testing/test-boundary.md](knowledge/testing/test-boundary.md) |
| `test-double-comparison` | Test Double Comparison | [knowledge/testing/test-double-comparison.md](knowledge/testing/test-double-comparison.md) |
| `test-double` | Test Double | [knowledge/testing/test-double.md](knowledge/testing/test-double.md) |
| `test-spy` | Test Spy | [knowledge/testing/test-spy.md](knowledge/testing/test-spy.md) |
| `test-structure` | Test Structure (BUILD-OPERATE-CHECK) | [knowledge/testing/test-structure.md](knowledge/testing/test-structure.md) |
| `test-stub` | Test Stub | [knowledge/testing/test-stub.md](knowledge/testing/test-stub.md) |
| `unit-tests` | Unit Tests | [knowledge/testing/unit-tests.md](knowledge/testing/unit-tests.md) |

### Refactoring (31)

| ID | Concetto | File |
|----|----------|------|
| `bad-smells` | Code Smells Catalog | [knowledge/refactoring/bad-smells.md](knowledge/refactoring/bad-smells.md) |
| `big-refactorings` | Big Refactorings | [knowledge/refactoring/big-refactorings.md](knowledge/refactoring/big-refactorings.md) |
| `dependency-breaking` | Dependency Breaking Techniques | [knowledge/refactoring/dependency-breaking.md](knowledge/refactoring/dependency-breaking.md) |
| `effect-analysis` | Effect Analysis | [knowledge/refactoring/effect-analysis.md](knowledge/refactoring/effect-analysis.md) |
| `extract-class` | Extract Class | [knowledge/refactoring/extract-class.md](knowledge/refactoring/extract-class.md) |
| `extract-method` | Extract Method | [knowledge/refactoring/extract-method.md](knowledge/refactoring/extract-method.md) |
| `form-template-method` | Form Template Method | [knowledge/refactoring/form-template-method.md](knowledge/refactoring/form-template-method.md) |
| `hide-delegate` | Hide Delegate | [knowledge/refactoring/hide-delegate.md](knowledge/refactoring/hide-delegate.md) |
| `inline-class` | Inline Class | [knowledge/refactoring/inline-class.md](knowledge/refactoring/inline-class.md) |
| `inline-method` | Inline Method | [knowledge/refactoring/inline-method.md](knowledge/refactoring/inline-method.md) |
| `introduce-explaining-variable` | Introduce Explaining Variable | [knowledge/refactoring/introduce-explaining-variable.md](knowledge/refactoring/introduce-explaining-variable.md) |
| `introduce-null-object` | Introduce Null Object | [knowledge/refactoring/introduce-null-object.md](knowledge/refactoring/introduce-null-object.md) |
| `legacy-change-algorithm` | Legacy Change Algorithm | [knowledge/refactoring/legacy-change-algorithm.md](knowledge/refactoring/legacy-change-algorithm.md) |
| `legacy-code` | Legacy Code | [knowledge/refactoring/legacy-code.md](knowledge/refactoring/legacy-code.md) |
| `move-method` | Move Method | [knowledge/refactoring/move-method.md](knowledge/refactoring/move-method.md) |
| `refactoring-definition` | Refactoring Defined | [knowledge/refactoring/refactoring-definition.md](knowledge/refactoring/refactoring-definition.md) |
| `rename-method` | Rename Method | [knowledge/refactoring/rename-method.md](knowledge/refactoring/rename-method.md) |
| `rename-variable` | Rename Variable | [knowledge/refactoring/rename-variable.md](knowledge/refactoring/rename-variable.md) |
| `replace-conditional-with-polymorphism` | Replace Conditional With Polymorphism | [knowledge/refactoring/replace-conditional-with-polymorphism.md](knowledge/refactoring/replace-conditional-with-polymorphism.md) |
| `replace-inheritance-with-delegation` | Replace Inheritance With Delegation | [knowledge/refactoring/replace-inheritance-with-delegation.md](knowledge/refactoring/replace-inheritance-with-delegation.md) |
| `replace-nested-conditional-with-guard-clauses` | Replace Nested Conditional With Guard Clauses | [knowledge/refactoring/replace-nested-conditional-with-guard-clauses.md](knowledge/refactoring/replace-nested-conditional-with-guard-clauses.md) |
| `replace-temp-with-query` | Replace Temp with Query | [knowledge/refactoring/replace-temp-with-query.md](knowledge/refactoring/replace-temp-with-query.md) |
| `rule-of-three` | Rule of Three | [knowledge/refactoring/rule-of-three.md](knowledge/refactoring/rule-of-three.md) |
| `seam-model` | Seam Model | [knowledge/refactoring/seam-model.md](knowledge/refactoring/seam-model.md) |
| `self-testing-code` | Self-Testing Code | [knowledge/refactoring/self-testing-code.md](knowledge/refactoring/self-testing-code.md) |
| `sensing-separation` | Sensing and Separation | [knowledge/refactoring/sensing-separation.md](knowledge/refactoring/sensing-separation.md) |
| `separate-query-from-modifier` | Separate Query From Modifier | [knowledge/refactoring/separate-query-from-modifier.md](knowledge/refactoring/separate-query-from-modifier.md) |
| `sprout-method` | Sprout Method | [knowledge/refactoring/sprout-method.md](knowledge/refactoring/sprout-method.md) |
| `technical-debt` | Technical Debt | [knowledge/refactoring/technical-debt.md](knowledge/refactoring/technical-debt.md) |
| `two-hats` | Two Hats Metaphor | [knowledge/refactoring/two-hats.md](knowledge/refactoring/two-hats.md) |
| `wrap-method` | Wrap Method | [knowledge/refactoring/wrap-method.md](knowledge/refactoring/wrap-method.md) |

### Security (1)

| ID | Concetto | File |
|----|----------|------|
| `error-handling` | Gestione degli Errori (Error Handling) | [knowledge/security/error-handling.md](knowledge/security/error-handling.md) |

### Performance (2)

| ID | Concetto | File |
|----|----------|------|
| `code-tuning` | Code Tuning | [knowledge/performance/code-tuning.md](knowledge/performance/code-tuning.md) |
| `concurrency` | Concurrency | [knowledge/performance/concurrency.md](knowledge/performance/concurrency.md) |

### Methodology (23)

| ID | Concetto | File |
|----|----------|------|
| `blue-green-deployment` | Blue-Green Deployment | [knowledge/methodology/blue-green-deployment.md](knowledge/methodology/blue-green-deployment.md) |
| `code-complete` | Code Complete 2 | [knowledge/methodology/code-complete.md](knowledge/methodology/code-complete.md) |
| `code-reviews` | Code Reviews | [knowledge/methodology/code-reviews.md](knowledge/methodology/code-reviews.md) |
| `configuration-management` | Configuration Management | [knowledge/methodology/configuration-management.md](knowledge/methodology/configuration-management.md) |
| `continuous-delivery` | Continuous Delivery | [knowledge/methodology/continuous-delivery.md](knowledge/methodology/continuous-delivery.md) |
| `continuous-integration` | Continuous Integration | [knowledge/methodology/continuous-integration.md](knowledge/methodology/continuous-integration.md) |
| `database-migrations` | Database Migrations | [knowledge/methodology/database-migrations.md](knowledge/methodology/database-migrations.md) |
| `defensive-programming` | Defensive Programming | [knowledge/methodology/defensive-programming.md](knowledge/methodology/defensive-programming.md) |
| `deployment-pipeline` | Deployment Pipeline | [knowledge/methodology/deployment-pipeline.md](knowledge/methodology/deployment-pipeline.md) |
| `design-in-construction` | Design in Construction | [knowledge/methodology/design-in-construction.md](knowledge/methodology/design-in-construction.md) |
| `estimating` | Estimating | [knowledge/methodology/estimating.md](knowledge/methodology/estimating.md) |
| `good-enough-software` | Good-Enough Software | [knowledge/methodology/good-enough-software.md](knowledge/methodology/good-enough-software.md) |
| `infrastructure-as-code` | Infrastructure as Code | [knowledge/methodology/infrastructure-as-code.md](knowledge/methodology/infrastructure-as-code.md) |
| `knowledge-portfolio` | Knowledge Portfolio | [knowledge/methodology/knowledge-portfolio.md](knowledge/methodology/knowledge-portfolio.md) |
| `prototypes-post-it` | Prototypes and Post-it Notes | [knowledge/methodology/prototypes-post-it.md](knowledge/methodology/prototypes-post-it.md) |
| `rubber-duck-debugging` | Rubber Duck Debugging | [knowledge/methodology/rubber-duck-debugging.md](knowledge/methodology/rubber-duck-debugging.md) |
| `software-construction` | Software Construction | [knowledge/methodology/software-construction.md](knowledge/methodology/software-construction.md) |
| `software-entropy` | Software Entropy | [knowledge/methodology/software-entropy.md](knowledge/methodology/software-entropy.md) |
| `software-quality` | Software Quality | [knowledge/methodology/software-quality.md](knowledge/methodology/software-quality.md) |
| `stone-soup` | Stone Soup / Boiled Frogs | [knowledge/methodology/stone-soup.md](knowledge/methodology/stone-soup.md) |
| `tracer-bullets` | Tracer Bullets | [knowledge/methodology/tracer-bullets.md](knowledge/methodology/tracer-bullets.md) |
| `ubiquitous-automation` | Ubiquitous Automation | [knowledge/methodology/ubiquitous-automation.md](knowledge/methodology/ubiquitous-automation.md) |
| `zero-downtime-deployment` | Zero-Downtime Deployment | [knowledge/methodology/zero-downtime-deployment.md](knowledge/methodology/zero-downtime-deployment.md) |

---

## Grafo delle relazioni

Il grafo contiene **268 archi** tra **241 nodi**. Le relazioni sono categorizzate per tipo:

| Tipo | Significato |
|------|-------------|
| `IMPLEMENTS` | Un pattern implementa un principio |
| `PREVENTS` | Una pratica previene un problema |
| `IMPROVES` | Un pattern migliora una qualità |
| `SUPPORTS` | Un concetto supporta un altro |
| `CONFLICTS_WITH` | Trade-off / conflitto |
| `RELATED_TO` | Relazione generica |
| `DEPENDS_ON` | Dipendenza |
| `IS_A` | Relazione gerarchica |
| `ALTERNATIVE_TO` | Alternativa |
| `COMPOSED_OF` | Composizione |

Distribuzione nodi per categoria:

| Categoria | Nodi |
|-----------|------|
| principle | 46 |
| architecture | 34 |
| pattern | 62 |
| anti-pattern | 9 |
| testing | 29 |
| refactoring | 33 |
| security | 1 |
| performance | 2 |
| methodology | 23 |
| concept | 2 |
| **Totale** | **241** |

---

## Manutenzione

- **Aggiungere un libro**: posizionare il PDF in `books/inbox/`
- **Forzare rielaborazione**: spostare da `processed/` a `inbox/`
- **Libro fallito**: controllare `books/failed/` per il report dell'errore
- **Verificare il grafo**: `graph/knowledge-graph.json`
- **Istruzioni per Claude**: `CLAUDE.md` e `.claude/settings.json`

---

*Knowledge Base iniziata il 2026-06-29 — 13 libri, 241 nodi, 268 archi, 217 file*
