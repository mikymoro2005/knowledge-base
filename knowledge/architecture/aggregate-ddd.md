---
---

# Aggregate (DDD)

> **Categoria**: architecture
> **Priorita**: CRITICAL
> **ID Grafo**: `aggregate-ddd`

---

## Descrizione

An Aggregate is a cluster of associated objects that are treated as a unit for the purpose of data changes. Each Aggregate has a Root Entity with global identity; internal objects within the Aggregate have only local identity and cannot be referenced directly from outside. External objects can only reference the Aggregate Root, never its internals. The Aggregate defines a consistency boundary — all invariants must be enforced within the Aggregate on every transaction. Deleting the Root deletes everything within the Aggregate. Aggregates should be kept small for performance and clarity.

## Quando usarlo

- When modeling a cluster of domain objects that must remain internally consistent
- When defining transactional boundaries — what must change atomically
- When enforcing invariants that span multiple domain objects
- When designing system-to-system integration — Aggregates define the unit of data exchange
- When deciding what can be referenced by external objects — only Roots are reachable
- When implementing repositories — only Aggregate Roots have repositories

## Quando NON usarlo

- When an object has no internal structure or dependent objects (a single Entity or Value Object suffices)
- When you would create an Aggregate that encompasses unrelated objects held together for convenience
- When the Aggregate becomes a monolith that holds many entities that could be independent
- When performance constraints demand lazy loading or breaking consistency boundaries
- When objects within the Aggregate are legitimately referenced by external objects (they should be separate Aggregates or their own Roots)

## Vantaggi

- Defines clear transactional boundaries — each transaction modifies exactly one Aggregate
- Enforces consistency and invariants within a well-defined scope
- Reduces the complexity of object relationships by limiting external references to Roots only
- Makes the domain model easier to reason about by clarifying ownership and lifecycle
- Aligns with event sourcing and CQRS patterns (one stream per Aggregate)
- Enables clear repository boundaries (one repository per Aggregate Root)
- Improves scalability by reducing lock contention across Aggregate boundaries

## Svantaggi

- Can be difficult to determine the right Aggregate boundaries (too large causes performance issues, too small causes consistency issues)
- Smaller Aggregates mean more eventual consistency across boundaries, complicating business logic
- Enforcing invariants that span multiple Aggregates requires eventual consistency and Saga patterns
- Overly large Aggregates create contention points under concurrent access
- The internal structure is hidden, which can make queries more complex (need to traverse through Root)

## Regole

1. The Aggregate Root is the ONLY object that external objects can reference — no direct references to internal parts
2. Internal objects have LOCAL identity only — their identity is meaningful only within the Aggregate
3. Deleting the Aggregate Root deletes ALL contained objects within the Aggregate
4. Each transaction MUST modify exactly ONE Aggregate — never two in the same transaction
5. Invariants MUST be enforced within the Aggregate boundary on every change
6. Keep Aggregates as SMALL as possible while still protecting business invariants

## Best Practices

- Reference other Aggregates by their Root's identity (ID) only, not by object reference
- Design Aggregates around true consistency requirements, not convenience
- Use domain events for communicating state changes between Aggregates (eventual consistency)
- Start with small Aggregates and expand only when a valid consistency requirement exists
- Avoid passing internal Aggregate objects outside for manipulation — client must go through Root
- Use factories to create Aggregates in a consistent initial state

## Errori comuni

- Creating Aggregates that are too large (monolithic) to protect invariants that should be eventually consistent
- Exposing internal objects directly from the Aggregate Root (breaking encapsulation)
- Holding direct object references to internal parts of another Aggregate
- Modifying multiple Aggregates in a single database transaction
- Making every Entity an Aggregate Root (creating fragmentation without transaction boundaries)
- Using the database to enforce Aggregate consistency instead of domain logic

## Esempi

### Buon esempio

