---
dg-publish: true
graph-id: "specification"
category: "pattern"
tags: [pattern, domain-driven-design]
created: 2026-06-29
---

# Specification

> **Categoria**: pattern
> **Priorita**: HIGH
> **ID Grafo**: `specification-pattern`

---

## Descrizione

A Specification is a Value Object that determines whether an object satisfies some criteria. It encodes business rules into reusable, combinable objects using a predicate-like interface. Specifications have three primary uses: validation (checking whether an object meets a condition), selection (filtering objects from a collection or query), and generation (creating a specification that can be converted into a query). Specifications are combinable through logical operations (AND, OR, NOT), enabling complex business rules to be assembled from simple parts. This pattern bridges domain logic and query logic using the same concepts.

## Quando usarlo

- When a business rule needs to be expressed as a standalone, reusable predicate
- When the same business rule is used in multiple contexts (validation in the domain, selection in a Repository)
- When complex business logic needs to be parameterized or configured dynamically
- When you want to encapsulate query criteria in the domain layer without revealing persistence logic
- When you need to combine multiple business rules with AND, OR, NOT logic
- When you want to keep domain logic from leaking into Repository implementations

## Quando NON usarlo

- For simple validation that can be expressed directly on the Entity or Value Object (e.g., `isValidEmail()`)
- For queries that are purely technical and have no business meaning (e.g., pagination, sorting)
- When the overhead of creating Specification classes outweighs the benefit of reuse
- When specifications are used only in one place and that single usage is trivial
- When combining many specifications leads to a tangled expression that is harder to understand than direct query code

## Vantaggi

- Encapsulates business rules in reusable, testable, domain-meaningful objects
- Separates the business rule from its implementation context (validation vs. query)
- Enables composition of complex rules from simple, isolated specifications
- Provides a single source of truth for a business rule used in different parts of the system
- Allows domain experts to define and understand the rules through the ubiquitous language
- Keeps Repository interfaces focused on retrieval rather than housing business logic in query methods

## Svantaggi

- Increases the number of classes in the domain model
- Can lead to performance concerns when translating domain specifications to optimized queries
- Complex boolean logic can be harder to debug than explicit query code
- Requires thoughtful naming to keep specifications meaningful
- Overuse can create a proliferation of tiny classes that are harder to navigate than a few well-named query methods
- ORM integration (translating specifications to criteria) adds implementation complexity

## Regole

1. A Specification MUST have an `isSatisfiedBy(T)` method that returns a boolean
2. Specifications MUST be Value Objects — they are immutable and defined by their criteria
3. Specifications MUST be combinable with AND, OR, NOT operations
4. The Specification interface SHOULD be defined in the domain layer
5. A Specification MUST express a domain concept, not a technical query detail
6. Specification names MUST use the ubiquitous language (e.g., `OverdueOrderSpecification`, not `WhereDateBeforeSpecification`)

## Best Practices

- Define a base `Specification<T>` interface with `isSatisfiedBy(T)`, `and()`, `or()`, `not()` methods
- Use abstract classes or default interface methods for composition operations
- Name specifications after business concepts: `OverdueOrderSpecification`, `CreditWorthyCustomerSpecification`, `PremiumProductSpecification`
- Implement `isSatisfiedBy()` for in-memory validation; extend with `toPredicate()` or `toQuery()` for persistence integration
- Keep each Specification focused on a single business rule
- Use Specifications as Repository method parameters to allow flexible query composition

## Errori comuni

- Creating generic Specifications that are just data holders (e.g., `FieldEqualsSpecification`) with no business meaning
- Putting technical query logic into Specifications instead of business rules
- Bypassing the Specification and writing the same business rule inline in multiple places
- Creating only an in-memory implementation without considering persistence integration
- Using Specifications for rules that never change (a simple method on the Entity may be simpler)
- Mixing multiple unrelated business rules into a single Specification

## Esempi

### Buon esempio

