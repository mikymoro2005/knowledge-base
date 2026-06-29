---
dg-publish: true
graph-id: "partial-boundaries"
category: "architecture"
tags: [architecture, clean-architecture]
created: 2026-06-29
---

# Partial Boundaries

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `partial-boundaries`

---

## Descrizione

I Partial Boundaries sono strategie architetturali per creare confini tra componenti quando il costo di un confine completo (multi-componente, indipendente) è troppo elevato o non ancora giustificato. Tre strategie principali: 1) **Skip the Last Step** — si costruisce tutta la separazione (interfacce, strutture dati) ma si mantengono i componenti nello stesso modulo; 2) **One-Dimensional Boundaries** — si definisce un'interfaccia ServiceBoundary unidirezionale senza interfaccia reciproca (può degradare); 3) **Facade pattern** — la più semplice, una singola classe Facade, ma il Client mantiene una dipendenza transitiva. E` dovere dell'architetto decidere dove i confini potrebbero un giorno esistere, anche se non vengono implementati oggi.

## Quando usarlo

- Quando un confine architetturale completo è tecnicamente giustificabile ma economicamente non ancora
- Per preparare il sistema a futuri split in componenti senza il costo immediato
- In fasi iniziali di un progetto dove l'architettura deve evolvere gradualmente
- Quando si vuole mantenere la possibilità di separare componenti senza decidere subito la strategia
- Per confini ipotetici ("potrebbe servire in futuro") che l'architettore ritiene probabili

## Quando NON usarlo

- Quando il confine è già necessario e giustificato (si stanno già sentendo i benefici della separazione)
- In sistemi con scadenze estremamente rigide dove ogni astrazione è costo puro
- Quando si è certi che il confine non servirà mai (evitare YAGNI estremo)
- Come scusa per non pensare all'architettura ("tanto lo aggiustiamo dopo")

## Vantaggi

- Bilancia preparazione architetturale e costo immediato
- Mantiene aperte le opzioni di separazione futura
- Riduce il rischio di dover rifattorizzare pesantemente in seguito
- Le tre strategie offrono una gradazione di impegno/preparazione
- Permette all'architettura di evolvere organicamente

## Svantaggi

- Skip the Last Step: i componenti rimangono accoppiati a livello di deployment
- One-Dimensional Boundaries: la mancanza di interfaccia reciproca può portare a degradazione
- Facade: il cliente ha ancora dipendenza transitiva (non è un vero confine)
- Richiede disciplina per non trasformare il confine parziale in un confine corrotto
- Può essere difficile da spiegare a stakeholder non tecnici ("perché paghiamo per confini che non useremo?")

## Regole

1. Un confine parziale deve essere progettato come se fosse un confine completo, poi alleggerito
2. La strategia scelta deve essere documentata insieme alla motivazione
3. Il confine parziale deve essere rivisto a ogni milestone per verificare se è diventato necessario un confine completo
4. La degradazione di un One-Dimensional Boundary deve essere monitorata
5. Il Facade non deve mai contenere logica di business — solo delegazione

## Best Practices

- Iniziare sempre progettando il confine completo, poi rimuovere gli elementi non necessari
- Documentare per ogni confine parziale: "quando e perché dovrebbe diventare completo"
- Preferire Skip the Last Step se c'e' anche solo il 50% di probabilita' che il confine servira'
- Utilizzare One-Dimensional Boundaries per comunicazione asimmetrica (es. servizio -> client)
- Considerare il Facade come un "confine minimo" solo per componenti a basso rischio di split

## Errori comuni

- Usare il Facade come sostituto di una vera separazione architetturale
- Dimenticare i confini parziali e lasciarli degradare in dipendenze caotiche
- Creare troppi confini parziali "per sicurezza" ingessando il sistema
- Non rivedere periodicamente i confini parziali per promuoverli a completi
- Confondere un confine parziale con un'architettura a strati tradizionale

## Esempi

### ✅ Buon esempio: Skip the Last Step

