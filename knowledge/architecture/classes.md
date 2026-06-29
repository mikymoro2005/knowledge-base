---
dg-publish: true
graph-id: "classes"
category: "architecture"
tags: [architecture, clean-code]
created: 2026-06-29
---

# Classes

> **Categoria**: architecture
> **Priorita**: HIGH
> **ID Grafo**: `classes`

---

## Descrizione

Le classi devono seguire un'organizzazione standard: costanti pubbliche statiche per prime, variabili private statiche, variabili private istanza, funzioni pubbliche, utility private chiamate dalle funzioni pubbliche. L'incapsulamento deve essere mantenuto (variabili e utility private), ma puo' essere allentato (protected o package-private) quando i test necessitano di accesso. Le classi devono essere piccole — misurate in responsabilita', non in righe di codice. Devono rispettare il Single Responsibility Principle (SRP): una classe dovrebbe avere un solo motivo per cambiare. Devono avere alta coesione: poche variabili istanza, e ogni metodo deve manipolarne una o piu'. Mantenere la coesione porta naturalmente a molte classi piccole.

## Quando usarlo

- Sempre, nella progettazione di ogni nuova classe
- Durante il refactoring di classi grandi che violano SRP
- Quando una classe ha troppe variabili di istanza (segno che fa troppe cose)
- In code review, quando si incontrano classi con responsabilita' multiple
- Quando i test sono difficili da scrivere perche' la classe e' troppo grande o accoppiata

## Quando NON usarlo

- In Data Transfer Object (DTO) o classi value object dove incapsulamento e coesione sono meno critici
- In classi di configurazione che raggruppano proprieta' correlati per convenienza
- In contesti dove la performance richiede di minimizzare il numero di classi (es. sistemi embedded)
- In script di utility con funzioni raggruppate per namespace (meglio usare package-private)

## Vantaggi

- Organizzazione chiara: chiunque sappia dove trovare costanti, variabili e metodi
- Incapsulamento mantenuto: i dettagli implementativi sono nascosti
- Classi piccole sono facili da capire, testare e mantenere
- SRP rende ogni classe focalizzata su una singola responsabilita'
- Alta coesione significa che i metodi di una classe sono logicamente correlati
- Molte classi piccole sono meglio di poche classi grandi (separazione delle preoccupazioni)

## Svantaggi

- Puo' portare a proliferazione di classi — troppe classi piccole possono rendere il codice frammentato
- Richiede disciplina per trovare il giusto confine di responsabilita'
- Aprire l'incapsulamento per i test puo' esporre dettagli implementativi
- Puo' essere difficile da applicare retroattivamente su codebase legacy
- Alcuni sviluppatori vedono molte classi come complessita' invece che organizzazione

## Regole

1. Organizzare la classe in ordine: public static constants, private static variables, private instance variables, public functions, private utility functions
2. Mantenere variabili e funzioni utility private — allentare solo quando i test lo richiedono (protected o package-private)
3. Le classi devono essere piccole — misurate in responsabilita', non in righe
4. SRP: una classe deve avere un solo motivo per cambiare
5. Coesione: poche variabili di istanza, ogni metodo ne usa una o piu'
6. Se una classe perde coesione, dividerla in classi piu' piccole
7. Preferire molte classi piccole e coese a poche classi grandi e disorganizzate

## Best Practices

- Se una classe ha piu' di 3-5 variabili di istanza, probabilmente fa troppe cose
- Una classe dovrebbe poter essere descritta in una frase senza usare "e" o "ma"
- Estrarre classi quando un gruppo di metodi opera su un sottoinsieme di variabili di istanza
- Nel dubbio, preferire estrarre una nuova classe piuttosto che aggiungere una responsabilita' a una classe esistente
- Usare nomi di classe che riflettano la singola responsabilita' (es. `OrderCalculator`, `InvoiceRenderer`)
- Non aver paura di creare classi di 3-4 metodi — se la responsabilita' e' chiara, la dimensione e' giusta
- Verificare la coesione: se molti metodi non usano una variabile di istanza, quella variabile appartiene a un'altra classe

## Errori comuni

- Classi con nomi generici come `Manager`, `Processor`, `Util`, `Helper` (spesso violano SRP)
- Classi con decine di variabili di istanza — responsabilita' multiple mescolate
- Metodi pubblici che non usano variabili di istanza — probabilmente appartengono ad altre classi
- Incapsulamento forzato che rende i test impossibili da scrivere
- Classi troppo grandi che richiedono scrolling per essere lette
- Aggiungere funzionalita' a una classe esistente invece di crearne una nuova per la nuova responsabilita'
- Non organizzare i membri della classe in ordine logico

## Esempi

### ✅ Buon esempio

