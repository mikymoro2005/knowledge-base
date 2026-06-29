---
dg-publish: true
graph-id: "god-object"
category: "anti-pattern"
tags: [anti-pattern, clean-code]
created: 2026-06-29
---

# God Object

> **Categoria**: anti-pattern
> **Priorita**: CRITICAL
> **ID Grafo**: `god-object`

---

## Descrizione

A class that knows too much or does too much. Violates the Single Responsibility Principle (SRP). A God Object has many responsibilities, many dependencies, and is enormous in size. It becomes a central point of failure and a maintenance nightmare. The solution is to break it into smaller classes, each with a single responsibility.

## Quando usarlo (riconoscerlo)

- When a class has more than 10-15 methods
- When a class has dependencies on more than 5-6 different abstractions
- When a class name ends with "Manager", "Util", "Helper", or "System"
- When the same class handles persistence, business logic, validation, formatting, and notifications
- When a class handles multiple unrelated entities or domains
- When a class file exceeds 500 lines (indicative threshold)

## Quando NON usarlo (contestualizzare)

- God Object is never the correct design choice -- it is an anti-pattern to be refactored
- In a legacy codebase, extracting responsibilities must be done incrementally with proper testing
- In very small scripts or glue code, a single large class may be acceptable temporarily

## Vantaggi

- There are no advantages to a God Object. Claims of "convenience" or "simplicity" are illusions that lead to long-term maintenance disaster.

## Svantaggi

- Extremely difficult to maintain, understand, and modify
- High risk of regression: a change in one part can break unrelated parts
- Impossible to unit test properly due to the number of dependencies and responsibilities
- Difficult to reuse because functionality is tightly coupled to the massive class
- Violates SRP, cohesion, and almost every other design principle
- Creates coupling between unrelated concerns

## Regole

1. A class should have one clear responsibility, reflected in its name
2. No class should exceed 100-200 lines (indicative limit)
3. A method that does not use at least one instance variable should be elsewhere
4. Each class should have a small number of instance variables (aim for under 5)
5. Extract responsibilities as soon as a class exceeds its focused scope

## Best Practices

- Decompose God Objects by identifying distinct responsibilities and extracting them
- Use the Interface Segregation Principle to split large interfaces
- Apply the Extract Class and Extract Interface refactorings
- Introduce a facade if the extracted classes still need to be coordinated
- Write unit tests before refactoring to ensure behavior is preserved

## Errori comuni

- Adding "Manager" or "Helper" suffixes that mask the lack of a clear responsibility
- Keeping a God Object because "it works" and refactoring seems risky
- Creating a new God Object by adding features to an existing one instead of extracting
- Mistaking high cohesion (all methods work on the same data) for a single responsibility

## Esempi

### ❌ Cattivo esempio (da riconoscere e rifattorizzare)

```java
public class OrderManager {
    private DatabaseConnection db;
    private EmailService emailService;
    private PdfGenerator pdfGenerator;
    private PaymentGateway paymentGateway;
    private InventoryService inventory;
    private Logger logger;

    public void createOrder(Order order) { /* valida, salva, aggiorna inventario */ }
    public void cancelOrder(String orderId) { /* verifica, rimborsa, notifica */ }
    public void generateInvoice(String orderId) { /* query, calcola, genera PDF */ }
    public void sendConfirmationEmail(String orderId) { /* recupera, formatta, invia */ }
    public void processRefund(String orderId) { /* calcola, processa, notifica */ }
    public OrderStatistics getStatistics() { /* query e aggregazione */ }
    public void exportOrdersToCsv() { /* query, formatta, scrivi file */ }
    public void validateOrder(Order order) { /* validazione regole business */ }
    // ... molti altri metodi
}
```

`OrderManager` gestisce creazione, cancellazione, fatturazione, email, rimborsi, statistiche, export e validazione. Ogni nuova funzionalita richiede di modificare questa classe enorme.

### ✅ Buon esempio (dopo il refactoring)

```java
public class OrderService {
    private final OrderRepository orderRepository;
    private final OrderValidator validator;
    private final InvoiceService invoiceService;
    private final NotificationService notificationService;

    public OrderService(OrderRepository orderRepository,
                        OrderValidator validator,
                        InvoiceService invoiceService,
                        NotificationService notificationService) {
        this.orderRepository = orderRepository;
        this.validator = validator;
        this.invoiceService = invoiceService;
        this.notificationService = notificationService;
    }

    public Order createOrder(OrderRequest request) {
        Order order = request.toOrder();
        validator.validate(order);
        orderRepository.save(order);
        invoiceService.generateInvoice(order);
        notificationService.sendConfirmation(order);
        return order;
    }
}
```

Ogni responsabilita e stata estratta in classi separate e specializzate. `OrderService` coordina ma non implementa alcuna logica specifica.

## Checklist

- [ ] La classe ha piu di 10 metodi? Potrebbe essere un God Object.
- [ ] La classe gestisce piu di un dominio/entita?
- [ ] Il nome della classe finisce con "Manager", "Util", "Helper"?
- [ ] Ogni metodo usa almeno una variabile di istanza?
- [ ] Le dipendenze sono piu di 5? Se si, probabilmente la classe ha troppe responsabilita.
- [ ] La classe puo essere descritta in una frase senza usare "e"?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | viola | God Object e la violazione piu grave di SRP |
| [[spaghetti-code|Spaghetti Code]] | correlato | God Objects spesso producono codice spaghetti |
| [[cohesion|Cohesion]] | viola | God Object ha bassa coesione per definizione |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 10 | 195+ | Classes should be small -- discusses large classes as anti-pattern |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
