# Mappa Topologica — Knowledge Graph

> Generato: 2026-06-29
> Nodi: 241 | Archi: 268 | Categorie: 10

---

## A — Hub (grado ≥ 5)

22 nodi con 5 o più connessioni. Dominano la topologia: sono il 9.1% dei nodi ma concentrano gran parte del traffico.

| # | Nodo | Categoria | Deg | In | Out | Top 3 vicini |
|---|------|-----------|-----|----|-----|---------------|
| 1 | **clean-code** | principle | 15 | 5 | 10 | srp (15), clean-architecture (12), naming (11) |
| 2 | **single-responsibility-principle** | principle | 15 | 13 | 2 | clean-code (15), small-functions (10), entities (5) |
| 3 | **clean-architecture** | principle | 12 | 5 | 7 | clean-code (15), dependency-rule (6), entities (5) |
| 4 | **naming** | principle | 11 | 5 | 6 | clean-code (15), do-one-thing (6), readability (5) |
| 5 | **small-functions** | principle | 10 | 5 | 5 | srp (15), clean-code (15), do-one-thing (6) |
| 6 | **open-closed-principle** | principle | 9 | 8 | 1 | clean-code (15), switch-polymorphism (5), lsp (4) |
| 7 | **refactoring** | refactoring | 9 | 2 | 7 | clean-code (15), dry (6), boy-scout-rule (4) |
| 8 | **unit-tests** | testing | 7 | 5 | 2 | tdd (6), clean-tests (3), self-testing-code (2) |
| 9 | **do-one-thing** | principle | 6 | 4 | 2 | clean-code (15), naming (11), small-functions (10) |
| 10 | **dry** | principle | 6 | 4 | 2 | clean-code (15), refactoring (9), duplication (3) |
| 11 | **error-handling** | security | 6 | 4 | 2 | special-case-pattern (3), exceptions (2), defensive (1) |
| 12 | **tdd** | testing | 6 | 5 | 1 | clean-code (15), unit-tests (7), first-principles (2) |
| 13 | **dependency-rule** | principle | 6 | 5 | 1 | clean-architecture (12), dip (4), framework-details (4) |
| 14 | **bounded-context** | architecture | 6 | 4 | 2 | ubiquitous-language (3), boundaries (3), context-map (2) |
| 15 | **microservice-architecture** | architecture | 6 | 5 | 1 | strangler-fig (2), saga-pattern (1), api-gateway (1) |
| 16 | **readability** | principle | 5 | 5 | 0 | naming (11), small-functions (10), comments (4) |
| 17 | **command-query-separation** | principle | 5 | 4 | 1 | no-side-effects (3), separate-query (1), dry (6) |
| 18 | **switch-polymorphism** | principle | 5 | 3 | 2 | ocp (9), factory-pattern (3), replace-conditional (2) |
| 19 | **entities** | architecture | 5 | 3 | 2 | srp (15), clean-architecture (12), use-cases (4) |
| 20 | **polymorphism-power** | principle | 5 | 4 | 1 | dip (4), replace-conditional (3), plugin-arch (2) |
| 21 | **aggregate** | architecture | 5 | 2 | 3 | srp (15), entity (4), value-object (3) |
| 22 | **test-double** | testing | 5 | 0 | 5 | test-stub (2), mock-object (2), fake-object (2) |

**Osservazione**: I 6 hub dominanti sono tutti `principle` + `refactoring` + `testing`. `clean-code` e `srp` formano il nucleo centrale con grado 15 ciascuno. L'unico nodo `security` (error-handling) è un hub sorprendentemente connesso.

---

## B — Distribuzione per categoria

| Categoria | Nodi | Grado medio | Top nodo | Grado top |
|-----------|------|-------------|----------|-----------|
| **principle** | 46 | 3.9 | clean-code | 15 |
| **architecture** | 34 | 2.3 | bounded-context | 6 |
| **testing** | 29 | 2.2 | unit-tests | 7 |
| **security** | 1 | 6.0 | error-handling | 6 |
| **refactoring** | 33 | 1.5 | refactoring | 9 |
| **pattern** | 62 | 1.3 | unit-of-work | 4 |
| **methodology** | 23 | 1.4 | continuous-delivery | 4 |
| **anti-pattern** | 9 | 1.7 | duplication | 3 |
| **performance** | 2 | 1.5 | concurrency | 2 |
| **concept** | 2 | 1.0 | code-sense | 1 |

