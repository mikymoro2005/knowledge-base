---
dg-publish: true
graph-id: "move-field"
category: "refactoring"
tags: [refactoring]
created: 2026-06-29
---

# Move Field

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `move-field`

---

## Descrizione

Move a field to another class when it is used more by that other class than its owning class. Ch.7

## Quando usarlo

See Markdown file.

## Quando NON usarlo

See Markdown file.

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
// DOPO: phoneNumber in Customer, dove appartiene
public class Order {
    private Long id;
    private Customer customer; // riferimento all'oggetto giusto
    private BigDecimal total;
}

public class Customer {
    private String name;
    private String phone; // Ora il telefono e con gli altri campi Customer
    public void sendSmsNotification(String msg) { SmsService.send(phone, msg); }
}
```

### ❌ Cattivo esempio

```java
// PRIMA: customerPhone in Order -> ogni operazione sul telefono passa da Order
public class Order {
    private Long id;
    private String customerPhone; // Perche il telefono e in Order?!
    private BigDecimal total;
}
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring | 1-12 | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
