---
dg-publish: true
graph-id: "cohesion"
category: "principle"
tags: [principle, clean-code]
created: 2026-06-29
---

# Cohesion

> **Categoria**: principle
> **Priorita**: HIGH
> **ID Grafo**: `cohesion`

---

## Descrizione

Classes should have high cohesion -- a small number of instance variables, and each method should manipulate one or more of those variables. In a maximally cohesive class, every method uses every variable. When cohesion breaks, the class should be split. Maintaining high cohesion results in many small, focused classes.

## Quando usarlo

- When designing any class -- high cohesion should be a primary design goal
- When a class's methods seem to work on different subsets of data
- When refactoring a class that has grown large and unfocused
- When some methods do not use any instance variables (they should likely be static methods elsewhere or in a different class)
- When writing unit tests: highly cohesive classes are easier to test

## Quando NON usarlo

- When applied dogmatically, maximal cohesion can lead to too many small classes
- Cross-cutting concerns (logging, metrics) naturally have lower cohesion with domain classes -- use aspects or decorators instead
- Utility classes are by design not cohesive in the traditional sense -- they group related stateless operations

## Vantaggi

- Classes are easier to understand because their purpose is focused
- Higher maintainability: changes are localized to specific classes
- Higher reusability: cohesive classes can be reused independently
- Easier testing: fewer dependencies and focused test scope
- Lower coupling: cohesive classes tend to have fewer direct dependencies

## Svantaggi

- Can lead to class explosion if applied without pragmatic judgment
- Requires continuous refactoring to maintain as the system evolves
- May require more navigation between files during development

## Regole

1. In a maximally cohesive class, every method uses every instance variable
2. If a method does not use any instance variable, consider moving it to another class or making it static
3. If a subset of methods uses a subset of instance variables, extract those methods and variables into a new class
4. Instance variables should be few -- a class with too many variables likely has low cohesion
5. Each method should operate on the data encapsulated by the class itself

## Best Practices

- Aim for classes with 3-5 instance variables maximum
- If a class has methods that use different subsets of its data, split it
- Use the Extract Class refactoring when you notice low cohesion
- Group related data and behavior together -- if data X and data Y are not used together, they belong in different classes
- Start from a cohesive design rather than trying to retrofit cohesion later
- Regularly review classes for signs of cohesion breakdown as new features are added

## Errori comuni

- Keeping unrelated methods together because they share some parameters
- Adding static utility methods to a class that otherwise manages state
- Creating "data classes" (POJOs with only getters/setters) with zero behavior -- these have high data cohesion but low behavioral cohesion
- Confusing cohesion with coupling: high cohesion is good, but it does not eliminate the need for loose coupling
- Ignoring cohesion breakdown when adding quick features to an existing class

## Esempi

### ✅ Buon esempio

```java
public class OrderTotalCalculator {
    private final List<OrderItem> items;
    private final double taxRate;
    private final double shippingCost;

    public OrderTotalCalculator(List<OrderItem> items,
                                 double taxRate,
                                 double shippingCost) {
        this.items = items;
        this.taxRate = taxRate;
        this.shippingCost = shippingCost;
    }

    public double calculateSubtotal() {
        return items.stream()
                .mapToDouble(i -> i.getPrice() * i.getQuantity())
                .sum();
    }

    public double calculateTax() {
        return calculateSubtotal() * taxRate;
    }

    public double calculateTotal() {
        return calculateSubtotal() + calculateTax() + shippingCost;
    }
}
```

Ogni metodo usa tutte e tre le variabili di istanza (items, taxRate, shippingCost). Massima coesione. Se si volesse estrarre la logica di spedizione, si creerebbe una nuova classe.

### ❌ Cattivo esempio

```java
public class OrderProcessor {
    private List<OrderItem> items;
    private String customerEmail;
    private DatabaseConnection db;
    private PdfGenerator pdfGenerator;
    private EmailService emailService;

    public double calculateTotal() {
        return items.stream()
                .mapToDouble(i -> i.getPrice() * i.getQuantity())
                .sum();
    }

    public void saveToDatabase() {
        // Usa solo 'db' -- non usa items, customerEmail, pdfGenerator, emailService
    }

    public void generatePdf() {
        // Usa solo 'pdfGenerator' e 'items'
    }

    public void sendConfirmation() {
        // Usa solo 'emailService' e 'customerEmail'
    }
}
```

Bassa coesione: ogni metodo usa un sottoinsieme diverso delle variabili di istanza. `saveToDatabase` non usa items, `generatePdf` non usa db, `sendConfirmation` non usa items ne db. Ogni gruppo di variabili/metodi dovrebbe essere una classe separata.

## Checklist

- [ ] Ogni metodo della classe usa almeno una variabile di istanza?
- [ ] Ogni variabile di istanza e usata da piu di un metodo?
- [ ] Non ci sono sottoinsiemi di variabili usati solo da alcuni metodi?
- [ ] Il numero di variabili di istanza e gestibile (idealmente < 5-7)?
- [ ] La classe ha un nome che descrive coerentemente cosa fanno tutti i suoi metodi?
- [ ] Se dovessi descrivere la classe, tutti i metodi si riferiscono allo stesso concetto?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | complementare | SRP e alta coesione portano a classi ben progettate |
| [[god-object|God Object]] | viola | God Object ha bassissima coesione |
| [[kiss|KISS]] | complementare | Coesione alta supporta la semplicita del design |
| [[spaghetti-code|Spaghetti Code]] | correlato | Bassa coesione contribuisce al codice spaghetti |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 10 | 195+ | Small classes and cohesion |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
