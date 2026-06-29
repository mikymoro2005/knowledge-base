---
dg-publish: true
graph-id: "special-case-pattern"
category: "pattern"
tags: [pattern, clean-code]
created: 2026-06-29
---

# Special Case Pattern

> **Categoria**: pattern
> **Priorita**: MEDIUM
> **ID Grafo**: `special-case-pattern`

---

## Descrizione

Create a class that handles the special/default/null case instead of returning null or checking for edge cases everywhere in the code. The Special Case class implements the same interface as the normal case and encapsulates the exceptional behavior. This eliminates repetitive null checks and makes the code more robust.

## Quando usarlo

- When a method frequently returns null and callers must check for it
- When there are multiple places that handle a default or edge case the same way
- When null checks clutter the business logic and reduce readability
- When you want to avoid NullPointerException in a systematic way
- When there is a natural "no-op" or "default" behavior for a given interface

## Quando NON usarlo

- When null is a truly exceptional and unrecoverable condition (throw an exception instead)
- When there is only one caller that checks for null -- the overhead of a Special Case class may not be justified
- When the special case behavior is different every time it is used (no consistent default)
- When using Optional is simpler and sufficient for the use case

## Vantaggi

- Eliminates repetitive null checks scattered across the codebase
- Improves readability: the happy path and the special case are both clear
- Reduces the risk of NullPointerException from missed checks
- Encapsulates consistent default behavior in one place
- Follows the "tell, don't ask" principle -- no need to ask "is this null?" before acting

## Svantaggi

- Adds an extra class to the design
- May hide errors if null should have been treated as an error condition
- The special case class must be kept in sync with the interface changes
- Can be overkill for simple or infrequent null checks

## Regole

1. The Special Case class must implement the same interface as the normal class
2. All methods of the Special Case should return safe defaults or perform no-ops
3. Do not throw exceptions from Special Case methods -- that defeats the purpose
4. The factory or service that creates objects should decide when to return a Special Case
5. Special Case should be used consistently across the entire codebase

## Best Practices

- Combine Special Case with a Factory that automatically returns the Special Case when appropriate
- Use Special Case for collections: return an empty collection instead of null
- Name the Special Case class clearly: `NullUser`, `MissingResource`, `EmptyList`, `NoOpLogger`
- Consider whether `Optional` is a lighter alternative before creating a Special Case class
- Test the Special Case class thoroughly to ensure its default behavior is safe

## Errori comuni

- Using Special Case when an exception should be thrown (e.g., missing required data)
- Making the Special Case class throw exceptions in some methods, breaking the contract
- Forgetting to keep the Special Case in sync when the interface changes
- Creating many Special Case classes when a simpler solution (Optional, default values) would suffice
- Not using Special Case consistently, leaving some null checks in client code

## Esempi

### ✅ Buon esempio

```java
public interface Customer {
    String getName();
    boolean isActive();
    double getDiscountRate();
}

// Implementazione normale
public class ActiveCustomer implements Customer {
    private final String name;
    private final double discountRate;

    public ActiveCustomer(String name, double discountRate) {
        this.name = name;
        this.discountRate = discountRate;
    }

    @Override
    public String getName() { return name; }

    @Override
    public boolean isActive() { return true; }

    @Override
    public double getDiscountRate() { return discountRate; }
}

// Special Case per cliente non trovato
public class NullCustomer implements Customer {
    @Override
    public String getName() { return "Unknown"; }

    @Override
    public boolean isActive() { return false; }

    @Override
    public double getDiscountRate() { return 0.0; }
}

// Factory che decide quale istanza restituire
public class CustomerRepository {
    public Customer findById(String id) {
        if (id == null || id.isBlank()) {
            return new NullCustomer();
        }
        // Cerca nel database...
        Customer customer = databaseLookup(id);
        return customer != null ? customer : new NullCustomer();
    }
}

// Utilizzo: nessun null check
public class OrderService {
    private final CustomerRepository customerRepository;

    public void processOrder(String customerId, Order order) {
        Customer customer = customerRepository.findById(customerId);
        // Non serve controllare se customer e null
        double total = order.getTotal() * (1 - customer.getDiscountRate());
        System.out.println("Order for " + customer.getName() + ": $" + total);
    }
}
```

L'utilizzo di `NullCustomer` elimina la necessita di controlli `if (customer != null)` in tutto il codice. Il comportamento di default e centralizzato in una classe.

### ❌ Cattivo esempio

```java
public class OrderService {
    private final CustomerRepository customerRepository;

    public void processOrder(String customerId, Order order) {
        Customer customer = customerRepository.findById(customerId);

        // Null check ripetuto dappertutto
        if (customer != null) {
            double discount = 0;
            if (customer.isActive()) {
                discount = customer.getDiscountRate();
            }
            double total = order.getTotal() * (1 - discount);
            System.out.println("Order for " + customer.getName() + ": $" + total);
        } else {
            // Default per cliente sconosciuto
            System.out.println("Order for Unknown: $" + order.getTotal());
        }
    }

    public void sendNewsletter(String customerId) {
        Customer customer = customerRepository.findById(customerId);
        if (customer != null && customer.isActive()) {
            // Invia newsletter
        }
        // Ancora logica di default ripetuta
    }
}
```

Ogni metodo che usa `Customer` deve ripetere il null check e la logica di default. Se il comportamento di default cambia, ogni metodo deve essere modificato individualmente.

## Checklist

- [ ] I null check sono stati eliminati dal codice cliente?
- [ ] La Special Case class implementa la stessa interfaccia della classe normale?
- [ ] La Special Case class non lancia eccezioni?
- [ ] I valori di default sono centralizzati nella Special Case class?
- [ ] La factory restituisce automaticamente la Special Case quando necessario?
- [ ] La Special Case class e mantenuta in sync con l'interfaccia?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[exceptions-over-error-codes|Exceptions Over Error Codes]] | IMPLEMENTS | Special Case restituisce un oggetto neutro invece di lanciare eccezioni o restituire null |
| [[error-handling|Error Handling]] | RELATED_TO | Special Case è una strategia alternativa di gestione degli errori |
| [[factory-pattern|Factory Pattern]] | correlato | Factory decide quando restituire una Special Case |
| [[single-responsibility-principle|Single Responsibility Principle]] | supporta | Special Case incapsula la responsabilita del caso limite |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 7 | 115+ | Error handling and null -- Special Case pattern |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
