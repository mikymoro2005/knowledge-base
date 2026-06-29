---
dg-publish: true
graph-id: "model-driven-design"
category: "principle"
tags: [principle, domain-driven-design]
created: 2026-06-29
---

# Model-Driven Design

> **Categoria**: principle
> **Priorita**: CRITICAL
> **ID Grafo**: `model-driven-design`

---

## Descrizione

Model-Driven Design is the principle that the domain model and the software implementation must be intimately linked. The code mirrors the concepts, relationships, and rules of the model without a separate translation step. There is no separate analysis model — a single model serves analysis, design, and code. If elements of the model cannot be expressed directly in code, the model is wrong and must be refined. Developers must be Hands-On Modelers: the same people who write code do the modeling, not separate analysts who hand off artifacts. The code IS the model expressed in a programming language.

## Quando usarlo

- When building complex domain logic that cannot be adequately expressed through code lacking model concepts
- When the team faces translation loss between analysis artifacts and implementation
- When the gap between the mental model of domain experts and the code leads to misunderstandings and defects
- When designing systems with rich business rules that require ongoing alignment with domain experts
- When the pure object-oriented design of the domain model is a primary architectural concern
- When the team includes both developers and domain experts collaborating on the model

## Quando NON usarlo

- For simple CRUD applications where the database schema is a sufficient model
- When the team does not have access to domain experts for iterative model refinement
- When using frameworks that impose their own paradigm incompatible with model-driven approaches
- When the application primarily integrates existing systems with minimal new domain logic
- When the development team lacks the modeling skills or domain knowledge to maintain a model-driven approach
- When the overhead of maintaining a model-based codebase outweighs the benefits for simple domains

## Vantaggi

- Eliminates the translation gap between model and implementation — model changes are code changes
- Improves maintainability because the code directly expresses domain concepts, not technical artifacts
- Enables domain experts to review and validate the code as an expression of the model
- Reduces bugs caused by misunderstandings when translating from model to code
- Keeps the model honest — if it cannot be implemented, it must be revised
- Creates a single source of truth that is the code itself, not documents that fall out of sync
- Supports iterative refinement — the model and code evolve together through refactoring

## Svantaggi

- Requires deep collaboration between domain experts and developers (Costly for teams without access to domain experts)
- Demands skilled developers who understand both modeling and implementation
- Can be overkill for simple domains where a data-driven approach suffices
- Model changes require code changes and vice versa — no separation of concerns
- The code may become harder to understand for non-developers who could read a separate model document
- Requires discipline to keep the model pure and not let technical concerns bleed into the domain

## Regole

1. The code MUST directly express the model — every domain concept in the model must have a corresponding code element
2. There MUST NOT be a gap between the model and the implementation — they are the same thing at different levels of abstraction
3. Developers MUST be Hands-On Modelers — the developers who write code participate in modeling sessions
4. If an element of the model cannot be expressed in code, the model MUST be refined or replaced
5. Refactoring the code IS refactoring the model — there is no distinction
6. The ubiquitous language used in code MUST be the same language used by domain experts in conversation

## Best Practices

- Use the Ubiquitous Language as class names, method names, and variable names — let domain experts read the code
- Use packages/modules to reflect bounded contexts and subdomains in the model
- Refactor aggressively when the model proves awkward to implement — the model needs improvement
- Pair developers with domain experts during modeling sessions to ensure the code reflects the model
- Write code that reads like a narrative of the domain, not a sequence of technical operations
- Use unit tests to document and verify model behavior — tests are executable specifications of the model
- Keep infrastructure concerns out of the domain model (use dependency inversion)

## Errori comuni

- Creating a separate "analysis model" that is documented but never directly reflected in code
- Having analysts model the domain and hand off artifacts to developers who reimplement in a different paradigm
- Allowing technical concerns (database, serialization, framework annotations) to distort the domain model
- Writing code that uses generic technical names (HashMap, ArrayList, String) instead of domain types
- Assuming a database schema IS the domain model (schema normalization does not equal domain modeling)
- Making developers who are not involved in modeling decisions, then expecting the code to match the model

## Esempi

### Buon esempio

