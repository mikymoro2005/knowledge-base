---
dg-publish: true
graph-id: "interface-adapters"
category: "architecture"
tags: [architecture]
created: 2026-06-29
---

# Interface Adapters

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `interface-adapters`

---

## Descrizione

Adapters that convert data between use cases/entities format and external formats. Contains MVC (Presenters, Views, Controllers), database gateways, service listeners. Ch.22

## Quando usarlo

See detailed Markdown file.

## Quando NON usarlo

See detailed Markdown file.

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
/**
 * Interface Adapters layer (Clean Architecture).
 * Converte dati tra il formato esterno (HTTP, DB) e gli use case interni.
 */
// Adapter: traduce Input/Output per il Controller
@RestController
public class CreateOrderController {
    private final CreateOrderUseCase useCase;

    @PostMapping("/orders")
    public ResponseEntity<OrderResponse> create(@Valid @RequestBody CreateOrderRequest req) {
        // 1. Traduci input HTTP -> Input DTO use case
        CreateOrderInput input = new CreateOrderInput(
            req.customerId(), req.productId(), req.quantity()
        );
        // 2. Chiama use case (non sa nulla di HTTP)
        CreateOrderOutput output = useCase.execute(input);
        // 3. Traduci output use case -> risposta HTTP
        return ResponseEntity.status(201).body(OrderResponse.from(output));
    }
}

// Input DTO — confine tra HTTP e use case
public record CreateOrderInput(String customerId, String productId, int quantity) {}

// Use case — pura logica di business, nessuna dipendenza web
@UseCase
public class CreateOrderUseCase {
    private final OrderRepository orders;
    public CreateOrderOutput execute(CreateOrderInput input) {
        Order order = Order.create(input.customerId(), input.productId(), input.quantity());
        orders.save(order);
        return CreateOrderOutput.from(order);
    }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: Controller che contiene logica di business
@RestController
public class CreateOrderController {
    @Autowired private JdbcTemplate jdbc;  // NO! Dipendenza diretta dal DB

    @PostMapping("/orders")
    public ResponseEntity<?> create(@RequestBody Map<String, Object> body) {
        // Validazione, business logic, e SQL tutto nel controller
        String customerId = (String) body.get("customerId");
        int qty = Integer.parseInt(body.get("quantity").toString());
        // Direttamente SQL nel controller
        jdbc.update("INSERT INTO orders (customer_id, qty) VALUES (?, ?)", customerId, qty);
        return ResponseEntity.ok(Map.of("status", "ok"));
    }
}
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | Various | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
