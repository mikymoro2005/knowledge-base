# State Verification

> **Categoria**: testing
> **Priorita**: CRITICAL
> **ID Grafo**: `state-verification`

---

## Descrizione

State Verification is a testing strategy that verifies the System Under Test's (SUT) final state after the exercise phase has completed. The test checks return values and observable state changes via getters or query methods — for example, `assert customer.getStatus() == ACTIVE` after calling `customer.activate()`. It is the most common and most intuitive verification strategy, aligning with the way developers naturally think about correctness: "given this input, the SUT should produce this output." State Verification pairs naturally with **Test Stubs**, which provide controlled indirect inputs while the test checks the SUT's state. It stands in contrast to **Behavior Verification**, which checks interactions with dependencies.

## Quando usarlo

- By default — State Verification should be the first choice for most tests because it is simpler and less brittle.
- When the SUT's outcome is observable through its return value or through changes to its internal state.
- When the dependency interactions are implementation details that don't need to be explicitly verified.
- When using Test Stubs to control indirect inputs — Stubs + State Verification is a powerful and clean combination.
- When the SUT has no side effects (pure function style), State Verification is the natural and only meaningful approach.

## Quando NON usarlo

- When the SUT's primary outcome is a side effect that doesn't change observable state (e.g., sending an email, writing to a log, publishing a message to a queue).
- When the SUT delegates work to a dependency and the only way to verify correctness is to check what was passed to that dependency.
- When the SUT manages complex internal state that would require many getters to expose, making the test brittle.
- When using **Behavior Verification** is more appropriate because the SUT's role is coordination rather than computation.
- When the state being verified is transient (e.g., cache state that could be evicted) — prefer verifying the externally visible effect.

## Vantaggi

- **Simplicity**: Assertions on state are straightforward and intuitive — no complex mock setup or interaction expectations.
- **Low coupling**: Tests are coupled to the SUT's public API, not its internal implementation — refactoring is less likely to break tests.
- **Readability**: State assertions read naturally: "Given X, when Y, then Z should be true."
- **Maintainability**: Changes to how a result is computed (but not to what the result is) don't break tests.
- **Framework independence**: No need for mocking frameworks — plain assertions (JUnit, AssertJ) are sufficient.
- **Deterministic**: State verification is always deterministic — no timing issues or race conditions from async interactions.

## Svantaggi

- **Blind to side effects**: Cannot verify that a method had side effects (emails sent, logs written, events published).
- **Requires state exposure**: The SUT must expose state through its API (getters, query methods) for verification.
- **Limited to final state**: Cannot easily verify that the right sequence of intermediate steps occurred — only the final outcome.
- **Partial view**: State verification checks the "what" but not the "how" — sometimes the "how" matters (e.g., performance, ordering).
- **False confidence with stubs**: Tests pass if the Stub returns the right values, even if the real dependency behaves differently.

## Regole

1. Prefer State Verification over Behavior Verification unless the SUT's primary outcome is not observable through state.
2. Assert on the SUT's public API — do not use reflection or expose internal fields just for testing.
3. Assert on semantically meaningful state, not on intermediate or implementation-specific details.
4. If the SUT returns a complex object, assert on the specific fields that matter for the scenario, not on the entire object.
5. Combine State Verification with Stubs: Stubs control indirect inputs, state assertions check the SUT's response.

## Best Practices

- Use fluent assertions (AssertJ, Hamcrest) for complex state verification: `assertThat(result).hasSize(3).contains("Alice")`.
- Assert on business-meaningful outcomes: `assertThat(invoice.getStatus()).isEqualTo(PAID)` rather than `assertThat(invoice.getPaidAt()).isNotNull()`.
- For collection results, verify content and size, not just non-null: `assertEquals(3, results.size())` and `assertTrue(results.contains(expectedItem))`.
- When verifying numeric state, use a delta for floating-point comparisons: `assertEquals(99.99, total, 0.001)`.
- Group related state assertions into a single logical check using `assertAll`:

```java
assertAll("customer state",
    () -> assertEquals("ACTIVE", customer.getStatus()),
    () -> assertNotNull(customer.getActivatedAt()),
    () -> assertFalse(customer.getFailedLoginAttempts() > 0)
);
```

## Errori comuni

- Using Behavior Verification (Mocks) when a simple state assertion would suffice — the most common testing anti-pattern.
- Asserting on too many state fields, making the test brittle to any change in the object's structure.
- Asserting on object identity (`assertSame`) when equality (`assertEquals`) is what matters.
- Forgetting to check the negative case: verify that something did NOT happen by asserting on the absence of a state change.
- Testing internal implementation state (e.g., `getInternalCacheSize()`) instead of public behavior.

## Esempi

### Buon esempio: State Verification on SUT's return value and state changes

