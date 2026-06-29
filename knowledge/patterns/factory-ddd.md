---
dg-publish: true
graph-id: "factory"
category: "pattern"
tags: [pattern, domain-driven-design]
created: 2026-06-29
---

# Factory (DDD)

> **Categoria**: pattern
> **Priorita**: HIGH
> **ID Grafo**: `factory-ddd`

---

## Descrizione

A Factory encapsulates the complex creation logic of domain objects, particularly when constructors are insufficient. It is used to create whole Aggregates in a valid, consistent state, ensuring all invariants are satisfied before returning the object. A Factory does NOT reassign identity to existing objects (that is a Repository concern). It can exist as a standalone object (`OrderFactory`) or as a factory method on an existing Aggregate Root (`Order.createFrom()`). Factories are especially valuable when creating Aggregates with internal structure, complex composition rules, or multi-step initialization.

## Quando usarlo

- When object creation is complex (multiple steps, composition of many parts, dependency resolution)
- When creating Aggregates that require a valid initial state respecting all invariants
- When the constructor would need too many parameters or would expose implementation details
- When the creation process must abstract over different concrete types (polymorphic creation)
- When creation logic must be reused across multiple places in the codebase
- When the client should not know about the internals of the Aggregate being created

## Quando NON usarlo

- When a simple constructor suffices (the Factory would add unnecessary indirection)
- When creating simple Value Objects (use static factory methods or constructors on the Value Object itself)
- When the Factory would need access to infrastructure (databases, services) — use a Repository instead
- When the creation logic is just calling `new` with parameters from the client
- When the Factory introduces complex configuration or parameter objects that obscure what is being created

## Vantaggi

- Centralizes and encapsulates creation logic that would otherwise be scattered
- Ensures created objects are always in a valid state with all invariants satisfied
- Allows the client to use simple creation calls without knowing about internal composition
- Supports polymorphic creation (choosing concrete type based on parameters)
- Enables the domain model to use intention-revealing creation interfaces
- Reduces duplication of complicated instantiation code
- Makes it safe to create Aggregates that require multiple internal objects

## Svantaggi

- Adds an extra level of indirection beyond a simple constructor call
- Can become a God object if all creation logic is funneled into one Factory
- Risk of creating Factory methods that are too specific or too generic to be useful
- May obscure the valid parameter space if the Factory makes too many decisions on behalf of the client
- Can be overused for objects that are trivially instantiated

## Regole

1. A Factory MUST produce objects in a fully valid state with all invariants satisfied
2. A Factory MUST NOT reassign identity to an existing object (that is a Repository concern)
3. Factory operations MUST be atomic — either the complete object is successfully created or an error is raised
4. Factory parameter types SHOULD be domain types (Value Objects, not primitives) where possible
5. A Factory SHOULD be preferred over a constructor when creation involves composing multiple objects together
6. Factory names SHOULD be intention-revealing verbs in the ubiquitous language (e.g., `createOrder`, `quotePolicy`)

## Best Practices

- Prefer factory methods on the Aggregate Root itself for simple cases (e.g., `Order.createDraft(customerId)`)
- Use a separate Factory class for complex creation involving internal structure composition
- Name factory methods with domain terms: `createOrder()`, `openAccount()`, `scheduleAppointment()`
- Make the Factory return the Aggregate Root interface/class, never internal parts
- Consider using Builder pattern within the Factory for highly configurable objects
- Validate all inputs at the Factory boundary before beginning creation

## Errori comuni

- Using a Factory when a simple constructor or static factory method would suffice
- Allowing partially created objects to escape the Factory (returning null, throwing checked exceptions with partial state)
- Making the Factory create objects that reference infrastructure (repositories, services) — domain objects should be plain
- Creating a Factory that takes too many parameters (build a Parameter Object or use Builder)
- Confusing Factory with Repository — Factory creates new objects, Repository reconstitutes existing ones from persistence
- Writing Factory methods that accept and blindly pass primitives without domain validation

## Esempi

### Buon esempio

