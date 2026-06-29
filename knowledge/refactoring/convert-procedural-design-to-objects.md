---
dg-publish: true
graph-id: "convert-procedural-design-to-objects"
category: "refactoring"
tags: [refactoring]
created: 2026-06-29
---

# Convert Procedural Design To Objects

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `convert-procedural-design-to-objects`

---

## Descrizione

Transform procedural code (separated data and behavior) into object-oriented design (data and behavior together). Big refactoring for legacy procedural systems. Ch.12

## Quando usarlo

See Markdown file.

## Quando NON usarlo

See Markdown file.

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
// DOPO: polimorfismo invece di switch
public abstract class Employee {
    public abstract double calculatePay();
}

public class Engineer extends Employee {
    public double calculatePay() { return monthlySalary; }
}

public class Manager extends Employee {
    private double bonus;
    public double calculatePay() { return monthlySalary + bonus; }
}

public class SalesPerson extends Employee {
    private double commission;
    public double calculatePay() { return monthlySalary + commission; }
}

// Client: nessuno switch, nessun instanceof
public double calculatePay(Employee e) { return e.calculatePay(); }
```

### ❌ Cattivo esempio

```java
// PRIMA: switch sparsi ovunque -> ogni nuovo tipo richiede modifiche a N file
public double calculatePay(Employee e) {
    switch (e.getType()) {
        case ENGINEER: return e.getMonthlySalary();
        case MANAGER:  return e.getMonthlySalary() + e.getBonus();
        case SALES:    return e.getMonthlySalary() + e.getCommission();
        default: throw new IllegalArgumentException();
    }
}
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring | 1-12 | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
