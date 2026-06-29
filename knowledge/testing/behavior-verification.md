# Behavior Verification

> **Categoria**: testing
> **Priorita**: HIGH
> **ID Grafo**: `behavior-verification`

---

## Descrizione

Behavior Verification is a testing strategy that verifies the System Under Test (SUT) interacted correctly with its dependencies by capturing and inspecting **indirect outputs** — the calls the SUT makes to its collaborators. Instead of checking the SUT's final state, Behavior Verification checks that specific methods were called, with the correct arguments, the expected number of times, and (optionally) in the right order. This strategy is implemented using **Mock Objects** (which self-validate during teardown) or **Test Spies** (which record calls for later interrogation). Behavior Verification introduces stronger coupling to the SUT's implementation because it verifies how the SUT achieved its result, not just what the result was.

## Quando usarlo

- When the SUT's primary outcome is a side effect that does not change observable state — sending an email, writing to a log, publishing an event to a message queue, calling an external API.
- When the SUT delegates work to a dependency and the correctness of the delegation (what was passed, in what order) is the behavior being tested.
- When you need to verify that something did NOT happen — e.g., "the email was NOT sent because validation failed."
- When you need to verify the order of operations: "the event was published AFTER the transaction was committed."
- When the dependency's behavior is asynchronous or fire-and-forget, and the only way to confirm it happened is to verify the call was made.
- When following Test-Driven Development and you want to specify the interaction contract before implementation.

## Quando NON usarlo

- When State Verification is possible — always prefer State Verification as it is simpler and less brittle.
- When the SUT is a pure function or its outcome is fully observable through its return value or state.
- When the test verifies more interaction details than necessary — e.g., verifying the number of times a getter is called.
- When the SUT's interaction with the dependency is an implementation detail that could legitimately change during refactoring.
- When the Mock configuration becomes so complex that it obscures what the test is actually verifying.
- When you can use a Fake and validate the outcome through the Fake's state (e.g., querying an `InMemoryUserRepository` after the SUT has interacted with it).

## Vantaggi

- **Side-effect coverage**: The only way to verify outcomes that don't change state — essential for coordination-heavy code.
- **Interaction precision**: Can verify exact arguments, call counts, ordering, and negative scenarios.
- **Design feedback**: Heavy reliance on Behavior Verification can surface design smells (e.g., a class that delegates too much without adding value).
- **Early failure**: Mock Objects fail the test immediately when an unexpected call occurs, providing clear diagnostic messages.
- **Contract enforcement**: Makes the SUT's interaction contract with dependencies explicit and testable.

## Svantaggi

- **Implementation coupling**: Tests are tied to how the SUT works, not what it achieves — refactoring breaks tests even when external behavior is preserved.
- **Brittleness**: The most common source of fragile tests in many codebases — a change to internal structure breaks all mocks.
- **Complexity**: Behavior Verification tests are harder to read and understand than State Verification tests.
- **Over-specification risk**: It's easy to verify too much — call counts, argument order, irrelevant intermediate calls.
- **False confidence**: Behavior Verification tests can pass even when the SUT's actual output is wrong, if the interactions are correct.

## Regole

1. Prefer State Verification over Behavior Verification whenever the outcome is observable through state.
2. Use Behavior Verification only when the SUT's primary outcome is a side effect (email, log, event, API call).
3. Limit each test to a single Mock or Spy for behavior verification — all other doubles should be Stubs.
4. Verify the minimum necessary interaction: prefer `verify(mock).method(expectedArg)` over verifying call counts unless the count matters.
5. Do not verify calls to getters, `toString()`, `hashCode()`, or other incidental methods.

## Best Practices

- Keep the `verify()` call close to the exercise step — ideally immediately after it, as part of the Verify phase.
- Use argument matchers when the exact argument value doesn't matter for the scenario, but verify exact values when they do: `verify(emailMock).send("alice@example.com", "Welcome")`.
- Use `InOrder` verifier only when call ordering is semantically meaningful to the test scenario.
- Use `never()` sparingly and only when the negative scenario is the actual focus of the test.
- Consider whether a Test Spy (manual recording with explicit assertions) would be more readable than a Mock's `verify()` syntax.
- Combine Behavior Verification with State Verification when the SUT has both observable state changes and side effects.

## Errori comuni

- Using Behavior Verification when State Verification would suffice — the most common testing anti-pattern, leading to brittle, over-specified tests.
- Over-specifying call counts with `times(1)` when `atLeastOnce()` or no count matcher would suffice.
- Using `verifyNoMoreInteractions()` by default — this over-specifies and breaks on any unrelated change.
- Mocking value objects and verifying their method calls instead of using real instances.
- Verifying the SUT's own method calls (mocking the SUT itself) rather than its dependencies.
- Testing implementation details like the order of calls to getters.

## Esempi

### Buon esempio: Behavior Verification for side-effect outcomes

