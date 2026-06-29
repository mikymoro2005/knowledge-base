# Mock Object

> **Categoria**: testing
> **Priorita**: CRITICAL
> **ID Grafo**: `mock-object`

---

## Descrizione

A Mock Object expects specific calls with specific arguments and fails the test immediately if the SUT interacts with it incorrectly. Mock Objects implement **Behavior Verification** — they verify not only that the SUT produced the correct outcome, but that it reached that outcome through the expected interactions. Mocks are configured during test setup (declaring expected calls) and are self-validating during teardown (verifying that all expected calls occurred). While Stubs help the SUT run a particular path, Mocks check **how** the SUT runs that path.

## Quando usarlo

- When the SUT's primary outcome is a side effect that cannot be observed through state (e.g., sending an email, logging a message, publishing an event, writing to a queue).
- When you need to verify that the SUT calls a specific method with exact arguments, in a specific order, or a specific number of times.
- When the dependency's behavior has no observable effect on the SUT's state, so only interaction verification can confirm correct behavior.
- When testing that an operation was NOT performed (e.g., verifying that `sendEmail()` was never called when validation fails).
- When using Test-Driven Development to drive out an interaction-based design, specifying the contract between the SUT and its dependencies.

## Quando NON usarlo

- When a Stub would suffice — if you only need to control indirect input and the outcome is observable via state, prefer a Stub.
- When the SUT's behavior is better verified by checking its final state or return value (State Verification is simpler and less brittle).
- When the Mock configuration becomes so complex that it obscures what is being tested — consider a Fake instead.
- When testing through a real integration point is feasible and deterministic — integration tests with real dependencies provide more confidence.
- When you find yourself verifying implementation details that are subject to frequent refactoring — the Mock is now testing the wrong thing.

## Vantaggi

- **Interaction precision**: Can verify exact method calls, argument values, invocation count, and ordering — unmatched by any other double type.
- **Side-effect coverage**: Enables testing of outcomes that don't change state (emails, logs, events, notifications).
- **Self-validating**: Mocks fail the test automatically during teardown if expected interactions did not occur, providing clear failure messages.
- **Design feedback**: Frequent need for Mocks can surface design issues — if a class is hard to test without Mocks, its API may be poorly factored.
- **Impossible scenarios**: Can verify negative scenarios like "method X was never called" or "method X was called exactly once".

## Svantaggi

