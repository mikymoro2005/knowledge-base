---
dg-publish: true
graph-id: "single-responsibility-principle"
category: "principle"
tags: [principle, clean-code, clean-architecture]
created: 2026-06-29
---

# Single Responsibility Principle

> **Categoria**: principle
> **Priorità**: CRITICAL
> **ID Grafo**: `srp`

---

## Descrizione

A class or module should have one, and only one, reason to change. SRP is about people -- a class should be responsible to one, and only one, actor. Violating SRP creates coupling between methods that serve different actors, leading to fragility where a change for one actor unexpectedly affects another.

## Quando usarlo

- When designing new classes or modules
- When a class has multiple methods that seem to change for different reasons
- When different stakeholders (actors) request changes to the same class
- When refactoring large, monolithic classes with many responsibilities
- When writing unit tests: a class with SRP is easier to test because its behavior is focused

## Quando NON usarlo

- In very simple scripts or prototypes where the cost of splitting outweighs the benefit
- At the level of methods/functions -- SRP applies primarily to classes and modules, not to individual functions that are already single-purpose
- When premature decomposition leads to an explosion of tiny classes that are harder to understand as a whole (see "class explosion")

## Vantaggi

- Classes are smaller, more focused, and easier to understand
- Changes are isolated to one class, reducing risk of unintended side effects
- Classes are easier to test because their behavior is narrow
- Code is more maintainable and less fragile
- Different actors can independently evolve their concerns

## Svantaggi

- Can lead to class explosion if applied dogmatically without judgment
- Requires discipline to identify the correct responsibilities and actors
- May increase the number of files/classes to navigate during development

## Regole

1. A class should have one reason to change -- identify the single actor responsible for that change
2. If a class has methods that could be extracted to another class, extract them
3. Group methods that serve the same actor together in the same class
4. A class name should describe its single responsibility clearly

## Best Practices

- Start with a larger class and extract responsibilities as they become evident
- Use the actor test: "If the accounting team asks for a change and the HR team asks for a change, would I modify the same class?" If yes, split it.
- Keep classes focused on one thing and name them accordingly (e.g., `InvoiceCalculator`, `InvoicePrinter`, `InvoiceRepository`)
- Extract I/O operations (reading, writing, formatting) from business logic classes
- Use dependency injection to keep collaborators separate

## Errori comuni

- Creating "utility" or "helper" classes that accumulate unrelated static methods
- Treating SRP as "a class should do only one thing" at too granular a level (e.g., a class with one method)
- Keeping unrelated responsibilities together because they share some data
- Assuming SRP only applies to public interfaces, ignoring internal coupling

## Esempi

### ✅ Buon esempio

```java
public class InvoiceCalculator {
    public double calculateTotal(Invoice invoice) {
        // Calcola il totale della fattura
        return invoice.getItems().stream()
                .mapToDouble(item -> item.getPrice() * item.getQuantity())
                .sum();
    }
}

public class InvoicePrinter {
    public void print(Invoice invoice) {
        // Stampa la fattura
        System.out.println("Invoice #" + invoice.getId());
        System.out.println("Total: " + invoice.getTotal());
    }
}
```

Ogni classe ha una singola responsabilita e un singolo attore di riferimento. `InvoiceCalculator` gestisce solo i calcoli, `InvoicePrinter` solo la stampa. Un cambiamento nella logica di calcolo non intacca la stampa e viceversa.

### ❌ Cattivo esempio

```java
public class Invoice {
    public double calculateTotal() { /* ... */ }
    public void print() { /* ... */ }
    public void saveToDatabase() { /* ... */ }
    public void sendEmail() { /* ... */ }
    public void generatePdf() { /* ... */ }
}
```

Questa classe viola SRP perche ha molteplici responsabilita (calcolo, stampa, persistenza, notifica, generazione PDF) e potenziali attori diversi che richiederebbero modifiche alla stessa classe. Un cambiamento nel formato PDF potrebbe rompere la logica di calcolo.

## Checklist

- [ ] La classe ha un nome che riflette una singola responsabilita?
- [ ] I metodi della classe servono tutti lo stesso attore?
- [ ] Ogni metodo usa variabili di istanza della classe?
- [ ] La classe ha meno di 50 metodi (limite indicativo)?
- [ ] La classe e facile da descrivere in una frase senza usare "e" o "ma"?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[cohesion|Cohesion]] | complementare | SRP e alta coesione portano a classi piccole e focalizzate |
| [[god-object|God Object]] | viola | Un God Object e la violazione piu estrema di SRP |
| [[kiss|KISS]] | complementare | SRP aiuta a mantenere le classi semplici |
| [[spaghetti-code|Spaghetti Code]] | viola | La mancanza di SRP porta a codice spaghetti |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 10 | 195+ | Small classes and SRP |
| Clean Code | 3 | 35+ | Functions should be small and do one thing |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
