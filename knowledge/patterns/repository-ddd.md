---
dg-publish: true
graph-id: "repository"
category: "pattern"
tags: [pattern, domain-driven-design]
created: 2026-06-29
---

# Repository (DDD)

> **Categoria**: pattern
> **Priorita**: CRITICAL
> **ID Grafo**: `repository-ddd`

---

## Descrizione

A Repository mediates between the domain model and data mapping, providing a collection-like interface for accessing Aggregate Roots. It encapsulates all persistence concerns, giving the client the illusion of an in-memory collection. The Repository reconstructs domain objects from persistent storage and shields the domain layer from underlying data access technology (SQL, ORM, NoSQL, file system). Only Aggregate Roots need direct access through Repositories. Clients query by criteria that express what they need in domain terms, not in database query language.

## Quando usarlo

- When providing access to Aggregate Roots that need retrieval from persistence
- When you want to decouple the domain model from infrastructure concerns
- When you need a simple, collection-like interface for adding, removing, and retrieving domain objects
- When you need to reconstruct complex Aggregate hierarchies from storage
- When you want to centralize query logic that is expressed in domain terms
- When you need to abstract over different storage backends or persistence strategies

## Quando NON usarlo

- For non-Root Entities or Value Objects that are always accessed through their Aggregate Root
- For read-only queries that do not require full object reconstruction (use a separate read model or query service)
- For reporting queries that aggregate across many Aggregates (use a dedicated reporting mechanism)
- When the domain is simple and a straightforward data access layer (e.g., Spring Data) is sufficient without abstraction
- When the Repository abstraction adds no value (only one storage backend and no foreseeable change)

## Vantaggi

- Provides a clean separation between domain and infrastructure layers
- Expresses object retrieval in domain terms (find by identity, find by business criteria)
- Shields domain code from persistence technology changes (SQL, ORM, NoSQL)
- Makes unit testing easier — domain code can be tested against in-memory Repository implementations
- Enforces that clients access Aggregates only through their Roots
- Reduces duplication of query logic across the codebase
- Provides a clear contract for how Aggregate Roots are stored and retrieved

## Svantaggi

