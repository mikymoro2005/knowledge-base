---
dg-publish: true
graph-id: "replace-type-code-with-state-strategy"
category: "refactoring"
tags: [refactoring]
created: 2026-06-29
---

# Replace Type Code With State/Strategy

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `replace-type-code-with-state-strategy`

---

## Descrizione

You have a type code that affects behavior. Replace with a state object (if behavior changes at runtime) or strategy object (if one-off). State/Strategy pattern. Ch.8

## Quando usarlo

See Markdown file.

## Quando NON usarlo

See Markdown file.

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
// DOPO: State pattern -> ogni stato e una classe
public class Order {
    private OrderState state = new PendingState();
    public void next() { state = state.next(); }
}

public interface OrderState { OrderState next(); }
public class PendingState implements OrderState {
    public OrderState next() { return new ConfirmedState(); }
}
public class ConfirmedState implements OrderState {
    public OrderState next() { return new ShippedState(); }
}
```

### ❌ Cattivo esempio

```java
// PRIMA: type code con if/else a cascata
public class Order {
    private String status; // "PENDING", "CONFIRMED", "SHIPPED"
    public void next() {
        if ("PENDING".equals(status)) status = "CONFIRMED";
        else if ("CONFIRMED".equals(status)) status = "SHIPPED";
        else throw new IllegalStateException();
    }
    // Nuovo stato = modifica TUTTI i metodi con if/else!
}
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring | 1-12 | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