**Osservazione**: `principle` domina (grado medio 3.9, quasi doppio del secondo). `pattern` ha 62 nodi ma grado medio bassissimo (1.3): sono per lo più isole o spoke. `security` ha 1 solo nodo ma ben connesso (grado 6).

---

## C — Heatmap relazioni tra categorie

Matrice N×N: quante relazioni partono dalla categoria riga verso la categoria colonna.

| Cat ↓ / Cat → | anti | arch | conc | meth | patt | perf | prin | refa | secu | test |
|----------------|------|------|------|------|------|------|------|------|------|------|
| **anti-pattern** | 1 | 0 | 1 | 0 | 0 | 0 | 4 | 4 | 0 | 0 |
| **architecture** | 0 | 18 | 0 | 0 | 3 | 0 | 16 | 0 | 0 | 0 |
| **concept** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **methodology** | 0 | 1 | 0 | 13 | 1 | 0 | 3 | 0 | 0 | 1 |
| **pattern** | 0 | 11 | 0 | 1 | 20 | 0 | 7 | 1 | 1 | 1 |
| **performance** | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| **principle** | 4 | 7 | 0 | 0 | 2 | 1 | 54 | 0 | 3 | 1 |
| **refactoring** | 0 | 1 | 1 | 0 | 2 | 0 | 14 | 9 | 0 | 2 |
| **security** | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| **testing** | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 28 |

**Top 5 ponti tra categorie**:

| # | Categoria A ↔ Categoria B | Totale archi | A→B | B→A |
|---|---------------------------|-------------|-----|-----|
| 1 | architecture ↔ principle | 23 | 16 | 7 |
| 2 | architecture ↔ pattern | 14 | 3 | 11 |
| 3 | principle ↔ refactoring | 14 | 0 | 14 |
| 4 | pattern ↔ principle | 9 | 7 | 2 |
| 5 | anti-pattern ↔ principle | 8 | 4 | 4 |

**Osservazione**: Il ponte più trafficato è `architecture ↔ principle` (23 archi). `refactoring` ha 14 archi entranti da `principle` ma zero uscenti: i principi "ispirano" il refactoring, non viceversa. `pattern` riceve 11 archi da `architecture` (i pattern implementano decisioni architetturali).

---

## D — Grafo ASCII dei Top 8 Hub

```
┌─ principles ─────────────────────────────────────────────────────────────┐
│                                                                          │
│   clean-code (15) ◄═════════════════════════► single-responsibility (15) │
│        │  ▲                                         │                    │
│        │  ║                                         │                    │
│        │  ╚══════► clean-architecture (12) ◄────────┘                    │
│        │               │                                                 │
│        ▼               ▼                                                 │
│   naming (11)     small-functions (10)                                   │
│        │               │                                                 │
│        ▼               ▼                                                 │
│   readability (5)  do-one-thing (6)                                      │
│                                                                          │
│   open-closed-principle (9) ◄── switch-polymorphism                      │
│                                                                          │
└──────────────────────────────────────────────────────────────────────────┘

┌─ refactoring ─────────────────────┐  ┌─ testing ────────────────────────┐
│                                   │  │                                   │
│   refactoring (9)                 │  │   unit-tests (7)                  │
│        │                          │  │        │                          │
│        ├──→ dry (6)               │  │        ├──→ tdd (6)              │
│        ├──→ boy-scout-rule (4)    │  │        ├──→ clean-tests (3)      │
│        └──→ legacy-code (2)       │  │        └──→ self-testing-code    │
│                                   │  │                                   │
└───────────────────────────────────┘  └───────────────────────────────────┘

Legenda:
  ◄════►  relazione forte bidirezionale (SUPPORTS + IMPLEMENTS)
  ──→     relazione direzionale
  (N)     grado totale del nodo
```