```java
// Classe organizzata: costanti, variabili, metodi pubblici, utility private
// Singola responsabilita': calcolare il prezzo di un ordine
public class OrderPriceCalculator {

    // PUBLIC STATIC CONSTANTS
    public static final BigDecimal PREMIUM_DISCOUNT_RATE = new BigDecimal("0.10");
    public static final BigDecimal STANDARD_DISCOUNT_THRESHOLD = new BigDecimal("100.00");
    public static final BigDecimal STANDARD_DISCOUNT_RATE = new BigDecimal("0.05");

    // PRIVATE STATIC VARIABLES
    private static final Logger logger = LoggerFactory.getLogger(OrderPriceCalculator.class);

    // PRIVATE INSTANCE VARIABLES
    private final TaxCalculator taxCalculator;
    private final DiscountPolicy discountPolicy;

    // PUBLIC CONSTRUCTOR
    public OrderPriceCalculator(TaxCalculator taxCalculator, DiscountPolicy discountPolicy) {
        this.taxCalculator = taxCalculator;
        this.discountPolicy = discountPolicy;
    }

    // PUBLIC METHODS
    public Money calculateTotal(Order order) {
        Money subtotal = calculateSubtotal(order);
        Money discount = discountPolicy.calculate(order, subtotal);
        Money tax = taxCalculator.calculate(subtotal);
        return subtotal.subtract(discount).add(tax);
    }

    public Money calculateSubtotal(Order order) {
        return order.getItems().stream()
                .map(Item::getPrice)
                .reduce(Money.zero(), Money::add);
    }

    // PRIVATE UTILITY METHODS
    private void logCalculation(Order order, Money total) {
        if (logger.isDebugEnabled()) {
            logger.debug("Calculated total {} for order {}", total, order.getId());
        }
    }
}

// Classe separata per un'altra responsabilita' — estratta per mantenere SRP
public class OrderValidator {
    public void validate(Order order) {
        if (order == null) throw new IllegalArgumentException("Order must not be null");
        if (order.getItems().isEmpty()) throw new InvalidOrderException("Order has no items");
    }
}
```

`OrderPriceCalculator` e' organizzata seguendo l'ordine standard. Ha una singola responsabilita': calcolare prezzi. Ha poche variabili di istanza (coesione alta). I metodi pubblici formano un'API chiara. Le utility private sono nascoste. La validazione e' stata estratta in una classe separata (`OrderValidator`), rispettando SRP.

### ❌ Cattivo esempio

```java
// Classe disorganizzata: mischia responsabilita', troppe variabili, nessuna struttura
public class OrderManager {
    // Variabili sparse senza ordine
    public String status;
    private List<Item> items;
    static Logger log = LogManager.getLog();
    private Connection db;
    public static final int MAX_ITEMS = 50;
    private EmailService email;
    private Validator v;
    private BigDecimal taxRate;
    private DiscountCalculator discountCalc;
    private Customer customer;
    private String orderId;
    private Money total;
    private List<String> errors;
    private AuditTrail audit;
    private Address shippingAddress;
    private PaymentGateway paymentGateway;
    private InventorySystem inventory;

    // Costruttore lungo
    public OrderManager(String orderId, Customer customer, List<Item> items,
                       EmailService email, Connection db,
                       PaymentGateway paymentGateway, InventorySystem inventory) {
        // ...
    }

    // Troppe responsabilita' in un metodo
    public void processOrder() {
        validate();
        calculateTotals();
        applyDiscounts();
        checkInventory();
        processPayment();
        sendConfirmationEmail();
        updateAuditLog();
        updateInventory();
    }

    // Metodi pubblici e privati mischiati
    private void checkInventory() { /* ... */ }
    public void calculateTotals() { /* ... */ }
    private void sendConfirmationEmail() { /* ... */ }
    public void validate() { /* ... */ }
    private void updateAuditLog() { /* ... */ }
    public void processPayment() { /* ... */ }
    private void updateInventory() { /* ... */ }
    private void applyDiscounts() { /* ... */ }
}
```

`OrderManager` viola ogni regola: organizzazione assente (costanti mescolate con variabili, visibilita' casuale), troppe variabili di istanza (viola coesione), viola SRP (valida, calcola, persiste, invia email, aggiorna audit), nome generico `Manager` che nasconde responsabilita' multiple. Dovrebbe essere divisa in 6-7 classi separate.

## Checklist

- [ ] La classe segue l'ordine: costanti pubbliche, variabili private static, variabili private istanza, metodi pubblici, utility private
- [ ] La classe ha una singola responsabilita' (SRP) — descrivibile in una frase
- [ ] La classe ha poche variabili di istanza (3-5 massimo)
- [ ] Ogni metodo usa almeno una variabile di istanza (coesione)
- [ ] Le variabili e utility sono private (incapsulamento)
- [ ] Se i test necessitano accesso, e' concesso al livello minimo (package-private o protected)
- [ ] Il nome della classe riflette la sua responsabilita'
- [ ] La classe non e' un "Manager", "Processor", "Util" o "Helper" generico
- [ ] La classe e' abbastanza piccola da essere letta senza scrolling

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[error-handling|Error Handling]] | related | Le eccezioni devono essere incapsulate in classi dedicate |
| [[small-functions|Small Functions]] | related | Come le funzioni, anche le classi devono essere piccole |
| [[do-one-thing|Do One Thing]] | complementary | SRP e' il "Do One Thing" applicato alle classi |
| [[naming|Naming]] | prerequisite | I nomi delle classi devono essere sintagmi nominali significativi |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | Ch. 10 | p. 135-150 | Classes — organizzazione, SRP, coesione, incapsulamento |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