- **Brittle tests**: Over-specifying interactions means tests break on legitimate refactoring that changes internal implementation but preserves external behavior.
- **Implementation coupling**: Mocks test HOW something is done, not WHAT the result is — the test is tightly coupled to implementation details.
- **Complex setup**: Mock expectations must be declared before exercise, creating a "tell a story" burden that can be hard to read.
- **False positives**: Tests pass with Mocks even when the real dependency behaves differently (e.g., argument mismatches the real API's expectations).
- **Overspecification risk**: It is tempting to verify everything, including calls that are irrelevant to the tested behavior.

## Regole

1. Use at most one Mock (or Spy) per test — additional Mocks make the test hard to understand and maintain.
2. Mock only the methods that the SUT must call for the scenario being tested — do not mock getters or internal calls.
3. Configure expectations for the minimum necessary interaction — prefer `verify(mock).method(arg)` over `verify(mock, times(1)).method(arg)` unless the count matters.
4. Use argument matchers wisely: prefer specific expected values (`verify(mock).send("hello")`) over catch-all matchers (`verify(mock).send(any())`) when the argument matters.
5. Do not use Mocks for value objects (entities, DTOs, collections) — use real instances or builders.

## Best Practices

- Keep Mock expectations inside the test method, not in `@BeforeEach` setup, so the relationship between setup and verification is clear.
- Use the Mock's framework's built-in verification rather than manual verification flags — this ensures clear failure messages.
- Name tests to reflect the interaction being verified: `shouldSendConfirmationEmailWhenOrderIsPlaced()`.
- Pair Mocks with Stubs for other dependencies: one Mock for interaction verification, Stubs for everything else.
- Consider whether the interaction is truly a behavioral contract or merely an implementation detail — the former justifies a Mock, the latter does not.

## Errori comuni

- Using Mocks for everything, including cases where a simple Stub plus State Verification would be simpler and more robust.
- Mocking value objects or return types instead of using real instances, creating brittle, hard-to-read tests.
- Over-specifying with `times(1)` when the only thing that matters is that the method was called at least once.
- Forgetting to stub a method that the SUT calls before the Mock's expected method — the test fails with a confusing NullPointerException.
- Using `verifyNoMoreInteractions()` as a default pattern — this over-specifies and breaks on the slightest change.

## Esempi

### Buon esempio: Mock verifies that an email is sent with correct parameters

```java
import org.junit.jupiter.api.Test;
import static org.mockito.Mockito.*;
import static org.junit.jupiter.api.Assertions.*;

class UserRegistrationTest {

    @Test
    void shouldSendWelcomeEmailWhenUserRegisters() {
        // Stub for the repository — we don't verify interactions on it
        UserRepository userRepo = mock(UserRepository.class);
        when(userRepo.save(any())).thenAnswer(inv -> {
            User u = inv.getArgument(0);
            u.setId(42L);
            return u;
        });

        // Mock for the email service — we verify the interaction
        EmailService emailMock = mock(EmailService.class);

        UserRegistration registration = new UserRegistration(userRepo, emailMock);

        User registered = registration.register("alice@example.com", "Alice");

        assertEquals("alice@example.com", registered.getEmail());

        // Verify that sendWelcome was called with exactly the registered user's email and name
        verify(emailMock).sendWelcome("alice@example.com", "Alice");
    }

    @Test
    void shouldNotSendEmailWhenRegistrationFailsValidation() {
        UserRepository userRepo = mock(UserRepository.class);
        EmailService emailMock = mock(EmailService.class);

        UserRegistration registration = new UserRegistration(userRepo, emailMock);

        assertThrows(IllegalArgumentException.class, () ->
            registration.register("invalid", ""));

        verify(emailMock, never()).sendWelcome(any(), any());
    }

    @Test
    void shouldCallRepositoryAndEmailInOrder() {
        UserRepository userRepo = mock(UserRepository.class);
        when(userRepo.save(any())).thenAnswer(inv -> {
            User u = inv.getArgument(0);
            u.setId(42L);
            return u;
        });
        EmailService emailMock = mock(EmailService.class);

        UserRegistration registration = new UserRegistration(userRepo, emailMock);
        registration.register("bob@test.com", "Bob");

        InOrder inOrder = inOrder(userRepo, emailMock);
        inOrder.verify(userRepo).save(any());
        inOrder.verify(emailMock).sendWelcome(any(), any());
    }
}
```

### Cattivo esempio: Over-mocking and verifying irrelevant details

```java
import org.junit.jupiter.api.Test;
import static org.mockito.Mockito.*;

class UserRegistrationTestBad {

    @Test
    void testRegister() {
        UserRepository userRepo = mock(UserRepository.class);
        EmailService emailMock = mock(EmailService.class);
        Logger loggerMock = mock(Logger.class);

        when(userRepo.save(any())).thenAnswer(inv -> {
            User u = inv.getArgument(0);
            u.setId(1L);
            return u;
        });

        UserRegistration registration = new UserRegistration(userRepo, emailMock, loggerMock);

        User user = registration.register("x@y.com", "X");

        // BAD: verifying interactions on the UserRepository (should be a Stub only)
        verify(userRepo).save(any());
        verify(userRepo).flush();

        // BAD: verifying logging details that don't affect correctness
        verify(loggerMock).info(contains("Registered user"));

        // BAD: verifyNoMoreInteractions adds no value here
        verifyNoMoreInteractions(userRepo, emailMock, loggerMock);

        // The real assertion (user.getEmail()) is completely absent!
    }
}
```

## Checklist

- [ ] I have verified that a Mock is the correct double — the outcome is a side effect, not an observable state change.
- [ ] This test uses at most one Mock for behavior verification; all other doubles are Stubs.
- [ ] Mock expectations are defined within the test method, not in shared setup.
- [ ] I mock only the methods the SUT must call for the scenario being tested.
- [ ] I use specific argument values or necessary matchers — not `any()` where exact values matter.
- [ ] I have not used `verifyNoMoreInteractions()` unless there is a specific reason to verify no unexpected calls.
- [ ] I prefer `verify(mock).method(arg)` over `verify(mock, times(1)).method(arg)` unless call count is semantically meaningful.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Test Double](test-double.md) | generalizzazione | Mock is a specific kind of Test Double for behavior verification |
| [Test Stub](test-stub.md) | confronto | Stub controls indirect input; Mock verifies interaction |
| [Test Spy](test-spy.md) | confronto | Spy records calls for post-hoc assertion; Mock is self-validating |
| [Behavior Verification](behavior-verification.md) | complementare | Mock Objects are the primary vehicle for Behavior Verification |
| [State Verification](state-verification.md) | alternativo | State Verification is preferred when the outcome is observable via state |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| xUnit Test Patterns (Meszaros, 2007) | 11 | 544-551 | Definizione e implementazione di Mock Object |
| xUnit Test Patterns (Meszaros, 2007) | 11 | 547 | Mock vs Stub: tabella comparativa |
| xUnit Test Patterns (Meszaros, 2007) | 11 | 550 | Self-validating nature of Mock Objects |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
