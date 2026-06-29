---
dg-publish: true
graph-id: "technical-debt"
category: "concept"
tags: [concept, refactoring]
created: 2026-06-29
---

# Technical Debt

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `technical-debt`

---

## Descrizione

Technical debt is a concept introduced by Ward Cunningham: unfinished refactoring or suboptimal code is like going into financial debt. Most companies need some debt to function — you take shortcuts to meet deadlines. But debt requires interest payments: the extra cost of maintenance, debugging, and development slowdown caused by complex or messy code. If the interest payments become too great, the team is overwhelmed. Refactoring pays down technical debt. Close to a deadline, it is acceptable to accumulate some debt intentionally; after the release, the debt must be paid down by refactoring.

## Quando usarlo

- When explaining to stakeholders why development velocity is slowing down
- When deciding whether to take a shortcut to meet a deadline
- After a release, to justify a refactoring sprint to pay down accumulated debt
- When onboarding new team members who wonder why the codebase is messy
- When prioritizing technical improvements in the backlog
- When assessing the health of a legacy codebase

## Quando NON usarlo

- As an excuse to write consistently poor code — debt should be intentional and tracked
- When the "debt" is actually bad design that has no plan for repayment
- When stakeholders have no understanding or tolerance of the metaphor
- When the team lacks the discipline to ever pay down the debt
- When the interest rate is already crippling — stop adding debt and refactor first

## Vantaggi

- Provides a business-friendly metaphor for code quality and refactoring
- Helps prioritize technical work using financial language (interest, principal)
- Makes the cost of shortcuts visible and measurable
- Justifies timeboxed refactoring sprints after releases
- Enables intentional, strategic decisions about when to cut corners
- Frames refactoring as an investment rather than a cost

## Svantaggi

- The metaphor can be over-extended or misapplied in ways that confuse
- "Principal" and "interest" are subjective and hard to measure precisely
- Some stakeholders may see it as permission to always take shortcuts
- Without tracking, debt accumulates invisibly and becomes unmanageable
- Interest payments compound — late debt is exponentially more expensive
- Not all messy code is "debt" — some is just bad code that should never have been written

## Regole

1. Always track technical debt explicitly — use a backlog, ticket, or debt log.
2. Every shortcut taken must have a corresponding plan for repayment.
3. Pay down debt after every release before adding new features.
4. Measure interest payments: track time lost to bugs, slow builds, and difficult changes.
5. If debt exceeds 20% of development capacity, stop adding features and refactor.
6. Distinguish between intentional debt (strategic shortcut) and unintentional mess (bad practice).

## Best Practices

- Maintain a separate "Technical Debt" section in your issue tracker with estimated effort.
- Use code quality metrics (complexity, duplication, test coverage) to quantify debt.
- Dedicate a fixed percentage of each sprint (10-20%) to debt reduction.
- Link debt items to specific code areas so they can be addressed during feature work.
- Visualize debt with a chart showing principal vs interest over time.
- When adding debt, document the shortcut and the conditions for repayment in a code comment.
- Refactor the highest-interest debt first — the code that hurts development most.

## Errori comuni

- Accumulating debt without tracking it — it becomes invisible and permanent.
- Assuming all debt can be paid later — some shortcuts create structural problems that make future refactoring impossible.
- Refactoring low-interest debt (cosmetic issues) while high-interest debt (architectural problems) remains.
- Using "technical debt" as a buzzword to avoid accountability for poor design decisions.
- Failing to communicate to stakeholders that debt incurs compounding interest.
- Taking on debt right before a release, then skipping the repayment phase.
- Treating all debt equally — not distinguishing between manageable debt and bankruptcy.

## Esempi

### ✅ Buon esempio

```java
// Intentional, tracked technical debt with repayment plan
// TODO-DEBT-2026-06: Hardcoded tax rate — needs to be configurable.
// Debt: Adding a new country requires code change.
// Repayment: When we have 3+ countries, extract to configuration.
// Estimated interest: 15 minutes per new country.
public class TaxCalculator {
    private static final BigDecimal TAX_RATE = new BigDecimal("0.08");

    public BigDecimal calculate(BigDecimal amount) {
        return amount.multiply(TAX_RATE);
    }
}

// Debt tracking in the issue tracker:
// DEBT-123: TaxRate should be configurable per country
// Type: Intentional shortcut
// Principal: 2 hours to extract to configuration
// Interest: 15 min per new country (currently 0, 2 countries planned next quarter)
// Repayment trigger: Add config when 3rd country is added
```

The debt is intentional, documented in code, tracked in the issue tracker with principal and interest estimated, and has a clear repayment trigger. The team knows exactly when and why to pay it back.

### ❌ Cattivo esempio

```java
// Unintentional mess disguised as "technical debt"
public class PaymentProcessor {
    private Connection conn; // Should be injected, not created here

    public PaymentProcessor() {
        // Hardcoded database connection — debt without tracking
        try {
            conn = DriverManager.getConnection(
                "jdbc:mysql://localhost:3306/payments", "root", "password");
        } catch (SQLException e) {
            throw new RuntimeException(e);
        }
    }

    public void process(Order order) {
        // 300-line method with no tests
        // Swallowing exceptions
        try {
            // ... complex payment logic ...
        } catch (Exception e) {
            System.err.println("Error: " + e); // Silent failure
        }
    }
}
```

This code has multiple problems: hardcoded connection credentials, no dependency injection, a 300-line method, swallowed exceptions, and no tests. Calling this "technical debt" is misleading — it is poor design that should be fixed immediately, not debt with a planned repayment schedule. There is no tracking, no estimated interest, and no plan to repay.

## Checklist

- [ ] Every shortcut taken is documented with the reason and repayment plan.
- [ ] Technical debt is tracked in the issue tracker with estimated principal and interest.
- [ ] A fixed percentage of each sprint (10-20%) is dedicated to debt reduction.
- [ ] The highest-interest debt is addressed first.
- [ ] Debt is distinguished from plain bad code — bad code is fixed immediately.
- [ ] Stakeholders understand the debt metaphor and the need for repayment.
- [ ] After each release, debt is paid down before new features are added.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[refactoring-definition|Refactoring Defined]] | solution | Refactoring is how you pay down technical debt |
| [[two-hats|Two Hats]] | practice | Paying debt requires the refactoring hat |
| [[self-testing-code|Self-Testing Code]] | prerequisite | Tests make debt repayment safe |
| [[bad-smells|Bad Smells]] | detection | Code smells measure interest payments |
| [[rule-of-three|Rule of Three]] | prevention | Following the rule prevents unnecessary debt |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler) | Ch. 2 | p. 62 | Ward Cunningham's debt metaphor |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
