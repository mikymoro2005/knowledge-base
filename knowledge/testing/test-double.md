# Test Double

> **Categoria**: testing
> **Priorita**: CRITICAL
> **ID Grafo**: `test-double`

---

## Descrizione

Generic term for any object that replaces a real dependency during testing, analogous to a stunt double in film. Test Doubles operate along two dimensions: the **control point** (providing indirect input to the System Under Test — SUT) and the **observation point** (capturing indirect output from the SUT). The four main types are **Stub** (control), **Spy** (observation), **Mock** (observation + verification), and **Fake** (simplified implementation). **Dummy** objects are placeholders passed but never actually used.

## Quando usarlo

- When the SUT depends on external services, databases, or APIs that are slow, unreliable, or unavailable in test environments.
- When you need to isolate the SUT from its dependencies to achieve deterministic, repeatable tests.
- When you need to simulate rare or error conditions that are difficult to reproduce with real implementations (e.g., network timeouts, database connection failures).
- When the real dependency has non-deterministic behavior (e.g., random numbers, current time, external API responses).
- When you want to verify both the final state (via State Verification) and the interaction path (via Behavior Verification).

## Quando NON usarlo

- When the real dependency is fast, deterministic, and has no undesirable side effects — prefer the real implementation.
- When the test double introduces more complexity than the value it provides (YAGNI).
- When the test becomes brittle due to over-specification of interactions (often seen with excessive mocking).
- When testing infrastructure or integration code where you need to verify real behavior against actual dependencies.
- When you find yourself testing the mock setup rather than the SUT's behavior — this indicates the test double is obscuring rather than clarifying.

## Vantaggi

- **Isolation**: Completely decouples the SUT from its dependencies, enabling focused unit tests.
- **Determinism**: Eliminates non-deterministic behavior from external systems, making tests reproducible.
- **Speed**: Test doubles are typically orders of magnitude faster than real dependencies (database, network calls).
- **Coverage**: Enables testing of edge cases and error conditions that are difficult or impossible to trigger with real implementations.
- **Parallelization**: Tests using doubles can run safely in parallel without shared mutable state.

## Svantaggi

- **Maintenance overhead**: Test doubles must be kept in sync with the interfaces they mock; refactoring can break many tests.
- **False confidence**: Tests may pass with doubles but fail with real implementations due to behavioral mismatches.
- **Brittle tests**: Over-specifying interactions (especially with Mocks) leads to tests that break on legitimate refactoring.
- **Complexity**: Understanding a test with multiple doubles requires more cognitive effort than a test using real objects.
- **Implementation coupling**: Behavior verification ties tests to HOW the SUT works, not WHAT it accomplishes.

## Regole

