---
dg-publish: true
graph-id: "domain-service"
category: "architecture"
tags: [architecture, domain-driven-design]
created: 2026-06-29
---

# Domain Service (DDD)

> **Categoria**: architecture
> **Priorita**: HIGH
> **ID Grafo**: `domain-service`

---

## Descrizione

A Domain Service is a stateless operation that belongs to the domain model but does not naturally fit as a responsibility of an Entity or Value Object. It is named after an activity or verb in the ubiquitous language (e.g., `FundsTransferService.transfer()`, `RoutingService.route()`) and declares its interface in domain model terms. Domain Services encapsulate domain logic that involves multiple domain objects or external actors. As Evans states, "when a significant process or transformation in the domain is not a natural responsibility of an Entity or Value Object, add an operation to the model as a standalone interface declared as a Service."

## Quando usarlo

- When a domain operation involves multiple Entities or Value Objects and doesn't belong to any one of them
- When the operation requires coordination across multiple Aggregate Roots
- When the domain logic references external resources (payment gateways, shipping carriers, routing systems) but viewed through a domain lens
- When a calculation or transformation is defined by the domain but doesn't fit naturally as a method on an Entity
- When you want to highlight a domain activity as a first-class concept in the model

## Quando NON usarlo

- When the operation naturally belongs to an Entity or Value Object (prefer putting behavior on the object that owns the data)
- When a Service would become a procedural dumping ground for logic that should live in domain objects (service layer anti-pattern)
- When the Service has no domain significance and simply delegates to infrastructure
- When the Service introduces state that should belong to an Entity
- When overused, leading to an anemic domain model where all behavior lives in Services and domain objects are just data holders

## Vantaggi

- Makes explicit domain operations that would otherwise be hidden inside procedural code
- Allows domain logic to be named and modeled clearly in the ubiquitous language
- Keeps Entities focused on their own behavior while Services handle cross-cutting operations
- Supports dependency injection and testability through stateless, interface-based design
- Enables the domain model to reference external services through domain-appropriate abstractions
- Clarifies transaction boundaries and aggregate coordination

## Svantaggi

- Risk of creating an anemic domain model if Services are overused
- Can hide domain behavior that better belongs on an Entity or Value Object
- Statelessness means all state must be passed as parameters, which can lead to many parameters
- Easy to confuse with application services (which orchestrate use cases, not domain logic)
- If not careful, domain logic leaks into the application layer and vice versa

## Regole

1. Domain Services MUST be stateless — their behavior depends only on the parameters passed in
2. The Service interface MUST be expressed in terms of the domain model (Entity types, Value Object types)
3. Domain Services MUST NOT hold references to data access objects (repositories, DAOs) — those belong in Application Services
4. The Service name MUST be a verb or activity from the ubiquitous language
5. Domain Services MUST NOT become a catch-all for all business logic — prefer Entity/Value Object behavior first
6. A Domain Service SHOULD have a single clear responsibility (domain operation)

## Best Practices

- Name Services after domain activities: `FundsTransferService`, `PricingService`, `RoutingService`, `InventoryAllocationService`
- Define a clear interface and hide implementation details behind it
- Use Domain Services sparingly — prefer Entity methods for operations that clearly belong to one Entity
- Inject Domain Services into Application Services, not the other way around
- Keep the interface isolated from infrastructure concerns (no framework annotations, no serialization specifics)
- Write unit tests for Domain Service logic against domain objects, not against infrastructure mocks
- When a Service operation is purely computational and has no side effects, consider making it a static method

## Errori comuni

- Putting all business logic into Services and creating anemic domain models (Entity = data, Service = logic)
- Making Domain Services stateful (storing data in instance fields between operations)
- Mixing domain logic with infrastructure concerns (SQL, HTTP, serialization) in the same Service
- Naming Services after technical patterns instead of domain activities (e.g., `OrderManager` instead of `OrderFulfillmentService`)
- Creating Services for operations that are naturally single-Entity methods (e.g., `CustomerService.changeEmail()` instead of `Customer.changeEmail()`)
- Letting Application Services call Domain Services directly without transaction management

## Esempi

### Buon esempio