---

## E — Isole e Spoke

### Isole (grado 0): 38 nodi

Nodi completamente scollegati dal resto del grafo. Nessuna relazione in entrata o uscita.

| Categoria | Count | Esempi |
|-----------|-------|--------|
| **pattern** | 14 | Builder, Flyweight, Interpreter, Iterator, Mediator, Memento, Visitor, Row Data Gateway, Page Controller, Template View, Class Table Inheritance, Concrete Table Inheritance, Pessimistic Offline Lock, POEAA Base |
| **refactoring** | 8 | Replace Temp with Query, Introduce Explaining Variable, Move Field, Replace Nested Conditional, Tease Apart Inheritance, Convert Procedural Design, Preserve Whole Object, Partial Boundaries |
| **architecture** | 5 | Customer/Supplier, Conformist, Separate Ways, Open Host Service, Published Language |
| **methodology** | 4 | Stone Soup, Rubber Duck Debugging, Software Quality, Construction Planning, Circles and Arrows |
| **principle** | 3 | Assertions (DDD), Conceptual Contours, Good-Enough Software |
| **testing** | 2 | Shared Fixture, Creation Method |
| **anti-pattern** | 1 | Evil Wizards |

**Raccomandazione**: Questi 38 nodi necessitano di essere collegati. Sono estratti dai libri ma mai integrati nel grafo. Priorità alta per: pattern GoF (8 isole), pattern PoEAA (6 isole), refactoring (8 isole).

### Spoke (grado 1): 80 nodi

Nodi con una sola connessione. Dipendono da un unico hub.

| Hub principale | Spoke collegati (esempi) |
|----------------|-------------------------|
| **clean-code** | bad-code, professionalism |
| **naming** | rename-variable, rename-method, intention-revealing-interface |
| **single-responsibility-principle** | policy-level, cross-cutting-concerns, concurrency |
| **open-closed-principle** | isp, lsp, strategy-pattern, chain-of-responsibility, template-method |
| **test-double** | test-spy, dummy-object, test-stub, mock-object, fake-object |
| **microservice-architecture** | saga-pattern, circuit-breaker, api-gateway, service-discovery, strangler-fig |
| **domain-model / entity / aggregate** | factory, specification, repository, domain-service |
| **refactoring / clean-code** | rule-of-three, two-hats, technical-debt |
| **deployment-pipeline** | commit-stage, continuous-integration, blue-green-deployment |
| **tdd-process** | tdd-money-example, tdd-patterns, tdd-xunit |

### Spoke (grado 2): 55 nodi

Nodi con due connessioni. Tipicamente formano catene lineari (`A → B → C`).

| Pattern comune | Esempi |
|----------------|--------|
| **Catena GoF** | abstract-factory ↔ factory-method ↔ factory-pattern |
| **Catena DDD** | core-domain ↔ bounded-context ↔ generic-subdomain |
| **Catena testing** | test-stub ↔ test-double ↔ mock-object |
| **Catena refactoring** | seam-model ↔ dependency-breaking ↔ legacy-change-algorithm |
| **Catena deploy** | blue-green-deployment ↔ zero-downtime-deployment ↔ canary-release |

---

## Riepilogo metriche

| Metrica | Valore |
|---------|--------|
| Nodi totali | 241 |
| Archi totali | 268 |
| Categorie | 10 |
| Grado medio (tutti i nodi) | 2.2 |
| Hub (grado ≥ 5) | 22 (9.1%) |
| Spoke (grado 2) | 55 (22.8%) |
| Foglie (grado 1) | 80 (33.2%) |
| Isole (grado 0) | 38 (15.8%) |
| Nodi connessi (grado ≥ 3) | 68 (28.2%) |
| Categoria dominante | principle (grado medio 3.9) |
| Top hub | clean-code + srp (grado 15) |
| Ponte più trafficato | architecture ↔ principle (23 archi) |
| Tipi di relazione | 11 (top: SUPPORTS 85, IMPLEMENTS 78) |

---

*Report generato da topology scan — 2026-06-29*
