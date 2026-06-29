---
dg-publish: true
graph-id: "anticorruption-layer"
category: "architecture"
tags: [architecture]
created: 2026-06-29
---

# Anticorruption Layer

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `anticorruption-layer`

---

## Descrizione

Isolation layer between two Bounded Contexts. Translates concepts bidirectionally. Prevents foreign model from leaking into your context. Uses Facade + Adapter. Ch.14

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
 * Anticorruption Layer (ACL) — isola il modello legacy dal modello moderno.
 * Il LegacyOrderDTO NON deve mai attraversare il confine del Bounded Context.
 */
public class LegacyOrderTranslator {
    private final LegacyApiClient legacyClient;

    public LegacyOrderTranslator(LegacyApiClient legacyClient) {
        this.legacyClient = legacyClient;
    }

    /**
     * Traduce il DTO legacy in un Order domain object.
     * L'ACL fa da muro: il dominio moderno non sa cosa sia LegacyOrderDTO.
     */
    public Order translateToDomain(String legacyOrderId) {
        LegacyOrderDTO dto = legacyClient.fetchOrder(legacyOrderId);
        return new Order(
            new OrderId(dto.getReference()),      // traduzione ID
            Money.of(dto.getAmount(), dto.getCurrency()),
            mapStatus(dto.getStatusCode()),        // traduzione enum
            mapLineItems(dto.getItems())           // traduzione collezione
        );
    }

    private OrderStatus mapStatus(String legacyCode) {
        return switch (legacyCode) {
            case "P" -> OrderStatus.PENDING;
            case "C" -> OrderStatus.CONFIRMED;
            case "X" -> OrderStatus.CANCELLED;
            default -> throw new TranslationException("Unknown status: " + legacyCode);
        };
    }

    private List<LineItem> mapLineItems(List<LegacyItemDTO> items) {
        return items.stream()
            .map(item -> new LineItem(item.getSku(), item.getQty()))
            .toList();
    }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: LegacyOrderDTO usato direttamente nel dominio moderno
// L'intero dominio è inquinato dal modello legacy
public class OrderService {
    public void processOrder(LegacyOrderDTO dto) {  // NO! Modello legacy nel dominio
        if (dto.getStatusCode().equals("P")) {       // NO! Magic string dal legacy
            // logica di business mischiata a traduzione
            String ref = dto.getReference();
            double amount = Double.parseDouble(dto.getAmount()); // NO! Parsing nel dominio
            // ...
        }
    }
}
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design | 4-15 | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
