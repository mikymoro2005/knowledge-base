---
dg-publish: true
graph-id: "entity"
category: "architecture"
tags: [architecture, domain-driven-design]
created: 2026-06-29
---

# Entity (DDD)

> **Categoria**: architecture
> **Priorita**: CRITICAL
> **ID Grafo**: `entity-ddd`

---

## Descrizione

An Entity is an object defined by its identity rather than its attributes. Identity runs through time and across different representations; two Entity objects with the same identity are considered the same thing even if their attributes differ. Entities have continuity and a lifecycle, and they are mutable — state changes but identity stays. They model real-world concepts that have a distinct thread of continuity, such as a Customer identified by a Social Security Number (SSN) who may change name and address yet remain the same person.

## Quando usarlo

- When an object must be distinguished by its identity, not its attributes
- When the object has a lifecycle that spans time and undergoes state changes
- When two objects with different attribute values must be considered the same thing
- When modeling real-world concepts that have intrinsic identity (people, accounts, orders, products)
- When an object needs to be tracked, stored, or referenced across different contexts or systems
- When you need to enforce uniqueness constraints on a domain concept

## Quando NON usarlo

- When the object describes a characteristic or property with no need for identity (use Value Object instead)
- When objects are interchangeable and equality by attributes is sufficient
- When identity would add unnecessary complexity to simple data carriers
- When the object is immutable and only represents a snapshot of state
- When performance considerations favor sharing immutable objects without identity tracking

## Vantaggi

- Preserves conceptual integrity by recognizing the same thing across time and state changes
- Enables reliable referencing between domain objects through identity, not memory address
- Supports lifecycle management (creation, persistence, archival, deletion) for domain concepts
- Allows the model to reflect real-world identity semantics accurately
- Enables transactional consistency through aggregate root identity
- Facilitates integration between bounded contexts via shared identity references

## Svantaggi

- Adds complexity compared to simple data objects or Value Objects
- Requires careful identity management (ID generation, equality semantics, hash codes)
- References between Entities can lead to deep object graphs and performance issues
- Identity management across distributed systems introduces additional challenges
- Overuse of Entities when Value Objects suffice bloats the model

## Regole

1. Every Entity MUST have a unique identifier that remains stable for its entire lifecycle
2. Equality MUST be based on identity only — two Entities with the same ID are equal regardless of attribute state
3. `equals()` and `hashCode()` MUST be implemented using the identity field(s), never mutable attributes
4. Entities MUST NOT be compared by attribute values for equality purposes
5. An Entity's identity MUST be assigned at creation and MUST NOT change during its lifecycle
6. Entity identity SHOULD be a Value Object, not a primitive (e.g., `CustomerId` instead of `Long`)

## Best Practices

- Implement `equals()` and `hashCode()` using only the identity field; never include mutable state
- Use a dedicated Identity Value Object (e.g., `OrderId`, `CustomerId`) instead of raw primitives
- Keep Entities focused on behavior and invariants; extract attributes that don't need identity into Value Objects
- Design Entities with behavior that protects invariants — avoid getter/setter-only Entities (anemic domain model)
- Prefer constructor-based creation that establishes identity upfront
- Document what constitutes identity for each Entity in the domain language

## Errori comuni

- Implementing `equals()` based on all fields rather than identity alone
- Using database-generated IDs before persistence, breaking identity before the object is saved
- Making Entities mutable through public setters without invariant protection
- Using primitives (Long, String, UUID) for identity instead of typed Identity Value Objects
- Creating Entities for concepts that are actually Value Objects (e.g., an Address that changes entirely should be replaced, not mutated)
- Comparing Entities by reference (==) rather than by identity (`equals()`)

## Esempi

### Buon esempio

