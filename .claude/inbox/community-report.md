# Community Detection Report — Knowledge Graph

> Analisi di comunita: **241 nodi**, **268 archi**, **12 tipi di relazione**
> Generato: 2026-06-29

---

## Top 15 Nodi per Connettivita

| # | Nodo | Grado | Categoria | Out | In |
|---|------|-------|-----------|-----|----|
| 1 | `clean-code` | 15 | principle | 10 | 5 |
| 2 | `single-responsibility-principle` | 13 | principle | 2 | 13 |
| 3 | `clean-architecture` | 12 | principle | 7 | 5 |
| 4 | `refactoring` | 9 | refactoring | 7 | 2 |
| 5 | `naming` | 8 | principle | 5 | 5 |
| 6 | `open-closed-principle` | 8 | principle | 1 | 8 |
| 7 | `small-functions` | 7 | principle | 4 | 5 |
| 8 | `unit-tests` | 6 | testing | 2 | 5 |
| 9 | `dependency-rule` | 6 | principle | 1 | 5 |
| 10 | `bounded-context` | 6 | architecture | 2 | 4 |
| 11 | `readability` | 5 | principle | 0 | 5 |
| 12 | `tdd` | 5 | testing | 1 | 5 |
| 13 | `polymorphism-power` | 5 | principle | 1 | 4 |
| 14 | `aggregate` | 5 | architecture | 3 | 2 |
| 15 | `test-double` | 5 | testing | 5 | 0 |


---

## Top 10 Nodi per Betweenness Approssimata

Nodi che fanno da ponte tra gruppi di vicini altrimenti sconnessi.

| # | Nodo | Betweenness | Grado | Categoria |
|---|------|------------|-------|-----------|
| 1 | `clean-code` | 98 | 15 | principle |
| 2 | `single-responsibility-principle` | 76 | 13 | principle |
| 3 | `clean-architecture` | 60 | 12 | principle |
| 4 | `refactoring` | 34 | 9 | refactoring |
| 5 | `open-closed-principle` | 28 | 8 | principle |
| 6 | `naming` | 19 | 8 | principle |
| 7 | `small-functions` | 18 | 7 | principle |
| 8 | `bounded-context` | 15 | 6 | architecture |
| 9 | `dependency-rule` | 14 | 6 | principle |
| 10 | `unit-tests` | 12 | 6 | testing |


---

## Ponti Inter-Categoria

Nodi che collegano il maggior numero di categorie diverse.

| # | Nodo | Cat. Raggiunte | Grado | Categorie |
|---|------|---------------|-------|-----------|
| 1 | `single-responsibility-principle` | 6 | 15 | anti-pattern, architecture, pattern, performance, principle, refactoring |
| 2 | `refactoring` | 5 | 9 | anti-pattern, concept, principle, refactoring, testing |
| 3 | `clean-code` | 4 | 15 | anti-pattern, principle, refactoring, testing |
| 4 | `clean-architecture` | 3 | 12 | architecture, principle, testing |
| 5 | `small-functions` | 3 | 9 | anti-pattern, principle, refactoring |
| 6 | `open-closed-principle` | 3 | 9 | pattern, principle, refactoring |
| 7 | `command-query-separation` | 3 | 5 | pattern, principle, refactoring |
| 8 | `dry` | 3 | 5 | anti-pattern, principle, refactoring |
| 9 | `switch-polymorphism` | 3 | 5 | pattern, principle, refactoring |
| 10 | `polymorphism-power` | 3 | 5 | architecture, principle, refactoring |


---

## Isole (0-1 link)

