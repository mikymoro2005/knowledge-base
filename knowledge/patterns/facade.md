---
dg-publish: true
graph-id: "facade"
category: "patterns"
tags: [patterns]
created: 2026-06-29
---

# Facade

> **Categoria**: patterns
> **Priorità**: HIGH
> **ID Grafo**: `facade`

---

## Descrizione

Provide unified interface to set of interfaces in subsystem. Higher-level interface makes subsystem easier to use. Facade delegates client requests to appropriate subsystem objects.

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
 * Facade: interfaccia unificata per un sottosistema complesso.
 * Il client chiama il Facade, non i 10 oggetti interni.
 */
public class PaymentFacade {
    private final AccountValidator validator;
    private final FraudDetector fraudDetector;
    private final PaymentGateway gateway;
    private final ReceiptRepository receipts;
    private final NotificationService notifier;

    // Il client chiama UN SOLO metodo
    public PaymentResult processPayment(PaymentRequest request) {
        // 1. Validazione account
        validator.validate(request.getAccountId());
        // 2. Controllo frodi
        if (fraudDetector.isSuspicious(request)) {
            return PaymentResult.rejected("Fraud check failed");
        }
        // 3. Elaborazione pagamento
        PaymentReceipt receipt = gateway.charge(request);
        // 4. Persistenza
        receipts.save(receipt);
        // 5. Notifica
        notifier.sendConfirmation(receipt);
        return PaymentResult.success(receipt);
    }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: il client deve orchestrare 5 servizi — accoppiato a TUTTI
public class CheckoutController {
    @Autowired private AccountValidator validator;
    @Autowired private FraudDetector fraudDetector;
    @Autowired private PaymentGateway gateway;
    @Autowired private ReceiptRepository receipts;
    @Autowired private NotificationService notifier;

    @PostMapping("/checkout")
    public ResponseEntity<?> checkout(@RequestBody PaymentRequest req) {
        validator.validate(req.getAccountId());               // passo 1
        if (fraudDetector.isSuspicious(req)) {                // passo 2
            return ResponseEntity.badRequest().build();
        }
        PaymentReceipt receipt = gateway.charge(req);          // passo 3
        receipts.save(receipt);                                // passo 4
        notifier.sendConfirmation(receipt);                    // passo 5
        return ResponseEntity.ok(receipt);  // Tutto accoppiato al controller!
    }
}
```

## Collegamenti

| Target | Relazione | Descrizione |
|--------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | facade separa le responsabilità in classi distinte con interfacce chiare |
| [[open-closed-principle|Open Closed Principle]] | IMPLEMENTS | facade permette di aggiungere comportamenti senza modificare il codice cliente |
| `single-responsibility-principle` | IMPLEMENTS | facade separa le responsabilità in classi distinte con interfacce chiare |
| `open-closed-principle` | IMPLEMENTS | facade permette di aggiungere comportamenti senza modificare il codice cliente |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) |  | — |  |
| Design Patterns (GoF) | 3-5 | — | Definitive catalog reference |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
