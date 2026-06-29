---
dg-publish: true
graph-id: "rule-of-three"
category: "principle"
tags: [principle, refactoring]
created: 2026-06-29
---

# Rule of Three

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `rule-of-three`

---

## Descrizione

The Rule of Three guides when to refactor duplicated code: "The first time you do something, you just do it. The second time you do something similar, you wince at the duplication but do it anyway. The third time you do something similar, you refactor." Three strikes and you refactor. The rule provides a practical threshold for deciding when duplication warrants generalization versus when it should be tolerated to avoid premature abstraction.

## Quando usarlo

- When you encounter the same pattern, logic, or code block for the third time
- When deciding whether to create a reusable abstraction from duplicated code
- When a junior developer asks, "Should I make this a shared method?"
- During code review when you see the same logic appearing in multiple places
- When estimating the effort to generalize versus the cost of leaving duplication
- When the cost of change is growing linearly with each new occurrence

## Quando NON usarlo

- When the first occurrence already violates a standard or security constraint — fix immediately
- When the duplication is accidental (copy-paste error) — fix on first sight
- When the three occurrences differ in fundamental ways that make a common abstraction contrived
- When the domain concepts are distinct even though the code looks similar
- When the duplication involves a trivial one-liner (e.g., `x.isEmpty()` repeated)
- When premature generalization is more costly than the duplication itself

## Vantaggi

- Prevents premature abstraction — you wait until you understand the pattern
- Provides a clear, memorable rule that anyone on the team can apply
- Balances pragmatism with improvement — you do not refactor everything immediately
- Avoids speculative generality ("we might need this someday")
- Lets patterns reveal themselves naturally through repetition
- Reduces decision fatigue — the rule answers "should I refactor this now?"

## Svantaggi

- The exact threshold (three) is arbitrary and may not fit every situation
- Some critical duplication (e.g., security validation) should never reach three occurrences
- Can be gamed — developers who dislike a method might write it twice just to refactor on the third
- Does not account for the severity of duplication (a repeated SQL query vs a repeated comment)
- May encourage "wait and see" when the pattern is already obvious after two occurrences
- Exceptions exist where even two occurrences justify refactoring (e.g., complex business logic)

## Regole

1. First occurrence: write it directly without abstraction — do the simplest thing that works.
2. Second occurrence: note the duplication, consider if the two cases are truly the same, but keep the duplication.
3. Third occurrence: refactor into a shared abstraction — extract method, extract class, or introduce a utility.
4. Before refactoring on the third occurrence, verify the three cases actually share the same intent, not just coincidental similarity.
5. If the three cases differ meaningfully, consider keeping them separate even if the code looks similar.

## Best Practices

- Keep a mental or physical note of when you see duplication — track occurrences.
- Use code analysis tools (SonarQube, PMD, IDE inspections) to detect duplication that exceeds the threshold.
- Before refactoring, write tests that cover all three occurrences to verify behavior preservation.
- Name the abstraction after the common intent, not after the first use case.
- Prefer extracting a small, focused method over creating a complex abstraction.
- After extraction, verify that the new method is actually being used by all three callers.

## Errori comuni

- Extracting shared code after two occurrences when the third is already planned but the pattern is not fully understood.
- Forcing a common abstraction when the three occurrences only look similar by coincidence.
- Creating highly parameterized methods to handle edge cases from different occurrences.
- Renaming the first occurrence to match the new abstraction but breaking other callers.
- Forgetting to update the third occurrence to use the extracted abstraction.
- Using the Rule of Three to justify leaving security-critical duplication unaddressed.

## Esempi

### ✅ Buon esempio

```java
// FIRST occurrence — just do it
public BigDecimal calculateTotalForElectronicsOrder(Order order) {
    BigDecimal subtotal = order.getItems().stream()
            .map(Item::getPrice)
            .reduce(BigDecimal.ZERO, BigDecimal::add);
    BigDecimal tax = subtotal.multiply(new BigDecimal("0.08"));
    return subtotal.add(tax);
}

// SECOND occurrence — wince, but do it anyway
public BigDecimal calculateTotalForGroceryOrder(Order order) {
    BigDecimal subtotal = order.getItems().stream()
            .map(Item::getPrice)
            .reduce(BigDecimal.ZERO, BigDecimal::add);
    BigDecimal tax = subtotal.multiply(new BigDecimal("0.04"));
    return subtotal.add(tax);
}

// THIRD occurrence — refactor!
public BigDecimal calculateTotalForClothingOrder(Order order) {
    BigDecimal subtotal = order.getItems().stream()
            .map(Item::getPrice)
            .reduce(BigDecimal.ZERO, BigDecimal::add);
    BigDecimal tax = subtotal.multiply(new BigDecimal("0.06"));
    return subtotal.add(tax);
}

// REFACTORED — shared abstraction
public BigDecimal calculateTotal(Order order, BigDecimal taxRate) {
    BigDecimal subtotal = order.getItems().stream()
            .map(Item::getPrice)
            .reduce(BigDecimal.ZERO, BigDecimal::add);
    return subtotal.add(subtotal.multiply(taxRate));
}

// Usage
// calculateTotal(electronicsOrder, new BigDecimal("0.08"));
// calculateTotal(groceryOrder, new BigDecimal("0.04"));
// calculateTotal(clothingOrder, new BigDecimal("0.06"));
```

After the third occurrence, the pattern is clear: the difference is only the tax rate. A single method with a parameter replaces three nearly identical methods. The abstraction is natural and the parameter is meaningful.

### ❌ Cattivo esempio

```java
// FIRST occurrence
public void sendWelcomeEmail(User user) {
    String message = "Welcome " + user.getName() + "!";
    emailService.send(user.getEmail(), "Welcome", message);
}

// SECOND occurrence — two occurrences, but the developer decides to "be proactive"
public void sendPasswordResetEmail(User user, String token) {
    String message = "Reset code: " + token;
    emailService.send(user.getEmail(), "Password Reset", message);
}

// Premature refactoring after just TWO occurrences creates a contrived abstraction
public void sendEmail(User user, String subject, String messageTemplate,
                     Map<String, String> placeholders) {
    String message = messageTemplate;
    for (Map.Entry<String, String> entry : placeholders.entrySet()) {
        message = message.replace("{{" + entry.getKey() + "}}", entry.getValue());
    }
    emailService.send(user.getEmail(), subject, message);
}

// This abstraction is over-engineered for just two simple email cases.
// It introduces a template engine, map parameters, and string replacement
// that is harder to read and debug than the original two methods.
```

The developer generalized after only two occurrences, creating a template-based abstraction that is more complex than the duplication it replaces. After the third email type arrives, the template approach may not fit, and the abstraction must be redesigned again.

## Checklist

- [ ] The duplicated code appears at least three times before I generalize.
- [ ] All three occurrences share the same fundamental intent — not just coincidental similarity.
- [ ] I have tests covering all three occurrences before and after refactoring.
- [ ] The extracted abstraction is simpler than the sum of the duplicated blocks.
- [ ] The abstraction is named after the common concept, not the first use case.
- [ ] I updated all three callers to use the new shared code.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[refactoring-definition|Refactoring Defined]] | foundation | Refactoring preserves behavior while restructuring |
| [[two-hats|Two Hats]] | practice | Wear the refactoring hat when applying the rule |
| [[bad-smells|Bad Smells]] | guidance | Duplicated Code is the most obvious smell |
| [[technical-debt|Technical Debt]] | consequence | Duplication that is left too long grows interest |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler) | Ch. 2 | p. 61 | Rule of Three |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
