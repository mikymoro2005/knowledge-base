---
dg-publish: true
graph-id: "customer-supplier"
category: "architecture"
tags: [architecture]
created: 2026-06-29
---

# Customer/Supplier Teams

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `customer-supplier`

---

## Descrizione

Relationship between upstream (supplier) and downstream (customer) contexts. Supplier plans to meet customer needs. Customer participates in planning. Ch.14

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
 * Customer/Supplier: l'upstream (Supplier) pianifica con il downstream (Customer).
 * Il Supplier accetta di non rompere l'API senza preavviso.
 */
// Supplier team — API stabile con SLA
@RestController
@RequestMapping("/api/v2/orders")
public class OrderSupplierController {
    @GetMapping("/{id}")
    public OrderResponse getOrder(@PathVariable String id) {
        // Versione 2 — la v1 è ancora supportata per 6 mesi (SLA)
        return orderService.findById(id).toV2Response();
    }
}

// Customer team — consuma l'API con fiducia
@Service
public class FulfillmentService {
    private final OrderSupplierClient orderClient;  // supplier fidato

    public void fulfill(String orderId) {
        OrderResponse order = orderClient.getOrder(orderId);  // API stabile
        warehouse.pickAndPack(order.getLineItems());
    }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: Supplier cambia API senza coordinarsi col Customer
@RestController
public class UnstableOrderController {
    @GetMapping("/orders/{id}")
    public Object getOrder(@PathVariable String id) {
        // L'ultima volta ritornava JSON con campi diversi...
        // Il team Fulfillment è già in produzione col formato vecchio
        return Map.of("data", orderService.find(id));  // formato cambiato!
    }
}
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design | 4-15 | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
