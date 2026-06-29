# Test Stub

> **Categoria**: testing
> **Priorita**: CRITICAL
> **ID Grafo**: `test-stub`

---

## Descrizione

A Test Stub provides canned answers to calls made during the test, serving as a **control point** that supplies indirect inputs to the System Under Test (SUT). Unlike Mocks, Stubs do not fail the test directly — they simply enable the SUT to execute a specific path by returning pre-configured values. Stubs are configured declaratively (e.g., `stub.forGetOrder(orderId).returns(fakeOrder)`) and are the simplest form of behavior-controlling Test Double.

## Quando usarlo

- When the SUT depends on an object whose return values influence the execution path you want to test.
- When you need to provide specific input data to the SUT through a dependency (e.g., a user profile from a repository, a payment gateway response).
- When testing error handling paths — returning failure responses, empty results, or exceptions from dependencies.
- When you want to use State Verification (asserting on SUT's final state or return value) rather than Behavior Verification.
- When a dependency returns non-deterministic values (time, random numbers) and you need a fixed, predictable response.

## Quando NON usarlo

- When you need to verify that the SUT called a method with specific arguments — use a Mock or Spy instead.
- When the Stub setup becomes more complex than the test itself — consider using a Fake instead.
- When the real implementation is fast, stateless, and has no side effects — prefer the real object.
- When verifying the number of times or order of calls — a Stub does not track invocation details.
- When the test double's primary purpose is to capture and record calls for later assertion — that is a Spy's role, not a Stub's.

## Vantaggi

- **Simplicity**: Stubs are the easiest test doubles to set up and understand — they just return what you tell them to.
- **Focus on state**: Encourages State Verification, which couples tests to the SUT's observable behavior, not its internal implementation.
- **Less brittle**: Tests using Stubs are less likely to break during refactoring because they don't verify interaction details.
- **Readable intent**: A Stub configuration clearly communicates "this dependency returns this value", making the test scenario obvious.
- **Isolation**: Completely replaces the real dependency, ensuring deterministic, repeatable behavior.

## Svantaggi

- **Limited verification**: Stubs cannot verify that methods were called, how many times, or in what order.
- **Configuration burden**: Each test must configure its own Stub responses, which can become verbose for complex scenarios.
- **False sense of coverage**: A test may pass with Stub data that doesn't match real-world data shapes, hiding integration bugs.
- **No side-effect simulation**: Stubs only return values; they don't easily simulate side effects (e.g., writing to a database, sending an email).
- **Interface coupling**: Stubs are tied to the dependency's interface; interface changes break all Stub configurations.

## Regole

1. A Stub never fails the test — it only provides data; the test method itself performs assertions on the SUT.
2. Configure Stub return values as close to the assertion as possible — ideally within the same test method.
3. Use the Stub to set up the scenario, not to verify the outcome.
4. Avoid returning null from Stubs unless null is a valid and expected scenario for the test case.
5. Prex a dedicated Stub class or a mocking framework's `when().thenReturn()` over anonymous inline implementations for readability.

## Best Practices

- Name Stub methods with intent-revealing names: `stubPaymentGateway.willReturnSuccess()` vs `when(gateway.charge(any())).thenReturn(SUCCESS)`.
- Use default Stub configurations for common scenarios and override only what differs for the specific test.
- Prefer constructor injection for Stub dependencies to make their presence explicit in the test.
- Keep Stub return values realistic — don't return "test" or 42 for every field, use values that match production data shapes.
- Combine multiple Stubs when the SUT depends on several collaborators, but aim to stub only what the tested scenario needs.

## Errori comuni

- Using Mocks when Stubs suffice — verifying interactions that don't need verification, making tests brittle.
- Stubbing methods that are never called, creating noise and suggesting the test is over-specified.
- Stubbing the SUT itself — Stubs replace dependencies, not the system under test.
- Returning unrealistic data (e.g., returning null for required fields, returning incorrect types) that would never happen in production.
- Configuring Stubs in a shared setup method (`@BeforeEach`) for all tests, making individual test scenarios unclear.

## Esempi

### Buon esempio: Stub provides indirect input for State Verification

```java
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

class PriceCalculatorTest {

    private PriceCalculator calculator;
    private DiscountService discountStub;

    @BeforeEach
    void setUp() {
        discountStub = mock(DiscountService.class);
        calculator = new PriceCalculator(discountStub);
    }

    @Test
    void shouldCalculateTotalWithZeroDiscount() {
        when(discountStub.getDiscountFor("REGULAR")).thenReturn(new Discount(0.0));

        double total = calculator.calculateTotal(List.of(
            new Item("book", 20.0),
            new Item("pen", 5.0)
        ), "REGULAR");

        assertEquals(25.0, total, 0.001);
    }

    @Test
    void shouldApplyPercentageDiscountForPremiumCustomers() {
        when(discountStub.getDiscountFor("PREMIUM")).thenReturn(new Discount(0.20));

        double total = calculator.calculateTotal(List.of(
            new Item("book", 100.0)
        ), "PREMIUM");

        assertEquals(80.0, total, 0.001);
    }

    @Test
    void shouldHandleEmptyCartGracefully() {
        when(discountStub.getDiscountFor("REGULAR")).thenReturn(new Discount(0.0));

        double total = calculator.calculateTotal(List.of(), "REGULAR");

        assertEquals(0.0, total, 0.001);
    }
}
```

### Cattivo esempio: Over-mocking when a Stub would suffice

```java
import org.junit.jupiter.api.Test;
import static org.mockito.Mockito.*;
import static org.junit.jupiter.api.Assertions.*;

class PriceCalculatorTestBad {

    @Test
    void shouldCalculateTotalWithDiscount() {
        DiscountService discountMock = mock(DiscountService.class);
        when(discountMock.getDiscountFor("REGULAR")).thenReturn(new Discount(0.0));

        PriceCalculator calculator = new PriceCalculator(discountMock);
        double total = calculator.calculateTotal(List.of(new Item("book", 20.0)), "REGULAR");

        // BAD: verifying interaction when only the final state matters
        verify(discountMock).getDiscountFor("REGULAR");
        verifyNoMoreInteractions(discountMock);
        assertEquals(20.0, total, 0.001);

        // The two verify calls add no value — only the assertEquals matters.
        // Stub would be the correct choice here, not Mock with verification.
    }
}
```

## Checklist

- [ ] I have verified that a Stub is the correct double type — I only need to control indirect input, not verify interactions.
- [ ] Stub return values are realistic and match production data shapes.
- [ ] Stub configurations are defined in the test method (or close to it), not buried in shared setup.
- [ ] The test does not verify interactions on the Stub (no `verify()` calls on it).
- [ ] The test asserts on the SUT's observable state or return value, not on what was passed to the Stub.
- [ ] I have not stubbed methods that are never called in the test scenario.
- [ ] Each test configures only the Stub responses needed for that specific scenario.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Test Double](test-double.md) | generalizzazione | Stub is a specific kind of Test Double for control points |
| [Mock Object](mock-object.md) | confronto | Mock verifies interactions; Stub only provides canned answers |
| [Fake Object](fake-object.md) | confronto | Fake is more complex but more realistic than Stub |
| [Test Spy](test-spy.md) | confronto | Spy records calls; Stub does not track invocation details |
| [State Verification](state-verification.md) | complementare | Stubs pair naturally with State Verification |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| xUnit Test Patterns (Meszaros, 2007) | 11 | 522-530 | Definizione, implementazione e varianti di Test Stub |
| xUnit Test Patterns (Meszaros, 2007) | 11 | 474 | Ruolo dei Test Stub nel framework dei Test Double |
| xUnit Test Patterns (Meszaros, 2007) | 11 | 525 | Relazione Stub vs Mock |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
