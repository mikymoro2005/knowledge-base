---
dg-publish: true
graph-id: "spaghetti-code"
category: "anti-pattern"
tags: [anti-pattern, clean-code]
created: 2026-06-29
---

# Spaghetti Code

> **Categoria**: anti-pattern
> **Priorita**: CRITICAL
> **ID Grafo**: `spaghetti-code`

---

## Descrizione

Code with no discernible structure, tangled control flow, and complex dependencies between components. Symptoms include deeply nested if/else chains, goto-like jumps, functions that take many parameters, and a lack of clear separation of concerns. Spaghetti code is extremely difficult to maintain, test, and extend.

## Quando usarlo (riconoscerlo)

- When control flow jumps back and forth with no clear structure
- When deeply nested conditionals (3+ levels) are present
- When methods have more than 5-7 parameters
- When a single method mixes multiple levels of abstraction
- When global mutable state is used extensively
- When it is difficult to describe the flow of execution verbally

## Quando NON usarlo (contestualizzare)

- Spaghetti code is never a desired design outcome -- it is an anti-pattern to be refactored
- In extremely time-critical code sections, some optimization may sacrifice structure, but this should be isolated and documented

## Vantaggi

- There are no advantages. Any appearance of "speed of writing" is offset by the massive cost of maintenance and debugging.

## Svantaggi

- Extremely difficult to understand and follow the execution flow
- High bug density due to complex state interactions and edge cases
- Impossible to unit test effectively
- Very difficult to refactor or extend without introducing new bugs
- Strong coupling between all parts of the system

## Regole

1. Methods should be small (under 20 lines ideally) -- extract logic into named helper methods
2. Nesting should not exceed two levels of depth -- use early returns and guard clauses
3. Methods should have at most 3 parameters (or fewer) -- use parameter objects if needed
4. Each method should operate at a single level of abstraction
5. Do not use goto or equivalent control flow constructs

## Best Practices

- Extract conditionals into well-named Boolean methods
- Use guard clauses to handle edge cases early and reduce nesting
- Apply the Extract Method refactoring aggressively
- Keep functions pure (no side effects) where possible
- Introduce layers of abstraction to separate concerns
- Use immutable data structures to reduce state complexity
- Follow the "single level of abstraction" principle (SLAP)

## Errori comuni

- Using flags and boolean parameters to control flow within a method
- Writing "arrow code" (nested if/else that triangulates toward the right side of the screen)
- Mixing business logic with presentation, I/O, and error handling in one method
- Modifying global or shared state across methods
- Using exceptions for regular control flow

## Esempi

### ❌ Cattivo esempio

```java
public void processOrder(Order order, User user, boolean isPremium,
                          boolean sendEmail, boolean applyDiscount,
                          String discountCode, Logger logger) {
    if (order != null) {
        if (user != null) {
            if (user.isActive()) {
                double total = 0;
                for (Item item : order.getItems()) {
                    if (item.isAvailable()) {
                        total += item.getPrice();
                        if (applyDiscount && discountCode != null) {
                            if ("SAVE10".equals(discountCode)) {
                                total *= 0.9;
                            } else if ("SAVE20".equals(discountCode)) {
                                total *= 0.8;
                            } else {
                                logger.log("Unknown code: " + discountCode);
                            }
                        }
                        if (isPremium) {
                            total *= 0.95;
                        }
                    } else {
                        logger.log("Item unavailable: " + item.getId());
                    }
                }
                order.setTotal(total);
                if (sendEmail) {
                    // Costruzione e invio email inline
                }
            } else {
                logger.log("User inactive");
            }
        } else {
            logger.log("User null");
        }
    } else {
        logger.log("Order null");
    }
}
```

Questo metodo ha 6 parametri, 4 livelli di annidamento, mischia logica di business, validazione e logging, rendendo impossibile seguirne il flusso.

### ✅ Buon esempio

```java
public void processOrder(Order order, User user, ProcessOrderRequest request) {
    validateOrderRequest(order, user);

    double total = calculateTotal(order, request);
    order.setTotal(total);

    sendConfirmationIfNeeded(order, user, request);
}

private void validateOrderRequest(Order order, User user) {
    if (order == null) {
        throw new IllegalArgumentException("Order must not be null");
    }
    if (user == null || !user.isActive()) {
        throw new IllegalArgumentException("User must be active");
    }
}

private double calculateTotal(Order order, ProcessOrderRequest request) {
    double total = order.getItems().stream()
            .filter(Item::isAvailable)
            .mapToDouble(Item::getPrice)
            .sum();
    total = applyDiscounts(total, request);
    return applyPremiumMultiplier(total, request);
}
```

Ogni metodo ha un livello di astrazione coerente, parametri limitati, nessun annidamento profondo e una responsabilita chiara.

## Checklist

- [ ] Ogni metodo ha meno di 20 righe?
- [ ] L'annidamento massimo e di 2 livelli?
- [ ] Non ci sono flag booleani che controllano il flusso?
- [ ] Ogni metodo ha al massimo 3 parametri?
- [ ] Il codice puo essere letto dall'alto verso il basso senza salti mentali?
- [ ] Non ci sono variabili globali/modificabili condivise?
- [ ] Ogni metodo opera a un singolo livello di astrazione?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | complementare | Applicare SRP previene il codice spaghetti |
| [[kiss|KISS]] | complementare | KISS aiuta a mantenere il codice semplice e strutturato |
| [[god-object|God Object]] | correlato | God Object e codice spaghetti spesso coesistono |
| [[cohesion|Cohesion]] | complementare | Alta coesione previene la struttura disordinata |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 3 | 35+ | Functions should be small and do one thing |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