| # | Nodo | Grado | Categoria |
|---|------|-------|-----------|
| 1 | `partial-boundaries` | 0 | architecture |
| 2 | `inline-method` | 0 | refactoring |
| 3 | `replace-temp-with-query` | 0 | refactoring |
| 4 | `introduce-explaining-variable` | 0 | refactoring |
| 5 | `move-field` | 0 | refactoring |
| 6 | `replace-nested-conditional-with-guard-clauses` | 0 | refactoring |
| 7 | `replace-inheritance-with-delegation` | 0 | refactoring |
| 8 | `tease-apart-inheritance` | 0 | refactoring |
| 9 | `convert-procedural-design-to-objects` | 0 | refactoring |
| 10 | `replace-type-code-with-state-strategy` | 0 | refactoring |
| 11 | `preserve-whole-object` | 0 | refactoring |
| 12 | `customer-supplier` | 0 | architecture |
| 13 | `conformist` | 0 | architecture |
| 14 | `separate-ways` | 0 | architecture |
| 15 | `open-host-service` | 0 | architecture |
| 16 | `published-language` | 0 | architecture |
| 17 | `assertion-ddd` | 0 | principle |
| 18 | `conceptual-contours` | 0 | principle |
| 19 | `builder` | 0 | pattern |
| 20 | `bridge` | 0 | pattern |
| 21 | `composite` | 0 | pattern |
| 22 | `flyweight` | 0 | pattern |
| 23 | `proxy` | 0 | pattern |
| 24 | `interpreter` | 0 | pattern |
| 25 | `iterator` | 0 | pattern |
| 26 | `mediator` | 0 | pattern |
| 27 | `memento` | 0 | pattern |
| 28 | `observer` | 0 | pattern |
| 29 | `visitor` | 0 | pattern |
| 30 | `shared-fixture` | 0 | testing |
| 31 | `creation-method` | 0 | testing |
| 32 | `data-driven-test` | 0 | testing |
| 33 | `good-enough-software` | 0 | principle |
| 34 | `stone-soup` | 0 | methodology |
| 35 | `rubber-duck-debugging` | 0 | methodology |
| 36 | `evil-wizards` | 0 | anti-pattern |
| 37 | `circles-and-arrows` | 0 | methodology |
| 38 | `row-data-gateway` | 0 | pattern |
| 39 | `single-table-inheritance` | 0 | pattern |
| 40 | `class-table-inheritance` | 0 | pattern |
| 41 | `concrete-table-inheritance` | 0 | pattern |
| 42 | `front-controller` | 0 | pattern |
| 43 | `page-controller` | 0 | pattern |
| 44 | `template-view` | 0 | pattern |
| 45 | `pessimistic-offline-lock` | 0 | pattern |
| 46 | `poeaa-base` | 0 | pattern |
| 47 | `code-tuning` | 0 | performance |
| 48 | `software-quality` | 0 | methodology |
| 49 | `construction-planning` | 0 | methodology |
| 50 | `broken-windows-theory` | 1 | principle |
| 51 | `code-sense` | 1 | concept |
| 52 | `function-arguments` | 1 | principle |
| 53 | `exceptions-over-error-codes` | 1 | principle |
| 54 | `data-abstraction` | 1 | architecture |
| 55 | `data-object-anti-symmetry` | 1 | architecture |
| 56 | `code-smells` | 1 | anti-pattern |
| 57 | `rename-variable` | 1 | refactoring |
| 58 | `database-details` | 1 | architecture |
| 59 | `web-details` | 1 | architecture |
| 60 | `interface-segregation-principle` | 1 | principle |
| 61 | `policy-level` | 1 | architecture |
| 62 | `rule-of-three` | 1 | principle |
| 63 | `two-hats` | 1 | principle |
| 64 | `technical-debt` | 1 | concept |
| 65 | `move-method` | 1 | refactoring |
| 66 | `hide-delegate` | 1 | refactoring |
| 67 | `introduce-null-object` | 1 | refactoring |
| 68 | `separate-query-from-modifier` | 1 | refactoring |
| 69 | `rename-method` | 1 | refactoring |
| 70 | `form-template-method` | 1 | refactoring |
| 71 | `domain-service` | 1 | architecture |
| 72 | `factory` | 1 | pattern |
| 73 | `specification` | 1 | pattern |
| 74 | `shared-kernel` | 1 | architecture |
| 75 | `generic-subdomain` | 1 | architecture |
| 76 | `intention-revealing-interface` | 1 | principle |
| 77 | `side-effect-free-function` | 1 | principle |
| 78 | `factory-method` | 1 | pattern |
| 79 | `prototype` | 1 | pattern |
| 80 | `singleton` | 1 | pattern |
| 81 | `facade` | 1 | pattern |
| 82 | `chain-of-responsibility` | 1 | pattern |
| 83 | `command` | 1 | pattern |
| 84 | `state` | 1 | pattern |
| 85 | `template-method` | 1 | pattern |
| 86 | `gof-principles` | 1 | principle |
| 87 | `sprout-method` | 1 | refactoring |
| 88 | `sprout-class` | 1 | refactoring |
| 89 | `wrap-method` | 1 | refactoring |
| 90 | `effect-analysis` | 1 | refactoring |
| 91 | `interception-point` | 1 | refactoring |
| 92 | `sensing-separation` | 1 | refactoring |
| 93 | `test-spy` | 1 | testing |
| 94 | `dummy-object` | 1 | testing |
| 95 | `behavior-verification` | 1 | testing |
| 96 | `custom-assertion` | 1 | testing |
| 97 | `delta-assertion` | 1 | testing |
| 98 | `guard-assertion` | 1 | testing |
| 99 | `database-sandbox` | 1 | testing |
| 100 | `pragmatic-programmer` | 1 | methodology |
| 101 | `knowledge-portfolio` | 1 | methodology |
| 102 | `tracer-bullets` | 1 | methodology |
| 103 | `design-by-contract` | 1 | principle |
| 104 | `programming-by-coincidence` | 1 | anti-pattern |
| 105 | `temporal-coupling` | 1 | anti-pattern |
| 106 | `transaction-script` | 1 | pattern |
| 107 | `table-module` | 1 | pattern |
| 108 | `table-data-gateway` | 1 | pattern |
| 109 | `active-record` | 1 | pattern |
| 110 | `identity-map` | 1 | pattern |
| 111 | `lazy-load` | 1 | pattern |
| 112 | `data-transfer-object` | 1 | pattern |
| 113 | `optimistic-offline-lock` | 1 | pattern |
| 114 | `canary-release` | 1 | methodology |
| 115 | `database-migrations` | 1 | pattern |
| 116 | `pipeline-as-code` | 1 | methodology |
| 117 | `code-complete` | 1 | methodology |
| 118 | `design-in-construction` | 1 | methodology |
| 119 | `defensive-programming` | 1 | principle |
| 120 | `code-reviews` | 1 | methodology |
| 121 | `tdd-money-example` | 1 | testing |
| 122 | `tdd-patterns` | 1 | testing |
| 123 | `tdd-xunit` | 1 | testing |
| 124 | `saga-pattern` | 1 | pattern |
| 125 | `cqrs-pattern` | 1 | pattern |
| 126 | `circuit-breaker` | 1 | pattern |
| 127 | `api-gateway` | 1 | pattern |
| 128 | `service-discovery` | 1 | pattern |

