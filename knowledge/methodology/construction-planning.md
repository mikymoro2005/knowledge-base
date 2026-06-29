---
dg-publish: true
graph-id: "construction-planning"
category: "methodology"
tags: [methodology]
created: 2026-06-29
---

# Construction Planning

> **Categoria**: methodology
> **Priorità**: HIGH
> **ID Grafo**: `construction-planning`

---

## Descrizione

Plan before coding. Prerequisites: problem definition, requirements, architecture. Cost of defect: 1x in construction, 10x in testing, 100x in production. Upstream quality = downstream savings. Preparation before construction reduces total cost.

## Quando usarlo

See .md

## Quando NON usarlo

See .md

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
// Construction Planning: sviluppo incrementale, non a fasi

// 1. WALKING SKELETON (iterazione 1): architettura minima funzionante end-to-end
@RestController
public class HealthController {
    @GetMapping("/health")
    public Map<String, String> health() {
        return Map.of("status", "ok", "version", "0.1.0-skeleton");
    }
}

// 2. SLICE VERTICALE (iterazione 2): un caso d'uso completo, non "prima tutto il DB"
@RestController
public class CreateOrderController {
    @PostMapping("/orders")
    public OrderResponse create(@Valid @RequestBody CreateOrderRequest req) {
        return orderUseCase.create(req); // HTTP -> UseCase -> DB -> Response: completo!
    }
}

// 3. INCREMENTO (iterazione 3+): aggiungi alla slice, non rifare l'architettura
```

### ❌ Cattivo esempio

```text
# CATTIVO: approccio "big bang" a fasi
# Mese 1: "Costruiamo il database perfetto" (nessun feedback)
# Mese 2: "Ora tutti i DAO" (ancora nessun feedback)
# Mese 3: "Service layer completo" (cliente non ha visto nulla)
# Mese 4: "Finalmente la UI" -> niente funziona, 4 mesi buttati
#
# Regola di McConnell: pianifica incrementi, non fasi. Ogni incremento deve
# essere testabile e dimostrabile al cliente.
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Code Complete 2 |  | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
