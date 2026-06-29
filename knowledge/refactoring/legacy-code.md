# Legacy Code

> **Categoria**: refactoring
> **Priorità**: CRITICAL
> **ID Grafo**: `legacy-code`

---

## Descrizione

Legacy code is code without tests. This definition, coined by Michael Feathers in *Working Effectively with Legacy Code*, shifts the focus from age to testability. Code that lacks a safety net of automated tests is legacy code regardless of when it was written. The core insight is that without tests you cannot confidently change code, making the first step in any legacy code intervention to get the code under test. Legacy code is not defined by its age, language, or architecture — it is defined by the absence of a regression test suite that gives you confidence to modify behavior.

## Quando usarlo

- When inheriting a codebase with no existing unit or integration tests
- Before making any behavioral change to an untested class or method
- When estimating effort for a legacy code project — factor in test creation time
- When a class is over 500 lines and has zero test coverage (identify it as legacy to prioritize refactoring)
- When onboarding onto a team with a long-lived production system lacking automated checks
- When the cost of change feels high due to fear of breaking something — the absence of tests is the root cause

## Quando NON usarlo

- Do not call all old code "legacy" — well-tested code that has existed for years is not legacy under this definition
- Do not use the term dismissively — legacy code is not inherently bad code; it is simply code without tests
- Do not conflate "legacy" with "needs rewriting" — many legacy systems can be safely evolved by adding tests and refactoring incrementally
- Avoid using the definition to block all change until 100% coverage is achieved — the goal is targeted testing at change points

## Vantaggi

- Provides an objective, test-based definition rather than subjective age-based judgment
- Reframes the problem from "rewrite everything" to "add tests incrementally"
- Reduces fear when modifying unfamiliar code by prioritizing safety nets
- Aligns teams on a clear first step: before changing code, make sure it is tested
- Encourages a culture of testing and continuous improvement

## Svantaggi

- Can be weaponized in team discussions to denigrate all existing code
- May create analysis paralysis if teams strive for perfect coverage before any change
- Does not address architectural problems that make code inherently hard to test
- Requires discipline to add tests retroactively, which can feel slower in the short term
- The definition may oversimplify — some code has tests but is still brittle and hard to change

## Regole

1. NEVER change untested code without first writing characterization tests that capture current behavior
2. ALWAYS identify change points before writing tests — test only what you need to change and its dependencies
3. Each modification to a legacy class must be prefaced by creating a test seam or dependency break
4. Legacy code should be treated with the "boy scout rule" — leave it slightly better tested than you found it

## Best Practices

- Start with the smallest, most localized change and test that specific area first
- Use characterization tests to document current behavior before modifying anything
- Break dependencies incrementally — extract one interface at a time rather than refactoring wholesale
- Work in short feedback loops: identify a change point, write a test, break the dependency, make the change
- Keep the original code path intact — add new code alongside old code before removing dead paths
- Commit tested changes frequently; each commit should move the test coverage needle

## Errori comuni

- Attempting a large refactoring of legacy code without any test coverage
- Writing perfect, beautiful tests instead of pragmatic characterization tests that capture actual behavior
- Trying to achieve 100% coverage across the entire codebase before making any changes
- Throwing away legacy code and rewriting from scratch without understanding the existing behavior
- Renaming or reformatting large swaths of legacy code during a behavioral change, burying the real diff

## Esempi

### ✅ Buon esempio

Identify a legacy class, write a characterization test before any change:

```java
// Legacy class with no tests — 1000 lines of transaction processing
public class TransactionProcessor {
    private AccountRepository accountRepo;
    private Ledger ledger;

    public void process(Transaction tx) {
        // Hundreds of lines of conditional logic, error handling,
        // database updates, and logging — no tests exist
        if (tx.getType() == TransactionType.DEPOSIT) {
            Account acct = accountRepo.findById(tx.getAccountId());
            acct.deposit(tx.getAmount());
            if (tx.getAmount() > 10000) {
                ledger.flagForReview(tx);
            }
        } else if (tx.getType() == TransactionType.WITHDRAWAL) {
            // ... more logic
        }
        // ... many more branches
    }
}

// First step: write a characterization test that documents current behavior
public class TransactionProcessorTest {
    @Test
    public void process_depositUnderThreshold_doesNotFlagForReview() {
        TransactionProcessor processor = new TransactionProcessor();
        // Break dependency to inject test doubles
        processor.setAccountRepo(mockAccountRepo());
        processor.setLedger(mockLedger());

        Transaction tx = new Transaction(TransactionType.DEPOSIT, 5000);
        processor.process(tx);

        verify(mockLedger, never()).flagForReview(any());
    }
}
```

This is a good approach because it starts with a test that captures actual behavior before modifying the processor.

### ❌ Cattivo esempio

Rewriting the legacy TransactionProcessor entirely without tests:

```java
// Bad approach: complete rewrite with no tests documenting existing behavior
public class ModernTransactionProcessor {
    // Entirely new implementation
    // Original had subtle edge cases — all lost in rewrite
    public void process(TransactionEvent event) {
        // New logic that might not match existing behavior
    }
}

// No characterization tests — production behavior silently changes
// No way to know if the new processor handles edge cases correctly
```

This is dangerous because existing behavior is not documented, edge cases are lost, and there is no safety net to verify the rewrite matches production behavior.

## Checklist

- [ ] Have I identified all untested classes related to my change?
- [ ] Have I written at least one characterization test before modifying code?
- [ ] Have I broken dependencies sufficiently to get the code under test?
- [ ] Have I verified the characterization test fails without my change and passes with it?
- [ ] Have I left the code slightly better tested than I found it?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Characterization Tests](characterization-tests.md) | prerequisite | Tests that document actual current behavior before change |
| [Legacy Change Algorithm](legacy-change-algorithm.md) | extends | The step-by-step process for safely changing legacy code |
| [Seam Model](seam-model.md) | prerequisite | How to alter behavior without editing code at the change point |
| [Sprout Method](sprout-method.md) | technique | Add new feature by writing a clean new method alongside old code |
| [Effect Analysis](effect-analysis.md) | relates | Technique for understanding what code does by tracing effects |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Working Effectively with Legacy Code | 1 | 3-7 | Definition: "legacy code is code without tests" |
| Working Effectively with Legacy Code | 2 | 15-22 | The legacy code change algorithm and mindset |
| Working Effectively with Legacy Code | 25 | 295-310 | Summary of dependency-breaking techniques |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