**Totale isole: 128** (53.1% dei nodi)
- Grado 0 (completamente isolate): 49
- Grado 1 (collegate a un solo nodo): 79


---

## Coesione per Categoria

| Categoria | Nodi | Link Interni | Link Esterni | Coesione |
|-----------|------|-------------|-------------|----------|
| anti-pattern | 9 | 1 | 9 | 10% |
| architecture | 34 | 18 | 19 | 49% |
| concept | 2 | 0 | 0 | 0% |
| methodology | 23 | 13 | 6 | 68% |
| pattern | 62 | 20 | 22 | 48% |
| performance | 2 | 0 | 1 | 0% |
| principle | 46 | 54 | 18 | 75% |
| refactoring | 33 | 9 | 20 | 31% |
| security | 1 | 0 | 2 | 0% |
| testing | 29 | 28 | 1 | 97% |

### Flussi inter-categoria principali

- **anti-pattern** -> 4->`refactoring`, 4->`principle`, 1->`concept`
- **architecture** -> 16->`principle`, 3->`pattern`
- **concept** -> (nessun link esterno)
- **methodology** -> 3->`principle`, 1->`architecture`, 1->`testing`
- **pattern** -> 11->`architecture`, 7->`principle`, 1->`security`
- **performance** -> 1->`principle`
- **principle** -> 7->`architecture`, 4->`anti-pattern`, 3->`security`
- **refactoring** -> 14->`principle`, 2->`pattern`, 2->`testing`
- **security** -> 1->`pattern`, 1->`principle`
- **testing** -> 1->`principle`


