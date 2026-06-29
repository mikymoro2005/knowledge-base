---
dg-publish: true
graph-id: "factory-pattern"
category: "pattern"
tags: [pattern, clean-code, domain-driven-design-(evans)]
created: 2026-06-29
---

# Factory Pattern

> **Categoria**: pattern
> **Priorita**: HIGH
> **ID Grafo**: `factory-pattern`

---

## Descrizione

Creates objects without exposing the creation logic to the caller. Used to hide switch/if-else chains that create polymorphic objects. The factory uses a switch or mapping to create the appropriate concrete instance, which is then used polymorphically by the client. The switch is buried in the factory and never repeated elsewhere in the codebase.

## Quando usarlo

- When a class cannot anticipate the type of objects it needs to create
- When a class wants its subclasses to specify the objects it creates
- When creation logic involves conditional logic (switch/if-else) based on type or configuration
- When creation logic is complex and should be centralized rather than duplicated
- When you need to encapsulate object creation to comply with the Dependency Inversion Principle

## Quando NON usarlo

- When a simple constructor call suffices and no conditional logic is needed
- When the number of object types is small and unlikely to change
- When using a DI container that already handles object creation wiring
- When the factory would require modification for every new type (violating OCP) -- prefer registration-based factories or reflective approaches

## Vantaggi

- Centralizes object creation logic in one place
- Eliminates duplication of switch/if-else chains across the codebase
- Allows the client to depend on abstractions rather than concrete classes
- Makes it easy to add new types (one new class + one factory update or registration)
- Supports the Open-Closed Principle when combined with registration mechanisms

## Svantaggi

- Adds an extra class to the design
- Can become a God Object if it grows too large
- May be overkill for simple object creation
- The factory itself may need modification when new types are added (simple factory variant)

## Regole

1. The switch/if-else that creates polymorphic objects should appear in one place: the factory
2. The factory should return an abstraction (interface or abstract class), not a concrete type
3. The factory should never be duplicated -- if you need similar creation logic elsewhere, reuse the same factory
4. Adding a new product type should require: (a) a new concrete class, (b) a registration or case in the factory
5. The client code should never use 'instanceof' or type checks after receiving an object from the factory

## Best Practices

- Prefer a registry/map-based factory over a switch when types are added frequently
- Use a static factory method for simple creation logic within the same class
- Parameterize the factory with an enum, string, or class token for type selection
- Consider Abstract Factory when families of related products need to be created
- Combine Factory with Dependency Injection: inject the factory, not the concrete types

## Errori comuni

- Putting a switch statement in client code instead of a factory
- Having multiple factories with overlapping creation logic (duplication)
- Returning concrete types from the factory instead of abstractions
- Not using the factory consistently, leaving some creation logic scattered across the codebase
- Making the factory depend on concrete classes that violate DIP

## Esempi

### ✅ Buon esempio

```java
// Interfaccia polimorfica
public interface Employee {
    double calculatePay();
}

public class HourlyEmployee implements Employee {
    private final double hoursWorked;
    private final double hourlyRate;

    public HourlyEmployee(double hoursWorked, double hourlyRate) {
        this.hoursWorked = hoursWorked;
        this.hourlyRate = hourlyRate;
    }

    @Override
    public double calculatePay() {
        return hoursWorked * hourlyRate;
    }
}

public class SalariedEmployee implements Employee {
    private final double annualSalary;

    public SalariedEmployee(double annualSalary) {
        this.annualSalary = annualSalary;
    }

    @Override
    public double calculatePay() {
        return annualSalary / 12;
    }
}

// Factory centralizzata
public class EmployeeFactory {
    public Employee create(String type, Map<String, Double> params) {
        return switch (type) {
            case "hourly" -> new HourlyEmployee(
                    params.get("hoursWorked"), params.get("hourlyRate"));
            case "salaried" -> new SalariedEmployee(
                    params.get("annualSalary"));
            default -> throw new IllegalArgumentException("Unknown type: " + type);
        };
    }
}

// Utilizzo: il client usa l'interfaccia polimorfica
public class PayrollService {
    private final EmployeeFactory factory;

    public PayrollService(EmployeeFactory factory) {
        this.factory = factory;
    }

    public void processPayroll(String type, Map<String, Double> params) {
        Employee employee = factory.create(type, params);
        double pay = employee.calculatePay();
        System.out.println("Pay: " + pay);
    }
}
```

Il switch statement esiste solo nella factory. Il client usa l'interfaccia `Employee` polimorficamente. Aggiungere un nuovo tipo di impiegato richiede una nuova classe e un nuovo case nella factory.

### ❌ Cattivo esempio

```java
// Switch duplicato in ogni metodo
public class PayrollService {
    public void processPayroll(String type, Map<String, Double> params) {
        double pay;
        switch (type) {
            case "hourly":
                pay = params.get("hoursWorked") * params.get("hourlyRate");
                break;
            case "salaried":
                pay = params.get("annualSalary") / 12;
                break;
            default:
                throw new IllegalArgumentException("Unknown type");
        }
        System.out.println("Pay: " + pay);
    }

    public void printDetails(String type, Map<String, Double> params) {
        switch (type) { // Stesso switch duplicato!
            case "hourly":
                System.out.println("Hourly: " + params.get("hoursWorked") + " hours");
                break;
            case "salaried":
                System.out.println("Salary: " + params.get("annualSalary"));
                break;
        }
    }
}
```

Lo switch per discriminare il tipo e duplicato in ogni metodo. Aggiungere un nuovo tipo richiede modifiche in tutti i metodi.

## Checklist

- [ ] La factory centralizza tutta la logica di creazione di oggetti polimorfici?
- [ ] Non ci sono switch/if-else di tipo nei client della factory?
- [ ] La factory restituisce un'interfaccia/astrazione?
- [ ] Aggiungere un nuovo tipo richiede modifiche in un solo punto (o due)?
- [ ] Il codice client non usa `instanceof` dopo aver ricevuto un oggetto dalla factory?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[dependency-inversion-principle|Dependency Inversion Principle]] | IMPLEMENTS | factory-pattern incapsula la creazione di oggetti, invertendo la dipendenza verso le astrazioni |
| [[open-closed-principle|Open Closed Principle]] | IMPLEMENTS | factory-pattern permette di estendere il sistema con nuovi prodotti senza modificare il codice esistente |
| [[factory-method|Factory Method]] | RELATED_TO | Factory Method è una specializzazione del Factory Pattern |
| [[open-closed-principle|Open-Closed Principle]] | supporta | Factory aiuta a rispettare OCP centralizzando la creazione |
| [[dependency-inversion-principle|Dependency Inversion Principle]] | supporta | Factory permette al client di dipendere da astrazioni |
| [[single-responsibility-principle|Single Responsibility Principle]] | supporta | La factory ha la singola responsabilita di creare oggetti |
| [[special-case-pattern|Special Case Pattern]] | correlato | Special Case puo essere usato con Factory per casi limite |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 3 | 35+ | Switch statements should be buried in a factory |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
