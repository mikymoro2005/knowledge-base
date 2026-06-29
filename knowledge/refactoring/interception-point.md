---
dg-publish: true
graph-id: "interception-point"
category: "refactoring"
tags: [refactoring]
created: 2026-06-29
---

# Interception Point

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `interception-point`

---

## Descrizione

Place in code where you can detect effects of a change without invasive testing. Where to insert sensing variables. Usually just after change point, before effects propagate too far.

## Quando usarlo

See .md

## Quando NON usarlo

See .md

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
// Interception Point: punto dove convergono le dipendenze -> seam ideale
public class OrderProcessor {
    // Costruttore = Interception Point: qui intercetto TUTTE le dipendenze
    public OrderProcessor(PaymentGateway pg, EmailService es, InventorySystem inv) {
        this.paymentGateway = pg;  // seam per il testing
        this.emailService = es;    // seam per il testing
        this.inventory = inv;      // seam per il testing
    }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: dipendenze create nei metodi -> nessun seam per testare
public class OrderProcessor {
    public void process(Order o) {
        PaymentGateway pg = new PayPalGateway(); // creato qui -> impossibile mockare
        pg.charge(o.getTotal());
    }
}
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Working Effectively with Legacy Code (Feathers) |  | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
