---
dg-publish: true
graph-id: "value-object"
category: "architecture"
tags: [architecture, domain-driven-design]
created: 2026-06-29
---

# Value Object (DDD)

> **Categoria**: architecture
> **Priorita**: HIGH
> **ID Grafo**: `value-object`

---

## Descrizione

A Value Object is an object that describes a characteristic or attribute of the domain with no conceptual identity. Two Value Objects are equal when all their attributes are equal, not because they have a unique identifier. Value Objects are immutable or are managed as if immutable; they can be freely shared and replaced rather than modified. They wrap primitives to give them domain meaning (e.g., replacing `int orderId` with an `OrderId` type). Typical examples include Money (amount + currency), DateRange, Color, and Address when modeled without identity.

## Quando usarlo

- When an object is defined entirely by its attributes and has no need for a unique identity
- When objects are interchangeable — any two instances with the same attribute values are equivalent
- When modeling quantitative or descriptive concepts (Money, Weight, DateRange, Color)
- When wrapping primitives to give them domain meaning and type safety (PhoneNumber, Email, OrderId)
- When sharing objects safely without concern for identity mutation
- When you want side-effect-free behavior that can be freely composed and reused

## Quando NON usarlo

- When the object needs a distinct identity that persists across state changes (use Entity instead)
- When the object has a lifecycle that must be tracked (created, stored, referenced)
- When mutation is a natural part of the domain concept and replacement would be awkward
- When the concept is an Entity pretending to be a Value Object (e.g., a Currency that has regulatory attributes that change over time)
- When performance constraints require mutating existing instances instead of creating new ones

## Vantaggi

- Eliminates primitive obsession by wrapping primitives in domain-meaningful types
- Enables type-safe domain operations (e.g., `Money.add(Money)`, `Email.validate()`)
- Immutability makes Value Objects inherently thread-safe and shareable
- Equality by attributes simplifies comparison logic
- Reduces complexity by removing identity management from concepts that don't need it
- Supports side-effect-free functions that are easier to test and reason about
- Can be freely passed by value without defensive copies

## Svantaggi

- Creating new instances for every change can cause memory overhead in hot paths
- Requires disciplined adherence to immutability (no exposed setters, defensive copying in getters)
- May be overkill for simple wrappers that could use primitives with constrained types
- Serialization frameworks often require special handling for immutable objects
- Can proliferate many small classes if overused for every primitive

## Regole

1. Value Objects MUST be immutable — state is set at construction and never changes
2. Equality MUST be based on all significant attributes, not on identity or memory reference
3. `equals()` and `hashCode()` MUST be implemented using all value fields
4. Value Objects MUST NOT have a persistent identity or a lifecycle separate from the objects that contain them
5. Operations on Value Objects MUST return new instances, never mutate existing ones
6. Value Objects SHOULD be `final` classes (in Java) to prevent subclassing and mutation

## Best Practices

- Make Value Objects `final` to prevent inheritance and accidental identity semantics
- Implement `equals()`, `hashCode()`, and `toString()` consistently based on all fields
- Provide factory methods or static constructors for validation-heavy Value Objects
- Keep Value Objects small and focused on a single concept (e.g., `Money` for amount + currency, not Money + tax + discount)
- Use Value Objects for method parameters and return types to make contracts explicit
- Consider implementing `Comparable` for ordered Value Objects
- Defensively copy when accepting or returning mutable objects in constructors and getters

## Errori comuni

- Making Value Objects mutable or exposing public setters
- Implementing `equals()` based on object reference (default Object behavior) for Value Objects
- Creating Value Objects that reference Entities (introduces unintended coupling and identity concerns)
- Using primitives or Strings to represent domain values that have constraints (e.g., `String email` instead of `Email`)
- Passing null for Value Object parameters instead of using a Null Object or Optional
- Assuming two Value Objects with the same values are different because they are different instances

## Esempi

### Buon esempio

