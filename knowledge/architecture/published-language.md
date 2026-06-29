---
dg-publish: true
graph-id: "published-language"
category: "architecture"
tags: [architecture]
created: 2026-06-29
---

# Published Language

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `published-language`

---

## Descrizione

Well-documented shared language for integration between Bounded Contexts. XML schema, JSON API, etc. Enables independent evolution on both sides. Ch.14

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
 * Published Language: schema condiviso e documentato come linguaggio comune
 * tra più Bounded Context. XML Schema, JSON Schema, Protobuf, Avro.
 */
// Definizione in JSON Schema (published-language.json)
// {
//   "$schema": "https://json-schema.org/draft/2020-12/schema",
//   "title": "OrderPlaced",
//   "type": "object",
//   "properties": {
//     "orderId": { "type": "string", "format": "uuid" },
//     "customerId": { "type": "string" },
//     "total": { "$ref": "#/definitions/Money" }
//   }
// }

// Publishing side — emette eventi nel linguaggio pubblicato
public class OrderEventPublisher {
    public void publishOrderPlaced(Order order) {
        OrderPlacedEvent event = new OrderPlacedEvent(
            order.getId().toString(),
            order.getCustomerId(),
            order.getTotal().toPublishedLanguage()  // Money -> schema condiviso
        );
        eventBus.publish("orders", event);  // JSON validato contro lo schema
    }
}

// Consuming side (altro BC) — consuma eventi nel linguaggio pubblicato
public class ShippingEventConsumer {
    @EventHandler
    public void onOrderPlaced(OrderPlacedEvent event) {
        // Il DTO è generato dallo schema condiviso, mai disallineato
        shipmentService.createShipment(event.getOrderId(), event.getCustomerId());
    }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: rappresentazione ad-hoc senza schema condiviso
public class BrokenEventPublisher {
    public void publish(Order order) {
        // JSON costruito a mano, schema sconosciuto ai consumer
        String json = "{ \"oid\": \"" + order.getId() + "\", \"cust\": ... }";
        kafka.send(json);  // Nessuno sa cosa c'è dentro, rotto alla prima modifica
    }
}
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design | 4-15 | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