1. Use the simplest test double that satisfies the test's goal: Dummy > Stub > Spy > Mock > Fake (in increasing complexity).
2. Never use "mock" as a catch-all term for every type of test double — precision in naming improves communication and design.
3. Prefer State Verification (asserting on SUT's state/return values) over Behavior Verification (verifying interactions) unless the outcome is a side effect.
4. Keep test doubles focused on a single responsibility — a single double should not both stub returns and verify interactions unless it is a Mock by design.
5. Document which type of double is used and why in the test name or setup comment.

## Best Practices

- Name tests to reflect the behavior being verified, not the double being used: `shouldCalculateTotalWithDiscount()` not `shouldWorkWithMockDiscountService()`.
- Use dependency injection to make it easy to substitute test doubles for real implementations.
- Limit each test to a single mock or spy for behavior verification; use stubs for all other dependencies.
- Prefer constructor injection over setter injection for required dependencies — this forces explicit setup in every test.
- Keep test double configurations (stub return values, expected call counts) close to where they are used, ideally within the test method itself.

## Errori comuni

- Calling every test double a "mock" — this conflates Stubs, Spies, Fakes, and Mocks, leading to confusion about the test's intent.
- Using Mocks for everything, even when a simple Stub would suffice, resulting in brittle, over-specified tests.
- Creating overly complex Fake implementations that duplicate production logic (and thus need their own tests).
- Sharing test doubles across tests in ways that leak state between test cases, breaking test independence.
- Configuring stubs to return null or throw exceptions by default, leading to confusing test failures.

## Esempi

### Buon esempio: Choosing the right double for the job

```java
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

class OrderServiceTest {

    // Dummy: never used, just satisfies constructor
    @Test
    void shouldPlaceOrderWithDummyLogger() {
        Logger dummyLogger = mock(Logger.class); // Dummy — we don't verify logging here
        PaymentGateway stubGateway = mock(PaymentGateway.class);
        when(stubGateway.charge(any())).thenReturn(PaymentResult.SUCCESS);

        OrderService service = new OrderService(stubGateway, dummyLogger);
        Order order = service.placeOrder(new Cart(List.of("item1")), "valid-card");

        assertEquals(OrderStatus.PLACED, order.getStatus()); // State Verification
    }

    // Spy: we need to verify what was logged
    @Test
    void shouldLogWarningWhenPaymentFails() {
        LoggerSpy loggerSpy = new LoggerSpy(); // Test Spy
        PaymentGateway stubGateway = mock(PaymentGateway.class);
        when(stubGateway.charge(any())).thenReturn(PaymentResult.FAILED);

        OrderService service = new OrderService(stubGateway, loggerSpy);
        service.placeOrder(new Cart(List.of("item1")), "invalid-card");

        assertTrue(loggerSpy.warningMessages()
                .anyMatch(msg -> msg.contains("Payment failed")));
    }

    // Mock: we need to verify that sendEmail was called with correct args
    @Test
    void shouldSendConfirmationEmailOnSuccess() {
        PaymentGateway stubGateway = mock(PaymentGateway.class);
        when(stubGateway.charge(any())).thenReturn(PaymentResult.SUCCESS);
        EmailService mockEmail = mock(EmailService.class);

        OrderService service = new OrderService(stubGateway, mockEmail);
        service.placeOrder(new Cart(List.of("item1")), "valid-card");

        verify(mockEmail).sendConfirmation("customer@example.com", "order-123");
    }
}
```

### Cattivo esempio: Calling everything a mock and over-mocking

```java
import org.junit.jupiter.api.Test;
import static org.mockito.Mockito.*;
import static org.junit.jupiter.api.Assertions.*;

class OrderServiceTestBad {

    // BAD: "mock" used for everything, over-specifying stubs and mixing concerns
    @Test
    void testPlaceOrder() {
        // This is actually a Stub being called a mock
        PaymentGateway mockGateway = mock(PaymentGateway.class);
        when(mockGateway.charge(any())).thenReturn(PaymentResult.SUCCESS);

        // This is a Dummy, not a mock — we never verify it
        EmailService mockEmail = mock(EmailService.class);

        // This is a Stub, not a mock
        Logger mockLogger = mock(Logger.class);
        when(mockLogger.isWarningEnabled()).thenReturn(true);

        OrderService service = new OrderService(mockGateway, mockEmail, mockLogger);
        Order order = service.placeOrder(new Cart(List.of("item1")), "valid-card");

        // BAD: verifying interactions on everything, even when not relevant
        verify(mockGateway).charge(any());
        verify(mockLogger).isWarningEnabled();
        verify(mockEmail, never()).sendConfirmation(any(), any());

        // The real assertion is hidden among all the verify noise
        assertEquals(OrderStatus.PLACED, order.getStatus());
    }
}
```

## Checklist

- [ ] I have identified which type of test double (Dummy, Stub, Spy, Mock, Fake) is appropriate for each dependency.
- [ ] I have used the simplest double type sufficient for the test's verification goal.
- [ ] I have not used "mock" as a catch-all term where a more precise term (stub, spy, fake) applies.
- [ ] I have preferred State Verification over Behavior Verification unless the outcome is a side effect.
- [ ] My test doubles are not shared across tests in a way that leaks state.
- [ ] Each test uses at most one Mock or Spy for behavior verification; all other doubles are Stubs or Dummies.
- [ ] Stub configurations are defined locally within the test method, not in a shared setup.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Test Stub](test-stub.md) | specializzazione | Stub is the specific type of Test Double focused on control (indirect input) |
| [Mock Object](mock-object.md) | specializzazione | Mock is the specific type focused on behavior verification |
| [Fake Object](fake-object.md) | specializzazione | Fake is a working simplified implementation used as a Test Double |
| [Test Spy](test-spy.md) | specializzazione | Spy records calls for later interrogation |
| [State Verification](state-verification.md) | complementare | State Verification pairs with Stubs to assert on SUT's final state |
| [Behavior Verification](behavior-verification.md) | complementare | Behavior Verification pairs with Mocks/Spies to verify interactions |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| xUnit Test Patterns (Meszaros, 2007) | 11 | 471-483 | Definizione e tassonomia completa dei Test Double |
| xUnit Test Patterns (Meszaros, 2007) | 11 | 474 | Figura 11.1: relazioni tra i tipi di Test Double |
| xUnit Test Patterns (Meszaros, 2007) | 11 | 477 | Dummy Objects, Test Stubs, Test Spies, Mock Objects, Fake Objects |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