```java
// The model and code are one — domain concepts are explicit types
package com.company.domainshipping;

// Ubiquitous language: Route, Voyage, HandlingEvent, CarrierMovement
// These names match what domain experts use in conversation

/**
 * A Route describes a path from origin to destination
 * composed of CarrierMovements.
 */
public class Route {
    private final List<CarrierMovement> carrierMovements;
    private final Location origin;
    private final Location destination;

    public Route(List<CarrierMovement> carrierMovements,
                 Location origin, Location destination) {
        this.carrierMovements = List.copyOf(carrierMovements);
        this.origin = origin;
        this.destination = destination;
    }

    public Duration getEstimatedDuration() {
        return carrierMovements.stream()
            .map(CarrierMovement::getDuration)
            .reduce(Duration.ZERO, Duration::plus);
    }

    public boolean isInternational() {
        return !origin.getCountry().equals(destination.getCountry());
    }

    public List<CarrierMovement> getCarrierMovements() {
        return carrierMovements;
    }
}

/**
 * A CarrierMovement is a leg of a journey between two locations.
 * Part of the Ubiquitous Language for shipping.
 */
public class CarrierMovement {
    private final Location from;
    private final Location to;
    private final LocalDateTime departureTime;
    private final LocalDateTime arrivalTime;

    public CarrierMovement(Location from, Location to,
                           LocalDateTime departureTime, LocalDateTime arrivalTime) {
        this.from = from;
        this.to = to;
        this.departureTime = departureTime;
        this.arrivalTime = arrivalTime;
    }

    public Duration getDuration() {
        return Duration.between(departureTime, arrivalTime);
    }

    public Location getFrom() { return from; }
    public Location getTo() { return to; }
}

/**
 * A HandlingEvent records what happened to a Cargo at a specific
 * Location and time — something domain experts talk about.
 */
public class HandlingEvent {
    public enum Type { LOAD, UNLOAD, RECEIVE, CLAIM, CUSTOMS }

    private final Cargo cargo;
    private final Type type;
    private final Location location;
    private final LocalDateTime completionTime;

    public HandlingEvent(Cargo cargo, Type type, Location location,
                         LocalDateTime completionTime) {
        this.cargo = cargo;
        this.type = type;
        this.location = location;
        this.completionTime = completionTime;
    }

    // The code reads like the domain
    public boolean isExpected() {
        return cargo.getItinerary().getCarrierMovements().stream()
            .anyMatch(cm -> cm.getFrom().equals(location)
                         && type == Type.LOAD);
    }
}

// Usage reads like domain language
Route route = new Route(carrierMovements, HONG_KONG, NEW_YORK);
HandlingEvent event = new HandlingEvent(cargo, HandlingEvent.Type.LOAD,
                                        HONG_KONG, LocalDateTime.now());
boolean expected = event.isExpected();
```

Spiegazione del motivo per cui e un buon esempio: Every domain concept (`Route`, `CarrierMovement`, `HandlingEvent`, `Location`, `Cargo`) has a corresponding code type. The code uses the Ubiquitous Language from the shipping domain — a domain expert can read this and understand it. There is no separate "analysis model" that is later translated; the code IS the model. Method names like `isExpected()` and `isInternational()` express domain rules directly. This follows the Model-Driven Design principle from DDD Chapter 3.

### Cattivo esempio

```java
// Analysis model exists as a separate document — code does not reflect it
// The analyst created a UML model with "Route" and "Leg" but the code uses:

public class DataManager {
    // Code is driven by database schema, not domain model
    private Map<Long, Map<String, Object>> routeTable = new HashMap<>();
    private Map<Long, Map<String, Object>> legTable = new HashMap<>();

    public Long insertRoute(String originCode, String destCode) {
        Long id = sequence++;
        Map<String, Object> row = new HashMap<>();
        row.put("origin", originCode);
        row.put("dest", destCode);
        row.put("status", "PENDING");
        routeTable.put(id, row);
        return id;
    }

    // Methods named by database operations, not domain concepts
    public List<Map<String, Object>> queryByOrigin(String originCode) {
        return routeTable.values().stream()
            .filter(r -> originCode.equals(r.get("origin")))
            .toList();
    }

    // Duration calculated by raw timestamp math scattered across callers
    // No Route, CarrierMovement, Location domain types
}
```

Spiegazione del motivo per cui e un cattivo esempio: The model (Route, Leg, CarrierMovement) exists only in a separate analysis document. The code uses generic data structures (`Map<String, Object>`), primitives, and database-centric naming. There is no domain language in the code — domain experts cannot read it. The code is driven by persistence concerns rather than model concepts. This violates Model-Driven Design completely: there is a wide gap between the model and the implementation, and different people (analyst vs developer) maintain each side. From DDD Chapter 3.

## Checklist

- [ ] All domain concepts in the model have corresponding code elements (classes, interfaces, enums)
- [ ] Code uses the same Ubiquitous Language as domain experts
- [ ] No separate analysis model exists outside the code
- [ ] Developers participate in modeling sessions (Hands-On Modelers)
- [ ] Infrastructure concerns (database, serialization, framework) are separated from the domain model
- [ ] The model can be expressed directly in code without translation layers
- [ ] Refactoring the code is treated as refactoring the model

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[entity-ddd|Entity (DDD)]] | Implementa | Entities are building blocks of the model-driven implementation |
| [[value-object|Value Object]] | Implementa | Value Objects are building blocks of the model-driven implementation |
| [[domain-service|Domain Service]] | Implementa | Services model domain operations not fitting Entity or Value Object |
| [[aggregate-ddd|Aggregate (DDD)]] | Implementa | Aggregates define model consistency boundaries |
| [[factory-ddd|Factory (DDD)]] | Implementa | Factories encapsulate model creation |
| [[repository-ddd|Repository (DDD)]] | Implementa | Repositories mediate between model and persistence |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans, 2003) | 3 | 43-46 | Model-Driven Design: linking model and implementation |
| Domain-Driven Design (Evans, 2003) | 3 | 47-48 | No separate analysis model — one model for design and code |
| Domain-Driven Design (Evans, 2003) | 3 | 49-50 | Hands-On Modelers: developers do modeling |
| Domain-Driven Design (Evans, 2003) | 3 | 50-52 | Refactoring IS model refinement |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