```java
import org.junit.jupiter.api.Test;
import static org.mockito.Mockito.*;
import static org.junit.jupiter.api.Assertions.*;

class NotificationServiceTest {

    @Test
    void shouldSendEmailWhenOrderIsShipped() {
        EmailService emailMock = mock(EmailService.class);
        Order order = new Order("ORD-001", "alice@example.com", "Alice");

        NotificationService notificationService = new NotificationService(emailMock);
        notificationService.notifyShipped(order);

        verify(emailMock).send(
            "alice@example.com",
            "Your order ORD-001 has been shipped!"
        );
    }

    @Test
    void shouldNotSendEmailWhenOrderIsCancelled() {
        EmailService emailMock = mock(EmailService.class);
        Order order = new Order("ORD-002", "bob@example.com", "Bob");

        NotificationService notificationService = new NotificationService(emailMock);
        notificationService.notifyCancelled(order);

        // Behavior Verification: verify email is NOT sent for cancellation
        verify(emailMock, never()).send(any(), any());
    }

    @Test
    void shouldSendNotificationExactlyOnce() {
        EmailService emailMock = mock(EmailService.class);
        Order order = new Order("ORD-003", "carol@example.com", "Carol");

        NotificationService notificationService = new NotificationService(emailMock);
        notificationService.notifyShipped(order);
        notificationService.notifyShipped(order); // duplicate call

        // Behavior Verification: exactly one email should be sent (deduplication)
        verify(emailMock, times(1)).send(eq("carol@example.com"), any());
    }

    @Test
    void shouldLogBeforeAndAfterEmailSent() {
        Logger loggerSpy = mock(Logger.class);
        EmailService emailMock = mock(EmailService.class);
        NotificationService notificationService = new NotificationService(emailMock, loggerSpy);

        notificationService.notifyShipped(new Order("ORD-004", "dave@test.com", "Dave"));

        InOrder inOrder = inOrder(loggerSpy, emailMock);
        inOrder.verify(loggerSpy).info(contains("Sending notification for ORD-004"));
        inOrder.verify(emailMock).send(eq("dave@test.com"), any());
        inOrder.verify(loggerSpy).info(contains("Notification sent for ORD-004"));
    }
}
```

### Cattivo esempio: Over-specifying with Behavior Verification

```java
import org.junit.jupiter.api.Test;
import static org.mockito.Mockito.*;

class NotificationServiceTestBad {

    @Test
    void testNotifyShipped() {
        EmailService emailMock = mock(EmailService.class);
        Logger loggerMock = mock(Logger.class);
        Order order = new Order("ORD-001", "alice@example.com", "Alice");
        NotificationService service = new NotificationService(emailMock, loggerMock);

        service.notifyShipped(order);

        // BAD: verifying irrelevant interactions
        verify(loggerMock).isInfoEnabled(); // implementation detail
        verify(loggerMock).info(anyString());
        verify(emailMock).send(anyString(), anyString());

        // BAD: verifyNoMoreInteractions adds no value here
        verifyNoMoreInteractions(emailMock, loggerMock);

        // BAD: over-specifying call counts that don't matter
        verify(emailMock, times(1)).send(any(), any());
        verify(loggerMock, times(2)).info(any()); // assumes exactly 2 log calls

        // BAD: verifying the SUT's own getter calls
        verify(order).getEmail(); // this is an implementation detail
        verify(order).getCustomerName(); // this too
    }

    @Test
    void testExcessiveOrdering() {
        EmailService emailMock = mock(EmailService.class);
        Order order = new Order("ORD-005", "eve@test.com", "Eve");
        NotificationService service = new NotificationService(emailMock, mock(Logger.class));

        service.notifyShipped(order);

        // BAD: verifying call order when it doesn't matter for correctness
        // send() is called once — ordering of a single call is meaningless
        InOrder inOrder = inOrder(emailMock);
        inOrder.verify(emailMock).send(any(), any());
    }
}
```

## Checklist

- [ ] I have confirmed that the SUT's primary outcome is a side effect not observable through state — Behavior Verification is justified.
- [ ] I have considered whether State Verification would be simpler and less brittle first.
- [ ] This test uses at most one Mock or Spy for behavior verification.
- [ ] I am verifying the minimum necessary interaction — no over-specification of call counts or ordering.
- [ ] I am not verifying incidental calls (getters, toString, toString, hashCode).
- [ ] I have not used `verifyNoMoreInteractions()` unless I specifically need to verify no unexpected calls.
- [ ] I have not mocked the SUT itself — only its dependencies.
- [ ] The test name reflects the interaction being verified: `shouldSendEmailWhenOrderIsShipped()`.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [State Verification](state-verification.md) | alternativo | Prefer State Verification when outcome is observable through state |
| [Mock Object](mock-object.md) | implementazione | Mocks are the primary tool for Behavior Verification |
| [Test Spy](test-spy.md) | implementazione | Spies provide an alternative for Behavior Verification |
| [Test Stub](test-stub.md) | confronto | Stubs control input; Behavior Verification checks output |
| [Test Double](test-double.md) | correlato | Behavior Verification uses Mocks and Spies as Test Doubles |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| xUnit Test Patterns (Meszaros, 2007) | 4 | 176-178 | Definizione di Behavior Verification |
| xUnit Test Patterns (Meszaros, 2007) | 4 | 177 | Confronto con State Verification |
| xUnit Test Patterns (Meszaros, 2007) | 11 | 544 | Behavior Verification con Mock Objects |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
