---
dg-publish: true
graph-id: "conformist"
category: "architecture"
tags: [architecture]
created: 2026-06-29
---

# Conformist

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `conformist`

---

## Descrizione

When upstream has no motivation to support downstream, downstream conforms to upstream model. Eliminates translation complexity. Simplifies integration at cost of model purity. Ch.14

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
 * Conformist: il downstream si adatta al modello dell'upstream senza traduzione.
 * Scelta pragmatica quando l'upstream è ben progettato e il costo di un ACL
 * non è giustificato.
 */
@Service
public class ReportingService {
    private final AnalyticsUpstreamClient analyticsClient;

    // Usiamo direttamente i DTO dell'upstream — Conformist pattern
    public MonthlyReport generateReport(Month month) {
        AnalyticsDataDTO rawData = analyticsClient.fetchMonthlyData(month);
        // Accettiamo il modello upstream così com'è
        return new MonthlyReport(
            month,
            rawData.getPageViews(),      // usiamo direttamente i campi upstream
            rawData.getUniqueVisitors(),
            rawData.getConversionRate()
        );
    }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: fare Conformist quando serve un ACL
// L'upstream cambia spesso, il downstream si rompe ogni volta
public class CriticalOrderService {
    public void process(UnreliablePartnerDTO dto) {
        // Il partner cambia il DTO ogni sprint, noi ci accodiamo...
        var total = dto.getTotalAmount();  // settimana scorsa era getAmount()
        // ...continui fix urgenti ogni volta che il partner rilascia
    }
}
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design | 4-15 | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