---

## Comunita Naturali (8)

Scoperte per similarita di link, ignorando le categorie esplicite.

### Comunita 1: Pattern Cluster
- **Dimensione**: 113 nodi | **Top**: `clean-code`, `bounded-context`, `test-double`
- **Membri**: `abstract-factory`, `active-record`, `adapter-pattern`, `anticorruption-layer`, `api-gateway`, `architecture-goal`, `bad-code`, `behavior-verification`, `blue-green-deployment`, `boundaries`, `bounded-context`, `boy-scout-rule`, `broken-windows-theory`, `canary-release`, `circuit-breaker` +98 altri

### Comunita 2: Architecture Cluster
- **Dimensione**: 19 nodi | **Top**: `single-responsibility-principle`, `aggregate`, `systems`
- **Membri**: `aggregate`, `classes`, `cohesion`, `concurrency`, `cross-cutting-concerns`, `data-abstraction`, `decorator`, `entity`, `extract-class`, `factory`, `god-object`, `immutability-architecture`, `orthogonality`, `policy-level`, `repository` +4 altri

### Comunita 3: Architecture Cluster
- **Dimensione**: 18 nodi | **Top**: `clean-architecture`, `dependency-rule`, `framework-details`
- **Membri**: `clean-architecture`, `database-details`, `database-gateway`, `dependency-inversion-principle`, `dependency-rule`, `domain-driven-design`, `entities`, `framework-details`, `humble-object-pattern`, `interface-adapters`, `model-driven-design`, `plugin-architecture`, `presenter-view`, `reversibility`, `screaming-architecture` +3 altri

### Comunita 4: Pattern Cluster
- **Dimensione**: 11 nodi | **Top**: `open-closed-principle`, `switch-polymorphism`, `strategy`
- **Membri**: `chain-of-responsibility`, `factory-pattern`, `form-template-method`, `interface-segregation-principle`, `liskov-substitution-principle`, `open-closed-principle`, `replace-conditional-with-polymorphism`, `state`, `strategy`, `switch-polymorphism`, `template-method`

### Comunita 5: Testing Cluster
- **Dimensione**: 10 nodi | **Top**: `unit-tests`, `tdd`, `ruthless-testing`
- **Membri**: `characterization-tests`, `clean-tests`, `commit-stage`, `fake-object`, `first-principles`, `four-phase-test`, `ruthless-testing`, `self-testing-code`, `tdd`, `unit-tests`

### Comunita 6: Refactoring Cluster
- **Dimensione**: 9 nodi | **Top**: `refactoring`, `legacy-code`, `legacy-change-algorithm`
- **Membri**: `code-smells`, `code-smells-fowler`, `legacy-change-algorithm`, `legacy-code`, `refactoring`, `rule-of-three`, `strangler-fig`, `technical-debt`, `two-hats`

