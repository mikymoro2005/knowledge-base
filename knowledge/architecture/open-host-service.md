---
dg-publish: true
graph-id: "open-host-service"
category: "architecture"
tags: [architecture]
created: 2026-06-29
---

# Open Host Service

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `open-host-service`

---

## Descrizione

Protocol/API giving access to a subsystem as a set of Services. Public, versioned. Decouples implementation from integration. Ch.14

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
 * Open Host Service: esponi un'API pubblica ben documentata per tutti i下游 context.
 * Invece di N integrazioni punto-punto, un unico servizio host per tutti.
 */
@RestController
@RequestMapping("/api/public/v1")
public class ProductCatalogOpenHost {
    private final ProductRepository products;

    @GetMapping("/products/{sku}")
    public ProductPublicDTO getProduct(@PathVariable String sku) {
        // API stabile per TUTTI i Bounded Context che vogliono prodotti
        Product product = products.findBySku(new Sku(sku));
        return ProductPublicDTO.from(product);  // DTO pubblico, stabile, documentato
    }

    @GetMapping("/products")
    public PagedResponse<ProductPublicDTO> search(@Valid ProductSearchCriteria criteria) {
        return products.search(criteria).map(ProductPublicDTO::from);
    }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: ogni BC ha la sua integrazione custom — esplosione di connettori
public class InventoryIntegration {
    public ProductData getProduct(String sku) {
        return restTemplate.getForObject(
            "http://catalog:8080/internal/legacy/v3/item/" + sku,  // API privata instabile!
            ProductData.class
        );
    }
}
public class PricingIntegration {
    public ProductPrice getPrice(String sku) {
        return soapClient.call("GetProductPrice", sku);  // SOAP?! Altro stile, altra API
    }
}
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design | 4-15 | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
