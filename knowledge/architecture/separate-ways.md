---
dg-publish: true
graph-id: "separate-ways"
category: "architecture"
tags: [architecture]
created: 2026-06-29
---

# Separate Ways

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `separate-ways`

---

## Descrizione

Bounded Contexts with no significant relationship. Model independently, no integration. When integration benefit doesnt justify cost. Ch.14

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
 * Separate Ways: due BC che condividono dati via copia/import batch, non via API live.
 * Scelta valida quando non serve integrazione real-time.
 */
@Service
public class InvoiceBatchImportService {
    // Il BC Orders non chiama mai il BC Billing online
    // Invece: export batch ogni notte
    @Scheduled(cron = "0 0 2 * * *")  // ore 2 AM
    public void importOrdersFromSales() {
        List<OrderSummary> orders = orderExportFileReader.readLast24h();
        List<Invoice> invoices = orders.stream()
            .map(this::generateInvoice)
            .toList();
        invoiceRepository.saveAll(invoices);
    }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: Separate Ways quando invece serve integrazione real-time
@Service
public class StaleReservationChecker {
    @Scheduled(fixedDelay = 3600000)  // ogni ora
    public void checkReservations() {
        // Gli utenti vedono disponibilità sbagliata fino al prossimo batch!
        List<Reservation> stale = reservationRepo.findStale();
        // ...troppo tardi, l'utente ha già comprato un prodotto esaurito
    }
}
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design | 4-15 | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