```java
import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.util.*;

public class OrderFactory {

    public Order createOrder(CustomerId customerId, Address shippingAddress) {
        Objects.requireNonNull(customerId, "customerId must not be null");
        Objects.requireNonNull(shippingAddress, "shippingAddress must not be null");

        OrderId orderId = OrderId.generate();  // Create new identity
        Order order = new Order(orderId, customerId, shippingAddress);

        // Register domain event for order creation
        order.registerEvent(new OrderCreatedEvent(orderId, customerId, LocalDateTime.now()));

        return order;  // Returned in valid state, ready for items
    }

    public Order createOrderWithItems(CustomerId customerId,
                                      Address shippingAddress,
                                      List<OrderLineItemRequest> itemRequests) {
        Order order = createOrder(customerId, shippingAddress);

        for (OrderLineItemRequest request : itemRequests) {
            order.addItem(
                request.getProductId(),
                request.getQuantity(),
                request.getUnitPrice()
            );
        }

        if (order.getLineItems().isEmpty()) {
            throw new IllegalArgumentException("Order must have at least one item");
        }

        return order;
    }
}

// Immutable request object for the Factory
public final class OrderLineItemRequest {
    private final ProductId productId;
    private final int quantity;
    private final Money unitPrice;

    public OrderLineItemRequest(ProductId productId, int quantity, Money unitPrice) {
        this.productId = Objects.requireNonNull(productId);
        if (quantity <= 0) throw new IllegalArgumentException("Quantity must be positive");
        this.quantity = quantity;
        this.unitPrice = Objects.requireNonNull(unitPrice);
    }

    public ProductId getProductId() { return productId; }
    public int getQuantity() { return quantity; }
    public Money getUnitPrice() { return unitPrice; }
}

// Usage
OrderFactory orderFactory = new OrderFactory();
List<OrderLineItemRequest> items = List.of(
    new OrderLineItemRequest(productId, 2, Money.of("29.99", "USD"))
);
Order order = orderFactory.createOrderWithItems(customerId, shippingAddress, items);
```

Spiegazione del motivo per cui e un buon esempio: `OrderFactory` encapsulates the creation logic for the `Order` Aggregate, generating a new identity (`OrderId.generate()`), validating inputs, and ensuring the created order is in a valid state. It provides two methods for different creation scenarios (with or without initial items). The parameter objects use domain types (`CustomerId`, `Address`, `ProductId`, `Money`), not primitives. The Factory follows DDD Chapter 6: it creates new objects (contrast with Repository which reconstitutes existing ones).

### Cattivo esempio

```java
public class OrderFactory {
    private JdbcTemplate jdbcTemplate;  // Infrastructure dependency — belongs in Repository, not Factory

    public Order createOrder(Long customerId, String shippingStreet, String shippingCity,
                             String shippingZip, String productCode, int qty, double price) {
        // Generates ID from database sequence — Factory should not touch persistence
        Long orderId = jdbcTemplate.queryForObject("SELECT nextval('order_seq')", Long.class);

        // Persists inside Factory — wrong, belongs in Repository
        jdbcTemplate.update("INSERT INTO orders (id, customer_id, status) VALUES (?, ?, 'PENDING')",
            orderId, customerId);

        // Returns object but also has side effects on the database
        Customer customer = jdbcTemplate.queryForObject(
            "SELECT * FROM customers WHERE id = ?", customerMapper, customerId
        );

        return new Order(orderId, customer, ...);
    }
}
```

Spiegazione del motivo per cui e un cattivo esempio: This "Factory" is doing Repository work — it accesses the database, generates IDs from a sequence, and persists objects. A Factory should only create new domain objects in memory with a valid state; persistence is the Repository's responsibility. It also uses primitives (`Long`, `String`, `double`) instead of domain Value Objects, breaking encapsulation. This confuses the separation between Factory (creation) and Repository (persistence) defined in DDD Chapter 6.

## Checklist

- [ ] Factory produces objects in a fully valid state (all invariants satisfied)
- [ ] Factory does NOT access infrastructure (database, services, file system)
- [ ] Factory creates new objects — it does NOT reconstitute existing ones from persistence
- [ ] Parameters use domain types (Value Objects) rather than raw primitives
- [ ] Factory has no side effects beyond object creation (no persistence, no network calls)
- [ ] Considered whether a simple constructor or static factory method would suffice
- [ ] Factory is located in the domain layer, not infrastructure

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[aggregate-ddd|Aggregate (DDD)]] | Crea | Factories create Aggregates in a valid initial state |
| [[repository-ddd|Repository (DDD)]] | Complementare | Factory creates new objects; Repository reconstitutes existing ones |
| [[entity-ddd|Entity (DDD)]] | Crea | Factories create Entities and assign identities |
| [[value-object|Value Object]] | Crea | Factories can compose Value Objects into complex structures |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans, 2003) | 6 | 137-143 | Factories: encapsulating complex creation, when constructors are not enough |
| Domain-Driven Design (Evans, 2003) | 6 | 138-139 | Factory vs constructor decision guide |
| Domain-Driven Design (Evans, 2003) | 6 | 140-141 | Designing factory interfaces, naming conventions |
| Domain-Driven Design (Evans, 2003) | 6 | 142 | Factory vs Repository — creation vs reconstitution |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
