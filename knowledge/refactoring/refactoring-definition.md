---
---

# Refactoring Defined

> **Categoria**: refactoring
> **Priorità**: CRITICAL
> **ID Grafo**: `refactoring-definition`

---

## Descrizione

Refactoring is the process of changing a software system in such a way that it does not alter the external behavior of the code yet improves its internal structure. It is disciplined cleanup that minimizes bugs by taking small, behavior-preserving steps whose cumulative effect radically improves design. Refactoring is the opposite of software decay — "improving the design after it has been written." It is NOT adding features, NOT rewriting from scratch, and NOT debugging. Each refactoring is a small transformation that preserves observable behavior while improving the structure.

## Quando usarlo

- Before adding new features to existing code to make the change easier
- When code has duplication, poor naming, or long methods that hinder understanding
- When fixing bugs — refactor first to make the bug obvious
- During code review when you identify structural problems
- As a continuous practice integrated into the development workflow
- When you need to understand legacy code — refactor as you read

## Quando NON usarlo

- When the code is working correctly and you have no immediate need to change it
- When the deadline is too close and the risk outweighs the benefit
- When rewriting from scratch is genuinely more cost-effective (rare)
- When you lack adequate test coverage to verify behavior preservation
- When the code is scheduled for replacement in the near future
- When the team is not familiar with refactoring techniques and lacks supervision

## Vantaggi

- Improves code readability and maintainability over time
- Reduces the cost of future changes by keeping the design clean
- Makes bugs more visible and easier to fix
- Accelerates development velocity in the medium to long term
- Preserves the existing behavior, reducing regression risk
- Builds a shared understanding of the codebase within the team

## Svantaggi

- Provides no immediate business value visible to stakeholders
- Requires discipline and practice to execute safely
- Demands solid automated test coverage as a precondition
- Can introduce regressions if steps are not small enough
- May feel unproductive compared to writing new features
- Requires team buy-in to be effective at scale

## Regole

1. Each refactoring step must be small enough that it cannot possibly break anything visible.
2. Never refactor without having a solid suite of automated tests that verify the behavior.
3. Run the tests after every single refactoring step — if they fail, revert the last change.
4. Refactor only when you need to understand or modify the code — never refactor for its own sake.
5. Keep refactoring and adding features in separate commits.

## Best Practices

- Always wear the "refactoring hat" consciously — do not mix with adding features in the same step.
- Use a checklist of code smells (duplication, long methods, large classes) to guide your refactoring.
- Commit or checkpoint before each refactoring step so you can easily revert.
- Start with the most painful code first — the areas you find hardest to understand.
- Pair or mob when refactoring critical or complex sections.
- Integrate refactoring into your definition of done — "leave the code cleaner than you found it."

## Errori comuni

- Refactoring and adding features in the same edit, making changes hard to review and revert.
- Taking steps that are too large, increasing the risk of hidden behavior changes.
- Skipping tests — "it's just a small rename" — leading to accidental breakage.
- Gold-plating: over-refactoring code that works fine and won't need changes.
- Renaming widely-used symbols without updating all references.
- Refactoring public APIs without deprecation strategies.

## Esempi

### ✅ Buon esempio

```java
// BEFORE: Duplicated code for discount calculation
public double computeTotal(Order order, Customer customer) {
    double total = order.getItems().stream()
            .mapToDouble(Item::getPrice)
            .sum();
    if (customer.isPremium()) {
        total = total * 0.90; // 10% premium discount
    }
    if (order.getItems().size() > 10) {
        total = total * 0.95; // 5% bulk discount
    }
    return total;
}

// AFTER: Extract method for discount logic
public double computeTotal(Order order, Customer customer) {
    double total = order.getItems().stream()
            .mapToDouble(Item::getPrice)
            .sum();
    return applyDiscounts(total, order, customer);
}

private double applyDiscounts(double total, Order order, Customer customer) {
    if (customer.isPremium()) {
        total = applyPremiumDiscount(total);
    }
    if (order.getItems().size() > 10) {
        total = applyBulkDiscount(total);
    }
    return total;
}

private double applyPremiumDiscount(double total) {
    return total * 0.90;
}

private double applyBulkDiscount(double total) {
    return total * 0.95;
}
```

The refactoring extracts discount logic into small, well-named methods. Each method has a single responsibility, and the original method remains readable at a single level of abstraction. Tests pass before and after each extraction.

### ❌ Cattivo esempio

```java
// Refactoring mixed with feature addition — dangerous and unreviewable
public double computeTotal(Order order, Customer customer, boolean isHoliday) {
    double total = 0;
    // Added holiday logic (new feature) AND restructured loops (refactoring) in same method
    for (Item item : order.getItems()) {
        total += item.getPrice();
        if (isHoliday && item.isGiftEligible()) {
            total += item.getGiftWrapPrice(); // new feature
        }
    }
    // Renamed variable from prevTotal to runningTotal (refactoring)
    double runningTotal = total;
    if (customer.isPremium()) {
        runningTotal = runningTotal * 0.85; // changed discount from 10% to 15% (behavior change!)
    }
    return runningTotal;
}
```

The developer mixed a new feature (holiday gift wrap) with refactoring (loop restructuring, variable rename) and accidentally changed the discount rate. Because the change bundles behavior preservation with behavior modification, the test suite cannot distinguish intentional from accidental changes.

## Checklist

- [ ] The code does not have adequate test coverage — refactoring cannot proceed safely.
- [ ] Each refactoring step preserves behavior — tests pass before and after.
- [ ] Refactoring and feature additions are in separate commits.
- [ ] I am wearing the correct hat — I know if I am refactoring or adding function.
- [ ] No public API has been broken without a deprecation path.
- [ ] The refactoring makes the next change easier, not harder.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[two-hats|Two Hats]] | prerequisite | You must consciously separate refactoring from adding function |
| [[self-testing-code|Self-Testing Code]] | prerequisite | Refactoring requires a solid test suite |
| [[technical-debt|Technical Debt]] | consequence | Unfinished refactoring creates technical debt |
| [[bad-smells|Bad Smells]] | guidance | Code smells tell you where to refactor |
| [[rule-of-three|Rule of Three]] | rule | When to decide to refactor |
| [Boy Scout Rule]() | practice | Leave the code cleaner than you found it |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler) | Ch. 1 | p. 50 | Definition and first example |
| Refactoring (Fowler) | Ch. 2 | p. 55-57 | Principles of refactoring |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