```java
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.Currency;
import java.util.Objects;

public final class Money {
    private final BigDecimal amount;
    private final Currency currency;

    private Money(BigDecimal amount, Currency currency) {
        this.amount = Objects.requireNonNull(amount)
                .setScale(currency.getDefaultFractionDigits(), RoundingMode.HALF_EVEN);
        this.currency = Objects.requireNonNull(currency);
    }

    // Static factory method with validation
    public static Money of(BigDecimal amount, Currency currency) {
        if (amount.compareTo(BigDecimal.ZERO) < 0) {
            throw new IllegalArgumentException("Amount must not be negative");
        }
        return new Money(amount, currency);
    }

    public static Money of(String amount, String currencyCode) {
        return new Money(new BigDecimal(amount), Currency.getInstance(currencyCode));
    }

    // Operations return NEW instances
    public Money add(Money other) {
        if (!this.currency.equals(other.currency)) {
            throw new IllegalArgumentException("Currency mismatch: " + currency + " vs " + other.currency);
        }
        return new Money(this.amount.add(other.amount), this.currency);
    }

    public Money multiply(BigDecimal multiplier) {
        return new Money(this.amount.multiply(multiplier), this.currency);
    }

    public BigDecimal getAmount() {
        return amount;
    }

    public Currency getCurrency() {
        return currency;
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (o == null || getClass() != o.getClass()) return false;
        Money money = (Money) o;
        return amount.equals(money.amount) && currency.equals(money.currency);
    }

    @Override
    public int hashCode() {
        return Objects.hash(amount, currency);
    }

    @Override
    public String toString() {
        return currency.getSymbol() + " " + amount;
    }
}

// Another example: primitive wrapping
public final class Email {
    private final String value;

    private Email(String value) {
        if (value == null || !value.matches("^[A-Za-z0-9+_.-]+@[A-Za-z0-9.-]+$")) {
            throw new IllegalArgumentException("Invalid email: " + value);
        }
        this.value = value;
    }

    public static Email of(String value) {
        return new Email(value);
    }

    public String getValue() { return value; }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (o == null || getClass() != o.getClass()) return false;
        Email email = (Email) o;
        return value.equals(email.value);
    }

    @Override
    public int hashCode() {
        return value.hashCode();
    }

    @Override
    public String toString() {
        return value;
    }
}
```

Spiegazione del motivo per cui e un buon esempio: `Money` is immutable, final, and defines equality based on `amount` and `currency`. Operations like `add()` and `multiply()` return new instances. Validation is done at construction time through named factory methods. The class correctly enforces currency-scale consistency and prevents cross-currency arithmetic errors. The `Email` Value Object wraps a primitive String with validation, giving type safety to the domain concept. Both follow DDD Chapter 5 guidelines for Value Objects.

### Cattivo esempio

```java
public class Money {
    private BigDecimal amount;      // Mutable, unprotected
    private String currency;        // String instead of Currency type

    public Money(BigDecimal amount, String currency) {
        this.amount = amount;
        this.currency = currency;
    }

    // Mutates instead of returning new instance
    public void add(Money other) {
        this.amount = this.amount.add(other.amount);
    }

    // Getters exposing mutable internals
    public BigDecimal getAmount() {
        return amount;
    }

    public void setAmount(BigDecimal amount) {
        this.amount = amount;
    }

    // No equals/hashCode — relies on reference identity
    // Money instances with same values are NOT equal
}
```

Spiegazione del motivo per cui e un cattivo esempio: `Money` is mutable (public setters, `add()` mutates state), uses `String` for currency instead of `Currency` or a typed wrapper, lacks `equals()`/`hashCode()` so two instances with the same amount and currency are NOT equal, and exposes mutable `BigDecimal` references. This violates every rule of the Value Object pattern from DDD Chapter 5 — it is a bug-prone data holder, not a Value Object.

## Checklist

- [ ] Class is declared `final` (prevents subclassing identity issues)
- [ ] All fields are `final` and set only in the constructor
- [ ] No public setters or mutating methods
- [ ] `equals()` and `hashCode()` are implemented using all value fields
- [ ] All mutable field types are defensively copied in constructors and getters
- [ ] Validation is performed at construction time
- [ ] Factory methods are preferred over public constructors for complex validation

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[entity-ddd|Entity (DDD)]] | Complementare | Entities have identity; Value Objects do not — they are often composed into Entities |
| [[aggregate-ddd|Aggregate (DDD)]] | Contenuto | Value Objects are used extensively within Aggregates for attributes |
| [[specification-pattern|Specification]] | Estende | A Specification is itself a Value Object |
| [[factory-ddd|Factory (DDD)]] | Creazione | Factories can create complex Value Objects |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans, 2003) | 5 | 97-101 | Value Objects: immutability, sharing, equality by attributes, no identity |
| Domain-Driven Design (Evans, 2003) | 5 | 100 | Primitive obsession — wrapping primitives as Value Objects |
| Domain-Driven Design (Evans, 2003) | 5 | 101-102 | Examples: Money, DateRange, Address as Value Objects |
| Domain-Driven Design (Evans, 2003) | 5 | 103 | Choosing between Entity and Value Object |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