### Comunita 7: Principle Cluster
- **Dimensione**: 8 nodi | **Top**: `naming`, `readability`, `comments`
- **Membri**: `comments`, `formatting`, `intention-revealing-interface`, `naming`, `one-level-of-abstraction`, `readability`, `rename-method`, `rename-variable`

### Comunita 8: Principle Cluster
- **Dimensione**: 4 nodi | **Top**: `small-functions`, `extract-method`, `spaghetti-code`
- **Membri**: `extract-method`, `function-arguments`, `small-functions`, `spaghetti-code`

---

## Mappa ASCII delle Comunita

```
  pattern            │ █████████████████████████████████████ 113 nodi  [clean-code]
  architecture       │ ██████  19 nodi  [single-responsibility-principle]
  architecture       │ ██████  18 nodi  [clean-architecture]
  pattern            │ ███  11 nodi  [open-closed-principle]
  testing            │ ███  10 nodi  [unit-tests]
  refactoring        │ ███   9 nodi  [refactoring]
  principle          │ ██   8 nodi  [naming]
  principle          │ █   4 nodi  [small-functions]

  Ponti inter-comunita:
  [clean-code] <-> [single-responsibility-principle]  (3 link)
  [clean-code] <-> [clean-architecture]  (2 link)
  [clean-code] <-> [open-closed-principle]  (3 link)
  [clean-code] <-> [unit-tests]  (2 link)
  [clean-code] <-> [refactoring]  (2 link)
  [single-responsibility-principle] <-> [clean-architecture]  (3 link)
  [unit-tests] <-> [refactoring]  (2 link)
```

---

## Hub per Categoria

**anti-pattern**: `bad-code`(2), `duplication`(2), `god-object`(2)
**architecture**: `bounded-context`(6), `aggregate`(5), `microservice-architecture`(5)
**concept**: `code-sense`(1), `technical-debt`(1)
**methodology**: `continuous-delivery`(4), `deployment-pipeline`(4), `configuration-management`(3)
**pattern**: `unit-of-work`(4), `dependency-injection`(3), `humble-object-pattern`(3)
**performance**: `concurrency`(2), `code-tuning`(0)
**principle**: `clean-code`(15), `single-responsibility-principle`(13), `clean-architecture`(12)
**refactoring**: `refactoring`(9), `extract-method`(3), `legacy-code`(3)
**security**: `error-handling`(4)
**testing**: `unit-tests`(6), `tdd`(5), `test-double`(5)


---

## Raccomandazioni

### Nodi da creare

- `hexagonal-architecture.md`
- `anti-corruption-layer.md`
- `layered-architecture.md`
- `domain-event.md`
- `subdomain.md`
- `clean-code-practices.md`
- `refactoring-patterns.md`

### Isole da arricchire (top 10 per urgenza)

- `partial-boundaries` (architecture): grado 0
- `inline-method` (refactoring): grado 0
- `replace-temp-with-query` (refactoring): grado 0
- `introduce-explaining-variable` (refactoring): grado 0
- `move-field` (refactoring): grado 0
- `replace-nested-conditional-with-guard-clauses` (refactoring): grado 0
- `replace-inheritance-with-delegation` (refactoring): grado 0
- `tease-apart-inheritance` (refactoring): grado 0
- `convert-procedural-design-to-objects` (refactoring): grado 0
- `replace-type-code-with-state-strategy` (refactoring): grado 0

### Categorie a bassa coesione (priorita di sviluppo)

- **concept**: coesione 0% (0 interni, 0 esterni)
- **security**: coesione 0% (0 interni, 2 esterni)
- **performance**: coesione 0% (0 interni, 1 esterni)
- **anti-pattern**: coesione 10% (1 interni, 9 esterni)
- **refactoring**: coesione 31% (9 interni, 20 esterni)
- **pattern**: coesione 48% (20 interni, 22 esterni)
- **architecture**: coesione 49% (18 interni, 19 esterni)

---
*Report generato da community-detection.py*
