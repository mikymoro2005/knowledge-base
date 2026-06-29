---
dg-publish: true
graph-id: "self-testing-code"
category: "testing"
tags: [testing, refactoring]
created: 2026-06-29
---

# Self-Testing Code

> **Categoria**: testing
> **Priorità**: CRITICAL
> **ID Grafo**: `self-testing-code`

---

## Descrizione

Self-testing code is the essential precondition for refactoring. Every class should contain its own tests, and the entire test suite must be fully automatic and self-checking — producing a boolean result (pass/fail) with no manual interpretation. Tests must be run frequently, ideally after every compile or after each refactoring step. A comprehensive test suite is a powerful bug detector that gives you the confidence to refactor aggressively. "Make sure all tests are fully automatic and that they check their own results."

## Quando usarlo

- Before starting any refactoring session — verify the test suite exists and passes
- As a precondition for adopting refactoring as a regular practice
- When working with legacy code — write tests before changing anything
- In any project where code quality and regression prevention are priorities
- When onboarding new team members — self-testing code documents expected behavior
- When the cost of regressions is high (production systems, financial software, healthcare)

## Quando NON usarlo

- In throwaway prototypes or exploratory code that will never reach production
- When the testing framework itself would take longer to set up than the code will live
- When the system is entirely trivial and stateless (rare)
- When the testing pyramid is ignored — too many slow integration tests instead of fast unit tests

## Vantaggi

- Provides a safety net for refactoring — you know immediately if you broke something
- Reduces debugging time — failures point to exactly what changed
- Enables continuous integration and delivery pipelines
- Documents expected behavior in an executable format
- Increases team confidence to make structural changes
- Catches regressions that would otherwise reach production
- Serves as executable specification of the code's contract

## Svantaggi

- Requires upfront investment to write and maintain tests
- Adds compile and execution time to the development cycle
- Brittle tests that test implementation details become a maintenance burden
- False sense of security if tests have low coverage or poor assertions
- Not all code is equally testable — may require design changes (dependency injection, interfaces)
- Slow tests discourage frequent execution, defeating the purpose

## Regole

1. Every test must be fully automatic — no manual setup, teardown, or visual inspection.
2. Every test must be self-checking — produce a clear boolean pass/fail result.
3. Run all tests after every refactoring step — "if they fail, revert the last change."
4. Write the test before you write the code (TDD) for new functionality.
5. Tests should be isolated — each test should be runnable independently.
6. Never refactor code that does not have adequate test coverage.

## Best Practices

- Use a testing framework (JUnit, TestNG) that provides automatic test discovery and execution.
- Keep tests fast — a test suite should complete in seconds, not minutes.
- Structure tests using Arrange-Act-Assert (Given-When-Then) for readability.
- Test behavior, not implementation — avoid testing private methods or internal state.
- Use descriptive test names that explain the scenario and expected outcome.
- Run the test suite from your IDE and from your build tool (Maven, Gradle) on every build.
- Include negative test cases (null inputs, invalid states, boundary conditions).
- Use code coverage tools (JaCoCo, Cobertura) to identify untested code, but do not treat coverage as the goal.

## Errori comuni

- Writing tests that require manual inspection of output — they are not truly self-checking.
- Writing tests that depend on external systems (database, network) without mocking.
- Writing tests that share mutable state and fail depending on execution order.
- Testing the framework instead of your logic (e.g., testing that a getter returns the set value).
- Skipping tests because "the change is too small to break anything."
- Writing a test that never fails (e.g., testing `true == true`).
- Neglecting to update tests when behavior changes intentionally.
- Running tests only before commit instead of after every refactoring step.

## Esempi

### ✅ Buon esempio

```java
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class OrderCalculatorTest {

    @Test
    void applyPremiumDiscount_shouldReduceTotalByTenPercent() {
        OrderCalculator calculator = new OrderCalculator();
        BigDecimal total = new BigDecimal("100.00");

        BigDecimal result = calculator.applyPremiumDiscount(total);

        assertEquals(new BigDecimal("90.00"), result);
    }

    @Test
    void applyPremiumDiscount_shouldNotChangeTotalForZeroAmount() {
        OrderCalculator calculator = new OrderCalculator();
        BigDecimal total = BigDecimal.ZERO;

        BigDecimal result = calculator.applyPremiumDiscount(total);

        assertEquals(BigDecimal.ZERO, result);
    }

    @Test
    void applyPremiumDiscount_shouldThrowExceptionForNullInput() {
        OrderCalculator calculator = new OrderCalculator();

        assertThrows(IllegalArgumentException.class,
                () -> calculator.applyPremiumDiscount(null));
    }

    @Test
    void applyBulkDiscount_shouldReduceTotalByFivePercent() {
        OrderCalculator calculator = new OrderCalculator();
        BigDecimal total = new BigDecimal("200.00");

        BigDecimal result = calculator.applyBulkDiscount(total);

        assertEquals(new BigDecimal("190.00"), result);
    }
}
```

Tests are automatic, self-checking (assertions verify results), independent (no shared state), and cover normal cases, edge cases, and error conditions. Each test method name describes the scenario and expected outcome.

### ❌ Cattivo esempio

```java
// Manual inspection test — requires reading console output
@Test
void printPremiumDiscount() {
    OrderCalculator calculator = new OrderCalculator();
    BigDecimal total = new BigDecimal("100.00");

    BigDecimal result = calculator.applyPremiumDiscount(total);

    // Developer must manually verify: "Is 90.00 correct?"
    System.out.println("Premium discount result: " + result);
}

// Fragile test depending on external state
@Test
void testOrderTotal() {
    // Depends on database state — will fail if test DB is not populated
    Order order = orderRepository.findById(123L); // hardcoded ID
    OrderCalculator calculator = new OrderCalculator();

    BigDecimal total = calculator.computeTotal(order, customer);

    // If the DB data changes, this test breaks even though code is correct
    assertTrue(total.compareTo(BigDecimal.ZERO) > 0);
}

// Test that never fails
@Test
void testAlwaysPasses() {
    OrderCalculator calculator = new OrderCalculator();
    // This assertion is tautological — it proves nothing
    assertNotNull(calculator);
}
```

Manual inspection tests require human interpretation (defeating self-checking). Database-dependent tests are fragile and not fully automatic. The "always passes" test provides zero value — it exercises no behavior and makes no meaningful assertion.

## Checklist

- [ ] Every test is fully automatic — no manual steps required.
- [ ] Every test is self-checking — produces a boolean pass/fail result.
- [ ] The full test suite runs in under a minute.
- [ ] Tests run after every compile or refactoring step.
- [ ] Tests are independent — no shared mutable state between tests.
- [ ] Tests cover normal cases, edge cases, and error conditions.
- [ ] Tests verify behavior, not implementation details.
- [ ] The test suite passes before any refactoring begins.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[refactoring-definition|Refactoring Defined]] | prerequisite | Refactoring requires self-testing code |
| [[two-hats|Two Hats]] | practice | Tests remain unchanged during refactoring |
| [[technical-debt|Technical Debt]] | consequence | Lack of tests makes refactoring risky |
| [[bad-smells|Bad Smells]] | guidance | Tests reveal when code needs refactoring |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler) | Ch. 4 | p. 94-98 | Building tests for refactoring |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
