---
dg-publish: true
graph-id: "shared-kernel"
category: "architecture"
tags: [architecture]
created: 2026-06-29
---

# Shared Kernel

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `shared-kernel`

---

## Descrizione

Two teams share a subset of the domain model. Both must agree on changes. Requires joint tests. Reduces duplication overhead but increases coordination cost. Ch.14

## Quando usarlo

See .md file.

## Quando NON usarlo

See .md file.

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
/**
 * Shared Kernel: un sottoinsieme del modello condiviso tra due BC.
 * Entrambi i team devono coordinarsi per modificarlo.
 */
// Nel package condiviso — visibile a entrambi i BC
// Coordinato da entrambi i team (Orders, Shipping)
public record Money(double amount, String currency) {
    public Money add(Money other) {
        if (!this.currency.equals(other.currency())) {
            throw new IllegalArgumentException("Currency mismatch");
        }
        return new Money(this.amount + other.amount, this.currency);
    }
}

public record Address(String street, String city, String zipCode, String country) {
    // Validazione condivisa: Orders e Shipping usano le stesse regole
}

// BC Orders
public class Order {
    private Money total;    // Shared Kernel
    private Address shippingAddress;  // Shared Kernel
}

// BC Shipping
public class Shipment {
    private Address destination;  // Shared Kernel — stesso tipo, stesse regole
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: Shared Kernel troppo grande — ogni modifica rompe entrambi i BC
// Shared Kernel che include logica di business
public class TaxCalculator {  // Condiviso tra Orders e Billing
    public double calculate(Order o) {
        // Cambiare le regole fiscali per Orders rompe Billing e viceversa!
        if (o.getType() == OrderType.B2B) return o.getTotal() * 0.22;
        else return o.getTotal() * 0.10;
    }
}
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design | 4-15 | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