- Adds abstraction that may be unnecessary for simple CRUD applications
- Can lead to complex query specifications when many retrieval criteria are needed
- Object-relational impedance mismatch can make Repository implementations complicated
- May hide performance concerns (lazy loading, N+1 queries, join optimization)
- Inconsistent use across the codebase (some Aggregates have Repositories, others don't)
- Transaction management can blur the boundaries between Repository and Unit of Work

## Regole

1. Repositories exist ONLY for Aggregate Roots — never for internal entities or Value Objects
2. The Repository interface MUST be defined in the domain layer; the implementation belongs in infrastructure
3. Repository interfaces MUST speak in domain terms (Entity types, Value Objects, domain-friendly query methods)
4. A Repository MUST return fully reconstructed domain objects — not data transfer objects or database rows
5. Clients MUST NOT be aware of the underlying persistence mechanism (no SQL, no ORM query objects in domain)
6. Each type of Aggregate Root SHOULD have exactly one Repository

## Best Practices

- Define the Repository interface in the domain package; implement it in the infrastructure package
- Name query methods in the ubiquitous language: `findById()`, `findByName()`, `findAllOverdue()`
- Return `Optional<T>` for single-result queries to make absence explicit
- Consider using Specification objects for complex query criteria instead of exploding query methods
- Keep Repository methods focused on Aggregate retrieval, not arbitrary query needs
- Use a Unit of Work pattern for managing transactions and change tracking if implementing ORM access
- Avoid exposing generic query methods like `findByCriteria(Map)` — use typed, domain-specific methods

## Errori comuni

- Creating Repositories for every Entity (not just Aggregate Roots)
- Exposing raw database query objects (JPQL, SQL, Criteria API) to the domain client
- Implementing Repositories that return partially constructed objects
- Making Repository methods that accept and return primitives instead of domain types
- Overloading the Repository with reporting or aggregation queries that span many Aggregates
- Allowing Repository implementation details (e.g., `@Transactional`, `@Query`) to leak into the domain interface

## Esempi

### Buon esempio

```java
// Domain layer — Repository interface
public interface OrderRepository {

    /**
     * Retrieves an Order by its identity.
     * Returns Optional.empty() if no Order with the given ID exists.
     */
    Optional<Order> findById(OrderId orderId);

    /**
     * Finds all Orders for a specific Customer.
     */
    List<Order> findByCustomerId(CustomerId customerId);

    /**
     * Finds all overdue Orders (beyond expected delivery date).
     */
    List<Order> findAllOverdue();

    /**
     * Persists a new Order or updates an existing one.
     */
    void save(Order order);

    /**
     * Removes an Order from the repository.
     */
    void delete(OrderId orderId);
}

// Infrastructure layer — JPA implementation
public class JpaOrderRepository implements OrderRepository {

    private final EntityManager entityManager;

    public JpaOrderRepository(EntityManager entityManager) {
        this.entityManager = entityManager;
    }

    @Override
    public Optional<Order> findById(OrderId orderId) {
        OrderJpaEntity entity = entityManager.find(OrderJpaEntity.class, orderId.getValue());
        return Optional.ofNullable(entity != null ? toDomain(entity) : null);
    }

    @Override
    public List<Order> findByCustomerId(CustomerId customerId) {
        List<OrderJpaEntity> entities = entityManager
            .createQuery("SELECT o FROM OrderJpaEntity o WHERE o.customerId = :cid", OrderJpaEntity.class)
            .setParameter("cid", customerId.getValue())
            .getResultList();
        return entities.stream().map(this::toDomain).toList();
    }

    @Override
    public List<Order> findAllOverdue() {
        List<OrderJpaEntity> entities = entityManager
            .createQuery("SELECT o FROM OrderJpaEntity o WHERE o.expectedDeliveryDate < :now " +
                         "AND o.status NOT IN ('DELIVERED', 'CANCELLED')", OrderJpaEntity.class)
            .setParameter("now", LocalDateTime.now())
            .getResultList();
        return entities.stream().map(this::toDomain).toList();
    }

    @Override
    public void save(Order order) {
        OrderJpaEntity entity = toJpaEntity(order);
        entityManager.merge(entity);
    }

    @Override
    public void delete(OrderId orderId) {
        OrderJpaEntity entity = entityManager.find(OrderJpaEntity.class, orderId.getValue());
        if (entity != null) {
            entityManager.remove(entity);
        }
    }

    private Order toDomain(OrderJpaEntity entity) { /* mapping logic */ return null; }
    private OrderJpaEntity toJpaEntity(Order order) { /* mapping logic */ return null; }
}

// In-memory implementation for unit testing
public class InMemoryOrderRepository implements OrderRepository {

    private final Map<OrderId, Order> store = new HashMap<>();

    @Override
    public Optional<Order> findById(OrderId orderId) {
        return Optional.ofNullable(store.get(orderId));
    }

    @Override
    public List<Order> findByCustomerId(CustomerId customerId) {
        return store.values().stream()
            .filter(o -> o.getCustomerId().equals(customerId))
            .toList();
    }

    @Override
    public List<Order> findAllOverdue() {
        // In-memory implementation logic
        return List.of();
    }

    @Override
    public void save(Order order) {
        store.put(order.getOrderId(), order);
    }

    @Override
    public void delete(OrderId orderId) {
        store.remove(orderId);
    }
}
```

Spiegazione del motivo per cui e un buon esempio: `OrderRepository` is defined in the domain layer with full domain types (`OrderId`, `CustomerId`, `Order`). It has two implementations: `JpaOrderRepository` (infrastructure, using JPA) and `InMemoryOrderRepository` (for testing). The domain client calls `findById(OrderId)` without knowing about SQL, JPA, or any persistence technology. The Repository only exists for the `Order` Aggregate Root, not for internal entities like `OrderLineItem`. This follows DDD Chapter 6 faithfully.

### Cattivo esempio

```java
// Infrastructure concern leaking into the domain interface
public interface OrderRepository {
    // Returns raw database row, not domain object
    Map<String, Object> findById(Long orderId);

    // Exposes SQL-like query to domain client
    List<Map<String, Object>> findByCriteria(String whereClause, Object... params);

    // Returns primitives instead of domain objects
    Long save(String customerName, String productCode, int quantity, double price);
}

// Implementation mixes everything
public class OrderRepositoryImpl implements OrderRepository {
    private final JdbcTemplate jdbc;

    @Override
    public Map<String, Object> findById(Long orderId) {
        // Domain client must deal with raw result set
        return jdbc.queryForMap("SELECT * FROM orders WHERE id = ?", orderId);
    }

    @Override
    public Long save(String customerName, String productCode, int quantity, double price) {
        // SQL injection risk — domain layer should not know SQL
        jdbc.update("INSERT INTO orders (customer_name, product_code, qty, price) VALUES (?, ?, ?, ?)",
            customerName, productCode, quantity, price);
        return jdbc.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
    }
}
```

Spiegazione del motivo per cui e un cattivo esempio: The Repository interface exposes primitives (`Long`, `String`, `double`) instead of domain types, returns raw `Map<String, Object>` instead of reconstructed domain objects, and the domain client must provide SQL fragments (`whereClause`). This completely violates the purpose of a Repository — it does NOT shield the domain from persistence concerns. The interface is coupled to a specific implementation approach (JDBC) and exposes data access details to the domain layer.

## Checklist

- [ ] Repository interface is defined in the domain layer, implementation in infrastructure
- [ ] Repository exists only for Aggregate Roots
- [ ] All method signatures use domain types, never primitives where domain types exist
- [ ] Methods return fully reconstructed Aggregate Roots (or `Optional`)
- [ ] No persistence technology details are exposed in the interface
- [ ] Client code is testable with an in-memory Repository implementation
- [ ] Query methods are named in domain-specific terms, not data-access terms

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[aggregate-ddd|Aggregate (DDD)]] | Persistenza | Repositories persist and reconstitute Aggregate Roots |
| [[entity-ddd|Entity (DDD)]] | Persistenza | Repositories manage lifecycle persistence of Entities |
| [[factory-ddd|Factory (DDD)]] | Complementare | Factory creates new objects; Repository reconstitutes existing ones |
| [[specification-pattern|Specification]] | Utilizza | Specifications can be passed to Repository methods for selection queries |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans, 2003) | 6 | 145-150 | Repositories: collection-like access to Aggregate Roots |
| Domain-Driven Design (Evans, 2003) | 6 | 147 | Repository interface design, domain vs infrastructure |
| Domain-Driven Design (Evans, 2003) | 6 | 149-150 | Implementing Repositories with object-relational mapping |
| Domain-Driven Design (Evans, 2003) | 6 | 148 | Repository vs DAO — Repository is a domain concept, DAO is infrastructure |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
