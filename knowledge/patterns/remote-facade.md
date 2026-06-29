---
dg-publish: true
graph-id: "remote-facade"
category: "patterns"
tags: [patterns]
created: 2026-06-29
---

# Remote Facade

> **Categoria**: patterns
> **Priorità**: HIGH
> **ID Grafo**: `remote-facade`

---

## Descrizione

Coarse-grained facade over fine-grained objects for remote access. Reduces remote calls (expensive) by batching. DTO for data transfer. Session Facade in J2EE. Provides remote-friendly interface to domain.

## Quando usarlo

See .md

## Quando NON usarlo

See .md

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
@RestController
@RequestMapping("/api/orders")
public class OrderRemoteFacade {
    @GetMapping("/{id}/full")
    public OrderFullDTO getFullOrder(@PathVariable String id) {
        // Una sola chiamata remota carica TUTTO -> niente N+1 remoto
        Order order = orders.findById(id);
        Customer customer = customers.findById(order.getCustomerId());
        List<Product> items = products.findByIds(order.getProductIds());
        return OrderFullDTO.from(order, customer, items);
    }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: API "chatty" -> client deve fare N+1 chiamate remote
// Client side:
OrderDTO order = rest.getForObject("/api/orders/" + id, OrderDTO.class);      // chiamata 1
CustomerDTO c = rest.getForObject("/api/customers/" + order.getCid(), ...);    // chiamata 2
for (String pid : order.getProductIds())
    items.add(rest.getForObject("/api/products/" + pid, ProductDTO.class));     // chiamate N
// Latenza di rete moltiplicata per (2 + N) round-trip!
```


## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | Remote Facade isola la logica di comunicazione remota dietro un'interfaccia coarse-grained |
| [[facade|Facade]] | RELATED_TO | Remote Facade estende Facade per oggetti remoti, riducendo le chiamate di rete |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| PoEAA (Fowler) |  | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
