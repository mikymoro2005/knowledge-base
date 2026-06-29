---
dg-publish: true
graph-id: "adapter-pattern"
category: "pattern"
tags: [pattern, clean-code]
created: 2026-06-29
---

# Adapter Pattern

> **Categoria**: pattern
> **Priorita**: HIGH
> **ID Grafo**: `adapter-pattern`

---

## Descrizione

Wraps third-party code or incompatible interfaces to make them work with your system. The Adapter allows your system to define its own clean interface and map the third-party API to it. This protects the system from changes in external libraries and keeps the coupling to third-party code isolated to a single wrapper.

## Quando usarlo

- When integrating third-party libraries or external APIs
- When an existing interface does not match the one your system expects
- At system boundaries to isolate external dependencies from core business logic
- When you want to protect your system from changes in external code
- When testing code that depends on external systems -- the adapter can be mocked

## Quando NON usarlo

- When the third-party interface already matches your system's expectations (no adaptation needed)
- When the adapter adds no value and simply delegates without transformation
- When you can choose a library that already follows your preferred interface
- When the cost of maintaining the adapter exceeds the cost of using the third-party API directly

## Vantaggi

- Isolates your system from third-party code changes (only the adapter needs updating)
- Allows you to define interfaces that match your domain, not the external library
- Makes it possible to swap external libraries with minimal impact
- Enables testing by allowing mock implementations of your interface
- Keeps third-party dependencies in one place, improving maintainability

## Svantaggi

- Adds an extra layer of indirection
- Requires maintaining the adapter when the third-party API changes
- The adapter must be kept in sync with both the external API and your interface
- Can introduce performance overhead if the adaptation is complex

## Regole

1. Your system should define its own interface -- never let a third-party API leak into your domain
2. The adapter should be the only class that imports the third-party library
3. Changes to the third-party API should require changes only in the adapter
4. The adapter should translate between the external interface and your domain interface
5. Test the adapter with integration tests against the real third-party code

## Best Practices

- Define the target interface based on your domain's needs, not the third-party API's structure
- Keep the adapter simple -- it should translate, not implement business logic
- Write learning tests against the third-party API to understand its behavior before building the adapter
- Use integration tests for the adapter to catch API changes early
- Consider a Facade pattern when you need to simplify a complex third-party API rather than just adapt it

## Errori comuni

- Leaking third-party types (exceptions, data structures) through your domain interface
- Letting the adapter grow to include business logic beyond translation
- Not testing the adapter against the real third-party code
- Creating an adapter that mirrors the third-party API instead of adapting to your domain
- Hardcoding configuration or credentials inside the adapter

## Esempi

### ✅ Buon esempio

```java
// Interfaccia del dominio -- pulita, indipendente da librerie esterne
public interface PaymentGateway {
    PaymentResult charge(String customerId, double amount);
    PaymentResult refund(String transactionId);
}

// Adapter per Stripe
public class StripePaymentAdapter implements PaymentGateway {
    private final StripeApi stripeApi;

    public StripePaymentAdapter(StripeApi stripeApi) {
        this.stripeApi = stripeApi;
    }

    @Override
    public PaymentResult charge(String customerId, double amount) {
        try {
            StripeChargeRequest request = new StripeChargeRequest.Builder()
                    .customerId(customerId)
                    .amountInCents((long) (amount * 100))
                    .currency("USD")
                    .build();
            StripeChargeResponse response = stripeApi.charge(request);
            return new PaymentResult(response.getId(), "SUCCESS");
        } catch (StripeException e) {
            return new PaymentResult(null, "FAILED: " + e.getMessage());
        }
    }

    @Override
    public PaymentResult refund(String transactionId) {
        try {
            StripeRefundResponse response = stripeApi.refund(transactionId);
            return new PaymentResult(response.getId(), "REFUNDED");
        } catch (StripeException e) {
            return new PaymentResult(null, "FAILED: " + e.getMessage());
        }
    }
}

// Il dominio usa solo l'interfaccia PaymentGateway
public class CheckoutService {
    private final PaymentGateway paymentGateway;

    public CheckoutService(PaymentGateway paymentGateway) {
        this.paymentGateway = paymentGateway;
    }

    public void checkout(Cart cart) {
        PaymentResult result = paymentGateway.charge(
                cart.getCustomerId(), cart.getTotal());
        if ("SUCCESS".equals(result.getStatus())) {
            // Procedi con l'ordine
        }
    }
}
```

Se Stripe cambia API, solo `StripePaymentAdapter` viene modificato. Se si passa a PayPal, si scrive un nuovo adapter senza toccare il dominio.

### ❌ Cattivo esempio

```java
// Dipendenza diretta da Stripe in tutto il codice
public class CheckoutService {
    private final StripeApi stripeApi;

    public CheckoutService(StripeApi stripeApi) {
        this.stripeApi = stripeApi;
    }

    public void checkout(Cart cart) {
        try {
            // L'API di Stripe e esposta direttamente qui
            StripeChargeRequest request = new StripeChargeRequest.Builder()
                    .customerId(cart.getCustomerId())
                    .amountInCents((long) (cart.getTotal() * 100))
                    .currency("USD")
                    .build();
            StripeChargeResponse response = stripeApi.charge(request);
            System.out.println("Charge: " + response.getId());
        } catch (StripeException e) {
            System.err.println("Payment failed: " + e.getMessage());
        }
    }
}
```

`CheckoutService` dipende direttamente da `StripeApi` e `StripeException`. Se Stripe cambia API, ogni classe che usa Stripe deve essere modificata. Non c'e isolamento della dipendenza esterna.

## Checklist

- [ ] Il sistema definisce una propria interfaccia (non quella della libreria esterna)?
- [ ] La libreria esterna e importata solo nell'adapter?
- [ ] I tipi (eccezioni, oggetti) della libreria esterna non compaiono fuori dall'adapter?
- [ ] L'adapter e testato con integration test contro la libreria reale?
- [ ] Cambiare libreria esterna richiede solo un nuovo adapter?
- [ ] L'adapter non contiene logica di business oltre alla traduzione?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | adapter-pattern separa le responsabilità in classi distinte con interfacce chiare |
| [[open-closed-principle|Open Closed Principle]] | IMPLEMENTS | adapter-pattern permette di aggiungere comportamenti senza modificare il codice cliente |
| [[bridge|Bridge]] | RELATED_TO | Adapter e Bridge sono entrambi pattern strutturali che disaccoppiano interfacce |
| [[dependency-inversion-principle|Dependency Inversion Principle]] | implementa | Adapter permette di dipendere da astrazioni, non da librerie concrete |
| [[single-responsibility-principle|Single Responsibility Principle]] | supporta | L'adapter ha la singola responsabilita di tradurre interfacce |
| [[factory-pattern|Factory Pattern]] | correlato | Factory puo creare l'adapter appropriato a runtime |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 8 | 140+ | Boundaries and learning tests -- using third-party code |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