```java
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.Nested;
import static org.junit.jupiter.api.Assertions.*;

class OrderTest {

    @Nested
    class PaymentState {

        @Test
        void shouldMarkOrderAsPaidWhenPaymentSucceeds() {
            Order order = new Order("ORD-001", List.of(new Item("Book", 29.99)));

            order.markAsPaid();

            assertEquals(OrderStatus.PAID, order.getStatus());
            assertNotNull(order.getPaidAt());
        }

        @Test
        void shouldCalculateTotalWithDiscount() {
            Order order = new Order("ORD-002", List.of(
                new Item("Laptop", 1000.00),
                new Item("Mouse", 50.00)
            ));

            double total = order.calculateTotalWithDiscount(0.10);

            assertEquals(945.00, total, 0.001); // (1000 + 50) * 0.90
        }

        @Test
        void shouldReturnEmptyWhenNoItemsMatchSearch() {
            Order order = new Order("ORD-003", List.of(
                new Item("Java Book", 45.00),
                new Item("Notebook", 8.00)
            ));

            List<Item> results = order.searchItems("Python");

            assertTrue(results.isEmpty());
        }

        @Test
        void shouldReturnMatchingItemsWhenFound() {
            Order order = new Order("ORD-004", List.of(
                new Item("Java Book", 45.00),
                new Item("Notebook", 8.00),
                new Item("Java in Action", 55.00)
            ));

            List<Item> results = order.searchItems("Java");

            assertEquals(2, results.size());
            assertTrue(results.stream().allMatch(i -> i.getName().contains("Java")));
        }
    }

    @Nested
    class WithStubs {

        @Test
        void shouldApplyShippingCostForRemoteRegions() {
            ShippingCalculator stubCalculator = mock(ShippingCalculator.class);
            when(stubCalculator.calculateShipping("REMOTE")).thenReturn(25.00);

            Order order = new Order("ORD-005", List.of(new Item("Desk", 300.00)));
            order.setShippingCalculator(stubCalculator);

            double total = order.calculateFinalTotal("REMOTE");

            // State Verification: assert on the SUT's final computation
            assertEquals(325.00, total, 0.001);
            // No verify() calls — the Stub is just providing input
        }
    }
}
```

### Cattivo esempio: Over-verifying with Mocks when state assertion would suffice

```java
import org.junit.jupiter.api.Test;
import static org.mockito.Mockito.*;
import static org.junit.jupiter.api.Assertions.*;

class OrderTestBad {

    @Test
    void testMarkAsPaid() {
        Order order = new Order("ORD-001", List.of(new Item("Book", 20.00)));

        order.markAsPaid();

        // BAD: these verify interactions on the SUT's internal operations
        // Testing implementation details, not observable behavior
        assertEquals(OrderStatus.PAID, order.getStatus());
        assertNotNull(order.getPaidAt());
        assertTrue(order.isPaymentProcessed());

        // BAD: verifying internal method calls that shouldn't be exposed
        verify(order).setStatus(OrderStatus.PAID); // would not compile — don't mock the SUT
    }

    @Test
    void testSearchItems() {
        Order order = new Order("ORD-002", List.of(new Item("Book", 15.00)));

        List<Item> results = order.searchItems("Book");

        // GOOD assertion
        assertEquals(1, results.size());

        // BAD: verifying internal collection operations
        // This couples the test to how searchItems is implemented
        assertEquals("Book", results.get(0).getName());
        // The assertion above is fine — it's on the public return value
        // But there is no need to also verify that internal iterator was used
    }
}
```

## Checklist

- [ ] I have verified that the SUT's outcome is observable through its return value or state — State Verification is appropriate.
- [ ] I am asserting on the SUT's public API, not on internal or private state.
- [ ] I have not used Behavior Verification (Mocks) when State Verification would suffice.
- [ ] State assertions are meaningful — they verify business behavior, not implementation details.
- [ ] For floating-point values, I use a delta: `assertEquals(expected, actual, delta)`.
- [ ] For collection results, I verify both size and content.
- [ ] Assertions on complex objects focus on the fields that matter for the scenario, not the entire object.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Behavior Verification](behavior-verification.md) | alternativo | State Verification is preferred; Behavior Verification is used for side effects |
| [Test Stub](test-stub.md) | complementare | Stubs provide indirect inputs; State Verification checks the SUT's response |
| [Test Double](test-double.md) | correlato | Test Doubles enable isolation; State Verification checks the isolated SUT |
| [Four-Phase Test](four-phase-test.md) | struttura | State Verification is the natural strategy for the Verify phase |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| xUnit Test Patterns (Meszaros, 2007) | 4 | 176-178 | Definizione di State Verification |
| xUnit Test Patterns (Meszaros, 2007) | 4 | 177 | Confronto con Behavior Verification |
| xUnit Test Patterns (Meszaros, 2007) | 11 | 524 | State Verification e Test Stub |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
