---
dg-publish: true
graph-id: "optimistic-offline-lock"
category: "patterns"
tags: [patterns]
created: 2026-06-29
---

# Optimistic Offline Lock

> **Categoria**: patterns
> **Priorità**: HIGH
> **ID Grafo**: `optimistic-offline-lock`

---

## Descrizione

Prevent conflicts between concurrent business transactions by detecting them at commit. Version number or timestamp. "If nobody changed this, commit." Better for low contention. Simple to implement. No DB locks held.

## Quando usarlo

See .md

## Quando NON usarlo

See .md

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
@Entity
public class Product {
    @Id private Long id;
    private int stock;
    @Version private Long version; // JPA: controllo automatico del version number

    public void reserve(int quantity) {
        if (this.stock < quantity) throw new InsufficientStockException();
        this.stock -= quantity;
        // UPDATE ... SET stock=?, version=version+1 WHERE id=? AND version=?
        // Se version non matcha -> OptimisticLockException -> riprova
    }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: nessun lock -> last-write-wins silenzioso
@Service
public class BrokenOrderService {
    @Transactional
    public void placeOrder(OrderRequest req) {
        Product p = productRepo.findById(req.productId());
        p.setStock(p.getStock() - req.quantity()); // Altri utenti? Chissenefrega.
        productRepo.save(p); // UPDATE senza WHERE version=? -> dati persi
    }
}
```


## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | Optimistic Offline Lock isola la strategia di rilevamento conflitti in una classe dedicata |
| [[concurrency|Concurrency]] | RELATED_TO | Optimistic Offline Lock gestisce la concorrenza senza bloccare risorse tra le transazioni |
| [[pessimistic-offline-lock|Pessimistic Offline Lock]] | ALTERNATIVE_TO | Pessimistic lock blocca prima di accedere; Optimistic lock verifica conflitti solo al commit |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| PoEAA (Fowler) |  | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