```java
// === Interfaccia del confine (stessa struttura di un confine completo) ===
public interface PaymentProcessor {
    PaymentResult charge(CreditCard card, Money amount);
    PaymentResult refund(TransactionId transactionId);
    boolean isAvailable();
}

// === Implementazione ===
public class StripePaymentProcessor implements PaymentProcessor {
    private final StripeApiClient apiClient;

    public StripePaymentProcessor(StripeApiClient apiClient) {
        this.apiClient = apiClient;
    }

    @Override
    public PaymentResult charge(CreditCard card, Money amount) {
        // Chiamata API Stripe...
        return new PaymentResult(true, "txn_12345");
    }

    @Override
    public PaymentResult refund(TransactionId transactionId) {
        // Chiamata API Stripe...
        return new PaymentResult(true, "refund_12345");
    }

    @Override
    public boolean isAvailable() {
        return apiClient.healthCheck();
    }
}

// === Use case che usa PaymentProcessor ===
public class CheckoutUseCase {
    private final PaymentProcessor paymentProcessor;

    public CheckoutUseCase(PaymentProcessor paymentProcessor) {
        this.paymentProcessor = paymentProcessor;
    }

    // Tutti i riferimenti sono attraverso PaymentProcessor
    // Se un giorno StripePaymentProcessor dovesse andare in un deployment separato,
    // il confine e' gia' definito — basta cambiare l'iniezione delle dipendenze
    public Receipt execute(Cart cart, CreditCard card) {
        if (!paymentProcessor.isAvailable()) {
            throw new PaymentServiceUnavailableException();
        }
        PaymentResult result = paymentProcessor.charge(card, cart.getTotal());
        return new Receipt(result.transactionId(), cart);
    }
}
```

Spiegazione: L'interfaccia `PaymentProcessor` e il suo uso definiscono un confine completo. Tuttavia, `StripePaymentProcessor` e `CheckoutUseCase` risiedono nello stesso modulo/componente di deployment. Se in futuro si volesse separare il pagamento in un microservizio, il confine e' gia' tracciato.

### ❌ Cattivo esempio: Facade come falso confine

```java
// === Facade che non separa realmente ===
public class OrderFacade {
    private final OrderRepository repository;
    private final EmailService emailService;
    private final InventoryService inventoryService;

    public OrderFacade(OrderRepository repository,
                        EmailService emailService,
                        InventoryService inventoryService) {
        this.repository = repository;
        this.emailService = emailService;
        this.inventoryService = inventoryService;
    }

    public Order createOrder(Cart cart, Customer customer) {
        // Il Facade contiene logica di business!
        // Non e' un confine — e' solo una classe che orchestra
        if (!inventoryService.hasStock(cart.getItems())) {
            throw new OutOfStockException();
        }
        Order order = new Order(customer, cart);
        inventoryService.reserve(cart.getItems());
        repository.save(order);
        emailService.sendOrderConfirmation(customer, order);
        return order;
    }
}

// === Client che crea dipendenza transitiva ===
public class OrderController {
    private final OrderFacade orderFacade;

    public OrderController(OrderFacade orderFacade) {
        this.orderFacade = orderFacade;
    }

    public Response createOrder(Request request) {
        // Il Controller dipende da OrderFacade
        // MA OrderFacade dipende da OrderRepository, EmailService, InventoryService
        // Quindi OrderController ha una dipendenza TRANSITIVA da tutti e tre
        Order order = orderFacade.createOrder(request.getCart(), request.getCustomer());
        return Response.ok(order.getId());
    }
}
```

Spiegazione: Il `OrderFacade` non e' un vero confine perche':
1) Contiene logica di business (non e' solo delegazione)
2) Il `OrderController` ha una dipendenza transitiva da `OrderRepository`, `EmailService`, `InventoryService`
3) Per separare in componenti diversi, bisognerebbe comunque rifattorizzare

## Checklist

- [ ] La strategia di confine parziale e' documentata con motivazione
- [ ] Il confine e' stato progettato prima come confine completo, poi alleggerito
- [ ] Skip the Last Step: interfacce e strutture dati sono complete
- [ ] One-Dimensional Boundary: la direzione della dipendenza e' chiara
- [ ] Facade: non contiene logica di business
- [ ] I confini parziali sono rivisti periodicamente
- [ ] Esiste un criterio per decidere quando promuovere a confine completo

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[boundary-anatomy|Boundary Anatomy]] | fondamento | Anatomia completa dei confini architetturali |
| [[humble-object-pattern|Humble Object Pattern]] | correlazione | I confini parziali usano Humble Object per separare |
| [[test-boundary|Test Boundary]] | correlazione | I confini influenzano la testabilita' del sistema |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 24 | -- | Strategie per confini architetturali parziali |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
