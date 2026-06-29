---
dg-publish: true
graph-id: "preserve-whole-object"
category: "refactoring"
tags: [refactoring]
created: 2026-06-29
---

# Preserve Whole Object

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `preserve-whole-object`

---

## Descrizione

You take several values from an object and pass them as parameters. Instead, pass the whole object. Reduces parameter list, increases encapsulation. Ch.10

## Quando usarlo

See Markdown file.

## Quando NON usarlo

See Markdown file.

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
// DOPO: passa l'oggetto intero -> la firma non cambia se Customer cambia
public class ReportGenerator {
    public Report generate(Customer customer, List<Order> orders) {
        String name = customer.getName();
        String email = customer.getEmail();
        // Se Customer aggiunge un campo, generate() non cambia firma
    }
}
```

### ❌ Cattivo esempio

```java
// PRIMA: 7 parametri individuali -> fragile, illegibile
public Report generate(String name, String email, String phone,
                       String street, String city, String zip,
                       String orderId) {
    // Cambia Customer -> cambia firma -> cambiano TUTTI i chiamanti
}
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring | 1-12 | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
