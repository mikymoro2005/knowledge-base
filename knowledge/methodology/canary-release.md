---
dg-publish: true
graph-id: "canary-release"
category: "methodology"
tags: [methodology]
created: 2026-06-29
---

# Canary Release

> **Categoria**: methodology
> **Priorità**: HIGH
> **ID Grafo**: `canary-release`

---

## Descrizione

Roll out new version to small subset of users first. Monitor. If OK, gradually increase. Named after canaries in coal mines. Risk: partial rollout complexity. Tools: feature flags, traffic splitting.

## Quando usarlo

See .md

## Quando NON usarlo

See .md

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```yaml
# Canary Release: 5% del traffico alla nuova versione, monitora, estendi
apiVersion: networking.istio.io/v1beta1
kind: VirtualService
metadata:
  name: payment-service
spec:
  hosts: [payment-service]
  http:
  - route:
    - destination:
        host: payment-service
        subset: canary
        weight: 5   # 5% al canary
    - destination:
        host: payment-service
        subset: stable
        weight: 95  # 95% allo stable
# Se il canary non ha errori per 30 minuti -> weight passa a 100%
```

### ❌ Cattivo esempio

```yaml
# CATTIVO: deploy al 100% senza test graduale
apiVersion: apps/v1
kind: Deployment
spec:
  replicas: 20
  template:
    spec:
      containers:
      - image: payment-service:v2.1 # 100% sulla nuova versione!
        # Se c'e un bug -> 100% utenti impattati -> rollback di emergenza
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Continuous Delivery (Humble & Farley) |  | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