```java
// Base Specification interface
public interface Specification<T> {
    boolean isSatisfiedBy(T candidate);

    default Specification<T> and(Specification<T> other) {
        return candidate -> this.isSatisfiedBy(candidate) && other.isSatisfiedBy(candidate);
    }

    default Specification<T> or(Specification<T> other) {
        return candidate -> this.isSatisfiedBy(candidate) || other.isSatisfiedBy(candidate);
    }

    default Specification<T> not() {
        return candidate -> !this.isSatisfiedBy(candidate);
    }
}

// Domain Specification — business rule as a first-class object
public class OverdueOrderSpecification implements Specification<Order> {

    private final LocalDateTime referenceDateTime;

    public OverdueOrderSpecification() {
        this(LocalDateTime.now());
    }

    public OverdueOrderSpecification(LocalDateTime referenceDateTime) {
        this.referenceDateTime = Objects.requireNonNull(referenceDateTime);
    }

    @Override
    public boolean isSatisfiedBy(Order order) {
        return order.getExpectedDeliveryDate() != null
            && order.getExpectedDeliveryDate().isBefore(referenceDateTime)
            && order.getStatus() != OrderStatus.DELIVERED
            && order.getStatus() != OrderStatus.CANCELLED;
    }
}

// Another Specification
public class HighValueOrderSpecification implements Specification<Order> {

    private final Money threshold;

    public HighValueOrderSpecification(Money threshold) {
        this.threshold = Objects.requireNonNull(threshold);
    }

    @Override
    public boolean isSatisfiedBy(Order order) {
        return order.getTotal().compareTo(threshold) >= 0;
    }
}

// Usage: Validation
public class OrderProcessingService {
    public void processOrder(Order order) {
        Specification<Order> readyToShip = new OverdueOrderSpecification()
            .not()
            .and(new HighValueOrderSpecification(Money.of("100.00", "USD")).not());

        if (!readyToShip.isSatisfiedBy(order)) {
            throw new IllegalStateException("Order does not meet shipping criteria");
        }
        order.submit();
    }
}

// Usage: Selection (Repository integration)
public interface OrderRepository {
    List<Order> selectSatisfying(Specification<Order> specification);
}

public class JpaOrderRepository implements OrderRepository {
    @Override
    public List<Order> selectSatisfying(Specification<Order> specification) {
        // Convert specification to JPA Criteria API query
        var cb = entityManager.getCriteriaBuilder();
        var query = cb.createQuery(Order.class);
        var root = query.from(Order.class);
        query.where(toPredicate(specification, cb, root));
        return entityManager.createQuery(query).getResultList();
    }

    private Predicate toPredicate(Specification<Order> spec, CriteriaBuilder cb, Root<Order> root) {
        // Specification-to-JPA-predicate mapping
        if (spec instanceof OverdueOrderSpecification overdue) {
            return cb.and(
                cb.lessThan(root.get("expectedDeliveryDate"), overdue.getReferenceDateTime()),
                cb.notEqual(root.get("status"), OrderStatus.DELIVERED),
                cb.notEqual(root.get("status"), OrderStatus.CANCELLED)
            );
        }
        // ...
    }
}

// Usage: Finding overdue high-value orders
Specification<Order> overdue = new OverdueOrderSpecification();
Specification<Order> highValue = new HighValueOrderSpecification(Money.of("1000.00", "USD"));
List<Order> criticalOrders = orderRepository.selectSatisfying(overdue.and(highValue));
```

Spiegazione del motivo per cui e un buon esempio: `OverdueOrderSpecification` and `HighValueOrderSpecification` are named after domain concepts, implement `isSatisfiedBy()` for in-memory validation, and are composable using `and()`, `or()`, `not()`. They serve both validation (guard checks in `OrderProcessingService`) and selection (passed to `OrderRepository`). The Repository integration shows how specifications bridge domain logic and persistence queries. Following DDD Chapter 9.

### Cattivo esempio

```java
// Generic specification — no business meaning
public class WhereFieldEquals<T> implements Specification<T> {

    private final String fieldName;
    private final Object expectedValue;

    public WhereFieldEquals(String fieldName, Object expectedValue) {
        this.fieldName = fieldName;
        this.expectedValue = expectedValue;
    }

    @Override
    public boolean isSatisfiedBy(T candidate) {
        try {
            Field field = candidate.getClass().getDeclaredField(fieldName);
            field.setAccessible(true);
            Object actualValue = field.get(candidate);
            return Objects.equals(actualValue, expectedValue);
        } catch (Exception e) {
            return false;
        }
    }
}

// Usage — business logic scattered across calls
Specification<Order> spec = new WhereFieldEquals<>("status", OrderStatus.DELIVERED)
    .and(new WhereFieldEquals<>("total", BigDecimal.valueOf(500)));
```

Spiegazione del motivo per cui e un cattivo esempio: This generic Specification uses reflection and string-based field names, which offers no business meaning, is brittle to refactoring, has no type safety, and obscures the domain rule. Each call to `isSatisfiedBy()` uses reflection, causing poor performance. Compare with the good example where `OverdueOrderSpecification` explicitly expresses the business rule and can be understood by a domain expert. This does NOT follow DDD Chapter 9 guidance.

## Checklist

- [ ] Specification implements `isSatisfiedBy(T)` returning boolean
- [ ] Specification is a Value Object (immutable, defined by its criteria)
- [ ] Specification name expresses a domain concept, not a technical query
- [ ] Composition methods (and, or, not) are available
- [ ] Specification is used in at least two contexts (validation + selection) justifying its existence
- [ ] Business rule is NOT duplicated inline outside the Specification
- [ ] Repository integration exists or is planned for the Specification

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[value-object|Value Object]] | Estende | A Specification is itself a Value Object |
| [[repository-ddd|Repository (DDD)]] | Utilizza | Repositories can accept Specifications for selection queries |
| [[domain-service|Domain Service]] | Utilizza | Domain Services often compose and evaluate Specifications |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans, 2003) | 9 | 224-231 | Specification pattern: three uses (validation, selection, generation) |
| Domain-Driven Design (Evans, 2003) | 9 | 227 | Combining specifications with AND, OR, NOT |
| Domain-Driven Design (Evans, 2003) | 9 | 228-230 | Specifications and Repository integration |
| Domain-Driven Design (Evans, 2003) | 9 | 231 | Specification as Value Object |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
