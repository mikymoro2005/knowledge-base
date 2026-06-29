# Characterization Tests

> **Categoria**: testing
> **Priorità**: HIGH
> **ID Grafo**: `characterization-tests`

---

## Descrizione

Characterization tests are tests that document the ACTUAL current behavior of code, not the desired behavior. They are written before modifying legacy code to create a safety net that captures what the code does today. Unlike TDD tests (which specify what SHOULD happen), characterization tests capture what IS happening. The process is: (1) Call the code with known inputs, (2) Observe the outputs, (3) Assert the output matches the observation. After writing characterization tests, you can confidently change the code and know immediately if behavior has changed.

## Quando usarlo

- Before modifying any legacy code that lacks tests
- When you inherit a codebase and need to understand what existing methods actually do
- When fixing a bug in untested code — first characterize the buggy behavior, then write a test that exposes the bug, then fix
- When refactoring code that has no tests — characterize first, refactor second
- When extracting a method or class from existing code — characterize the original, then verify the extracted version matches
- During a migration (e.g., moving from one library to another) — characterize the current behavior, migrate, and verify

## Quando NON usarlo

- When writing new code — use TDD instead (specify desired behavior before implementation)
- When the code already has comprehensive unit tests — no need to characterize what is already tested
- For trivial getters, setters, or simple POJOs — the effort outweighs the benefit
- When the observed behavior contradicts the specification and you intend to fix it — mark the characterization test as known-broken and write a separate TDD test for the desired behavior
- When the method has side effects that cannot be observed from the public API (use effect analysis instead)

## Vantaggi

- Creates an immediate safety net for legacy code changes
- Documents actual behavior — including unintentional behavior, edge cases, and bug-for-bug compatibility
- Requires no design decisions — you simply call the code and observe what happens
- Builds confidence to refactor because you know the tests will catch behavioral drift
- Can be written incrementally — characterize only the code paths you need to change
- Provides a learning tool for understanding what mysterious code actually does

## Svantaggi

- Tests may pass on buggy behavior, accidentally codifying bugs as expected behavior
- Can produce brittle tests that depend on implementation details (e.g., exact string formatting)
- Requires careful observation — you must capture all relevant outputs, not just the obvious ones
- Does not tell you if the behavior is CORRECT — only that it is CURRENT
- Can be tedious for methods with many conditional branches — each path needs characterization

## Regole

1. ALWAYS run the test against the UNMODIFIED code first to capture the current output
2. NEVER modify the assertion based on what you THINK should happen — use what actually happens
3. Each characterization test must have known, controlled inputs — avoid randomness or external state
4. When the observed behavior includes a bug, write a comment noting the buggy assertion
5. Characterization tests remain in the test suite after changes — they become regression tests

## Best Practices

- Start by characterizing the exact code path you need to change, not the entire class
- Use the simplest possible inputs to exercise the target path — avoid over-specifying
- Capture all observable outputs: return values, exceptions, state changes, interactions with collaborators
- Name tests descriptively to indicate they characterize existing behavior: e.g., `processOrder_currentBehaviorWithNullItemList`
- When using mock objects in characterization, verify the mock interactions match actual behavior
- After writing characterization tests and making changes, review the assertions and decide if the behavior is correct

## Errori comuni

- Writing assertions based on what the test author thinks the code SHOULD do rather than what it actually does
- Over-characterizing — writing tests for every possible input instead of just the change path
- Using characterization tests as a replacement for understanding the code (they complement understanding, not replace it)
- Forgetting to capture side effects (logging, database calls, file writes) and only asserting the return value
- Modifying the code before running the characterization test to observe its actual output
- Leaving characterization tests as permanent documentation without ever verifying the behavior is correct

## Esempi

### ✅ Buon esempio

Characterizing a tangled reporting method before making a change:

```java
// Legacy reporting method — 200 lines of formatting logic, no tests
public class ReportGenerator {
    public String generateReport(List<Transaction> transactions) {
        StringBuilder sb = new StringBuilder();
        sb.append("Transaction Report\n");
        sb.append("==================\n");
        double total = 0;
        for (Transaction t : transactions) {
            sb.append(t.getDate())
              .append(" | ")
              .append(t.getDescription())
              .append(" | $")
              .append(String.format("%.2f", t.getAmount()))
              .append("\n");
            total += t.getAmount();
        }
        sb.append("------------------\n");
        sb.append("Total: $").append(String.format("%.2f", total));
        return sb.toString();
    }
}

// Characterization test — documents actual behavior
public class ReportGeneratorTest {
    @Test
    public void generateReport_singleTransaction_returnsFormattedReport() {
        ReportGenerator generator = new ReportGenerator();
        List<Transaction> txns = List.of(
            new Transaction(LocalDate.of(2024, 1, 15), "Office supplies", 150.00)
        );

        // Step 1: Call the code with known inputs
        String result = generator.generateReport(txns);

        // Step 2: Observe actual output
        // Step 3: Assert what actually happens
        assertTrue(result.startsWith("Transaction Report\n=================="));
        assertTrue(result.contains("2024-01-15 | Office supplies | $150.00"));
        assertTrue(result.endsWith("Total: $150.00"));

        // Edge case characterization:
        // Note: current behavior uses "|" as separator, not "| "
        // This might not be intentional but this is what it does today
    }

    @Test
    public void generateReport_emptyList_returnsHeadersAndTotalOnly() {
        ReportGenerator generator = new ReportGenerator();

        String result = generator.generateReport(List.of());

        assertTrue(result.contains("Total: $0.00"));
        // Current behavior: empty transactions produce only header + total
        // No "No transactions" message — just header and zero total
    }
}
```

### ❌ Cattivo esempio

Writing a characterization test based on what you think should happen:

```java
// BAD: Test written with DESIRED behavior instead of ACTUAL behavior
public class ReportGeneratorTest {
    @Test
    public void generateReport_multiTransaction_includesGrandTotal() {
        ReportGenerator generator = new ReportGenerator();
        List<Transaction> txns = List.of(
            new Transaction(LocalDate.of(2024, 1, 15), "Item 1", 100.00),
            new Transaction(LocalDate.of(2024, 1, 16), "Item 2", 200.00)
        );

        String result = generator.generateReport(txns);

        // BAD: These are assertions the developer WISHES were true
        // but they haven't run the code to verify
        assertEquals("Total: $300.00", result.trim());
        // What if the actual output has a trailing newline?
        // What if formatting is "300.0" instead of "300.00"?

        // BAD: Assertion about something the code might not do
        assertTrue(result.contains("Grand Total: $300.00"));
        // Actual code says "Total:" not "Grand Total:" — test will fail
    }
}
```

The second example is harmful because the test was written without first running the code. It will fail when run, creating confusion about whether the code is broken or the test is wrong. Always observe actual output first.

## Checklist

- [ ] Have I run the test on unmodified code to capture actual output?
- [ ] Does the test assertion match what the code ACTUALLY produces?
- [ ] Have I characterized only the code paths I plan to change?
- [ ] Have I captured all observable outputs (return value, exceptions, state, interactions)?
- [ ] Are the inputs controlled and deterministic?
- [ ] Have I noted any buggy behavior with a comment?
- [ ] Will the test still pass after my intended changes (if behavior should not change)?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Legacy Code](legacy-code.md) | prerequisite | Characterization tests are the primary tool for legacy code |
| [Legacy Change Algorithm](legacy-change-algorithm.md) | extends | Step 4 of the algorithm is writing characterization tests |
| [Seam Model](seam-model.md) | prerequisite | Seams may need to be opened before characterization is possible |
| [Effect Analysis](effect-analysis.md) | relates | Understanding effects helps design characterization tests |
| [Sensing and Separation](sensing-separation.md) | relates | Sensing uses tests to observe behavior |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Working Effectively with Legacy Code | 6 | 37-47 | Characterization tests: definition and process |
| Working Effectively with Legacy Code | 10 | 103-114 | The interplay between tests and legacy code |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