```java
import java.math.BigDecimal;
import java.util.*;

// Aggregate Root
public class Order {
    private final OrderId orderId;
    private final CustomerId customerId;
    private final List<OrderLineItem> lineItems;
    private final Address shippingAddress;
    private OrderStatus status;

    public Order(OrderId orderId, CustomerId customerId, Address shippingAddress) {
        this.orderId = Objects.requireNonNull(orderId);
        this.customerId = Objects.requireNonNull(customerId);
        this.shippingAddress = Objects.requireNonNull(shippingAddress);
        this.lineItems = new ArrayList<>();
        this.status = OrderStatus.PENDING;
    }

    // Root exposes behavior, not internal structure
    public void addItem(ProductId productId, int quantity, Money unitPrice) {
        if (status != OrderStatus.PENDING) {
            throw new IllegalStateException("Cannot modify an order that is " + status);
        }
        this.lineItems.add(new OrderLineItem(productId, quantity, unitPrice));
    }

    public void removeItem(ProductId productId) {
        if (status != OrderStatus.PENDING) {
            throw new IllegalStateException("Cannot modify an order that is " + status);
        }
        this.lineItems.removeIf(item -> item.getProductId().equals(productId));
    }

    public Money getTotal() {
        Money total = Money.of(BigDecimal.ZERO, "USD");
        for (OrderLineItem item : lineItems) {
            total = total.add(item.getSubtotal());
        }
        return total;
    }

    public void submit() {
        if (lineItems.isEmpty()) {
            throw new IllegalStateException("Cannot submit an order with no items");
        }
        this.status = OrderStatus.SUBMITTED;
        // Register domain event
        this.registerEvent(new OrderSubmittedEvent(this.orderId, this.customerId, getTotal()));
    }

    // External objects get read-only copies, never direct references
    public List<OrderLineItem> getLineItems() {
        return Collections.unmodifiableList(lineItems);
    }

    // Reference to other Aggregate by ID only
    public CustomerId getCustomerId() {
        return customerId;
    }

    public OrderId getOrderId() {
        return orderId;
    }

    // Domain event registration
    private final List<DomainEvent> events = new ArrayList<>();
    private void registerEvent(DomainEvent event) { events.add(event); }
    public List<DomainEvent> getEvents() { return List.copyOf(events); }
}

// Internal Entity — only locally identifiable within the Order
public class OrderLineItem {
    private final ProductId productId;
    private final int quantity;
    private final Money unitPrice;

    OrderLineItem(ProductId productId, int quantity, Money unitPrice) {
        if (quantity <= 0) throw new IllegalArgumentException("Quantity must be positive");
        this.productId = Objects.requireNonNull(productId);
        this.quantity = quantity;
        this.unitPrice = Objects.requireNonNull(unitPrice);
    }

    Money getSubtotal() {
        return unitPrice.multiply(BigDecimal.valueOf(quantity));
    }

    public ProductId getProductId() { return productId; }
    public int getQuantity() { return quantity; }
    public Money getUnitPrice() { return unitPrice; }
}

// External reference: Customer holds OrderId, not Order object
public class Customer {
    private final CustomerId customerId;
    private final Set<OrderId> orderIds = new HashSet<>();

    public void placeOrder(OrderId orderId) {
        this.orderIds.add(orderId);
    }

    public Set<OrderId> getOrderIds() {
        return Collections.unmodifiableSet(orderIds);
    }
}
```

Spiegazione del motivo per cui e un buon esempio: `Order` is the Aggregate Root with global identity (`OrderId`). `OrderLineItem` is internal — it has no global identity and is referenced only by the `Order`. External objects (`Customer`) reference the Order by `OrderId` only, never holding a direct object reference. The Root enforces invariants (no modifications after submission, no empty submissions). The internal list is returned as unmodifiable. This follows DDD Chapter 6 Aggregate guidelines.

### Cattivo esempio

```java
// External class directly manipulates internal Aggregate parts
public class OrderModificationService {

    public void applyDiscount(Order order, BigDecimal discountPercent) {
        // Breaking encapsulation — directly accessing internal objects
        for (OrderLineItem item : order.getLineItems()) {  // Assuming getter returns mutable list
            Money oldPrice = item.getUnitPrice();
            BigDecimal discountedAmount = oldPrice.getAmount().multiply(
                BigDecimal.ONE.subtract(discountPercent.divide(BigDecimal.valueOf(100)))
            );
            item.setUnitPrice(Money.of(discountedAmount, "USD"));  // Direct mutation of internal entity
        }
    }

    public void deleteOrder(Order order) {
        // Modifying two Aggregates — violates single-Aggregate rule
        order.setStatus("DELETED");
        order.getCustomer().removeOrder(order);  // Cross-Aggregate reference
    }
}
```

Spiegazione del motivo per cui e un cattivo esempio: The service directly modifies `OrderLineItem` inside the `Order` Aggregate by accessing the mutable list and calling `setUnitPrice()` on the internal entity. It also holds a direct object reference to `Customer` from `Order` and modifies both Aggregates (`Order` and `Customer`) in one operation. This violates encapsulation of the Aggregate boundary and the one-Aggregate-per-transaction rule from DDD Chapter 6.

## Checklist

- [ ] Aggregate Root has global identity; internal objects have only local identity
- [ ] External objects reference the Aggregate only through its Root identity
- [ ] Invariants are enforced within the Aggregate on every transaction
- [ ] Internal objects are never exposed directly for mutation (defensive copies or immutable views)
- [ ] Each transaction modifies exactly one Aggregate instance
- [ ] The Aggregate is as small as possible while protecting required invariants
- [ ] Cross-Aggregate communication uses IDs and domain events, not object references

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[entity-ddd|Entity (DDD)]] | Contiene | The Aggregate Root is an Entity; internal parts can be Entities or Value Objects |
| [[value-object|Value Object]] | Contiene | Value Objects are commonly used inside Aggregates |
| [[repository-ddd|Repository (DDD)]] | Persistenza | Repositories exist only for Aggregate Roots |
| [[factory-ddd|Factory (DDD)]] | Creazione | Factories create Aggregates, ensuring a valid initial state |
| [[domain-service|Domain Service]] | Coordina | Services coordinate operations that span multiple Aggregates |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans, 2003) | 6 | 125-131 | Aggregates: cluster, root, boundary, identity scoping |
| Domain-Driven Design (Evans, 2003) | 6 | 128 | Rules for Aggregate design and transactional consistency |
| Domain-Driven Design (Evans, 2003) | 6 | 129-130 | Size and granularity considerations |
| Domain-Driven Design (Evans, 2003) | 6 | 132-133 | Invariants enforcement within the Aggregate boundary |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