```java
import java.util.Objects;

public class Customer {
    private final CustomerId customerId;
    private String name;
    private Email email;
    private Address shippingAddress;

    public Customer(CustomerId customerId, String name, Email email) {
        this.customerId = Objects.requireNonNull(customerId);
        this.name = Objects.requireNonNull(name);
        this.email = Objects.requireNonNull(email);
    }

    public CustomerId getCustomerId() {
        return customerId;
    }

    public void changeName(String newName) {
        if (newName == null || newName.isBlank()) {
            throw new IllegalArgumentException("Name must not be blank");
        }
        this.name = newName;
    }

    public void changeEmail(Email newEmail) {
        this.email = Objects.requireNonNull(newEmail);
    }

    // Equality based solely on identity
    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (o == null || getClass() != o.getClass()) return false;
        Customer customer = (Customer) o;
        return customerId.equals(customer.customerId);
    }

    @Override
    public int hashCode() {
        return customerId.hashCode();
    }
}

// Identity Value Object
public final class CustomerId {
    private final String ssn;

    public CustomerId(String ssn) {
        if (ssn == null || !ssn.matches("\\d{3}-\\d{2}-\\d{4}")) {
            throw new IllegalArgumentException("Invalid SSN format");
        }
        this.ssn = ssn;
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (o == null || getClass() != o.getClass()) return false;
        CustomerId that = (CustomerId) o;
        return ssn.equals(that.ssn);
    }

    @Override
    public int hashCode() {
        return ssn.hashCode();
    }
}
```

Spiegazione del motivo per cui e un buon esempio: Customer uses a typed `CustomerId` Value Object for identity, implements `equals()` and `hashCode()` based solely on identity, and encapsulates its behavior (name changes through `changeName()` with validation). The customer changes name and email but retains the same identity, correctly modeling the Entity pattern from DDD Chapter 5.

### Cattivo esempio

```java
public class Customer {
    private Long id;            // Primitive identity, set only after DB insert
    private String name;
    private String email;
    private String address;

    public Customer(String name, String email) {
        this.id = null;         // Identity unknown before persistence
        this.name = name;
        this.email = email;
    }

    // Getters and setters for everything — anemic domain model
    public void setId(Long id) { this.id = id; }
    public Long getId() { return id; }
    public void setName(String name) { this.name = name; }
    public String getName() { return name; }
    public void setEmail(String email) { this.email = email; }
    public String getEmail() { return email; }

    // FIXME: equals based on ALL fields, breaks when name changes
    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (o == null || getClass() != o.getClass()) return false;
        Customer customer = (Customer) o;
        return Objects.equals(id, customer.id)
            && Objects.equals(name, customer.name)
            && Objects.equals(email, customer.email);
    }

    @Override
    public int hashCode() {
        return Objects.hash(id, name, email);
    }
}
```

Spiegazione del motivo per cui e un cattivo esempio: Identity uses a primitive `Long` that is `null` before persistence, making the object untraceable before save. `equals()` and `hashCode()` include mutable fields (`name`, `email`), so changing a customer's name breaks hash-based collections. All fields have public setters, creating an anemic domain model with no behavior or invariant protection. This violates the core Entity contract from DDD Chapter 5.

## Checklist

- [ ] Identity is immutable and assigned at creation time
- [ ] `equals()` and `hashCode()` are based on identity only
- [ ] A dedicated Identity Value Object is used (not a raw primitive)
- [ ] Entity encapsulates behavior that guards invariants
- [ ] No public setters for core attributes — state changes occur through intention-revealing methods
- [ ] Entity correctly handles pre- and post-persistence identity consistency

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[value-object|Value Object]] | Complementare | Entities contain Value Objects; Entities have identity, Value Objects do not |
| [[aggregate-ddd|Aggregate (DDD)]] | Contiene | Entity is the building block for Aggregate Roots |
| [[domain-service|Domain Service]] | Collabora | Services orchestrate operations across multiple Entities |
| [[repository-ddd|Repository (DDD)]] | Persistenza | Repositories persist and reconstruct Entities |
| [[factory-ddd|Factory (DDD)]] | Creazione | Factories encapsulate complex Entity creation |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans, 2003) | 5 | 89-97 | Entities: identity over attributes, continuity through time |
| Domain-Driven Design (Evans, 2003) | 5 | 93 | Designing identity assignment strategies (user-provided, system-generated, etc.) |
| Domain-Driven Design (Evans, 2003) | 5 | 95-96 | Equality semantics for Entities vs Value Objects |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