```java
// Domain Service interface — declared in the domain model
public interface FundsTransferService {

    /**
     * Transfers funds between two accounts.
     * Operates within a single consistency boundary.
     *
     * @param sourceAccountId      the source Account identity
     * @param destinationAccountId the destination Account identity
     * @param amount               the amount to transfer
     * @return the Transaction resulting from the transfer
     * @throws InsufficientFundsException if source lacks sufficient balance
     * @throws CurrencyMismatchException  if accounts have different currencies
     */
    Transaction transfer(AccountId sourceAccountId,
                         AccountId destinationAccountId,
                         Money amount)
            throws InsufficientFundsException, CurrencyMismatchException;
}

// Domain Service implementation — still in domain model
public class StandardFundsTransferService implements FundsTransferService {

    private final AccountRepository accountRepository;
    private final LedgerService ledgerService;
    private final CurrencyConversionService currencyConversionService;

    public StandardFundsTransferService(AccountRepository accountRepository,
                                        LedgerService ledgerService,
                                        CurrencyConversionService currencyConversionService) {
        this.accountRepository = Objects.requireNonNull(accountRepository);
        this.ledgerService = Objects.requireNonNull(ledgerService);
        this.currencyConversionService = Objects.requireNonNull(currencyConversionService);
    }

    @Override
    public Transaction transfer(AccountId sourceAccountId,
                                AccountId destinationAccountId,
                                Money amount)
            throws InsufficientFundsException, CurrencyMismatchException {

        Account source = accountRepository.findById(sourceAccountId)
                .orElseThrow(() -> new AccountNotFoundException(sourceAccountId));
        Account destination = accountRepository.findById(destinationAccountId)
                .orElseThrow(() -> new AccountNotFoundException(destinationAccountId));

        // Determine transfer amount in destination currency if needed
        Money convertedAmount = amount;
        if (!source.getCurrency().equals(destination.getCurrency())) {
            convertedAmount = currencyConversionService.convert(amount, destination.getCurrency());
        }

        // Delegate to Aggregate behavior
        source.withdraw(amount);
        destination.deposit(convertedAmount);

        // Record transaction
        Transaction transaction = new Transaction(sourceAccountId, destinationAccountId, amount, convertedAmount);

        ledgerService.record(transaction);

        accountRepository.save(source);
        accountRepository.save(destination);

        return transaction;
    }
}

// Another example: simple computational domain service
public interface PricingService {
    Money calculatePrice(Order order, DiscountPolicy discountPolicy);
    Money calculateShipping(Order order, ShippingMethod method);
    Money calculateTotal(Order order, DiscountPolicy discountPolicy, ShippingMethod method);
}
```

Spiegazione del motivo per cui e un buon esempio: `FundsTransferService` coordinates a domain operation (transferring funds) that involves multiple Aggregates (two Accounts, a Ledger) — no single Account owns this logic. It is stateless (all dependencies are injected), its interface is expressed in domain terms (`AccountId`, `Money`, `Transaction`), and it delegates mutation to the Entities (`source.withdraw()`, `destination.deposit()`) rather than manipulating data directly. The Service is named after the domain activity, follows DDD Chapter 5.

### Cattivo esempio

```java
// Application logic masquerading as a domain service
public class OrderService {  // Name is too generic — "Manager" or "Helper" style

    private JdbcTemplate jdbcTemplate;  // Infrastructure dependency in "domain" service

    public void createOrder(String customerId, String productId, int quantity) {
        // Raw SQL in a domain service
        String sql = "INSERT INTO orders (customer_id, product_id, quantity, status) VALUES (?, ?, ?, 'PENDING')";
        jdbcTemplate.update(sql, customerId, productId, quantity);

        // Infrastructure code — email sending
        sendConfirmationEmail(customerId);
    }

    // Anemic — no domain behavior, just data manipulation
    public void updateOrderStatus(Long orderId, String status) {
        if ("APPROVED".equals(status)) {
            // Business logic directly coupled to SQL
            jdbcTemplate.update("UPDATE orders SET status = ? WHERE id = ?", status, orderId);
        }
    }

    private void sendConfirmationEmail(String customerId) {
        // HTTP call to email service from domain service
    }
}
```

Spiegazione del motivo per cui e un cattivo esempio: `OrderService` mixes SQL, HTTP calls, and business logic in one class. It operates directly on the database instead of working through domain objects. The "business logic" is anemic — there is no `Order` Entity, no `CustomerId` Value Object, just primitives and SQL. This is an application service leaking infrastructure concerns and violating the separation between domain logic and persistence. DDD Chapter 5 explicitly warns against this style.

## Checklist

- [ ] Service is stateless (no mutable fields beyond injected dependencies)
- [ ] Interface and implementation are separated (interface lives in domain)
- [ ] Parameters and return types are domain objects (Entities, Value Objects), not primitives where domain-meaningful types exist
- [ ] Service name is a verb or activity in the ubiquitous language
- [ ] No infrastructure concerns (SQL, HTTP, serialization annotations) exist in the domain Service
- [ ] The operation truly belongs as a Service and was not extractable to an Entity or Value Object
- [ ] Dependencies are injected via constructor

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[entity-ddd|Entity (DDD)]] | Collabora | Domain Services operate on Entities as part of cross-Entity workflows |
| [[aggregate-ddd|Aggregate (DDD)]] | Coordina | Domain Services coordinate operations across Aggregate boundaries |
| [[value-object|Value Object]] | Utilizza | Domain Services use Value Objects for parameters and return types |
| [[repository-ddd|Repository (DDD)]] | Accede | Domain Services access Aggregates through Repository interfaces |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans, 2003) | 5 | 104-107 | Services: stateless operations that belong to the domain model |
| Domain-Driven Design (Evans, 2003) | 5 | 106 | Service naming and interface design |
| Domain-Driven Design (Evans, 2003) | 5 | 107-108 | Choosing between Service and Entity method |
| Domain-Driven Design (Evans, 2003) | 4 | 78-80 | Distinguishing Domain Services from Application Services |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
