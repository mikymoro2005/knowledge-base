# Test Spy

> **Categoria**: testing
> **Priorita**: HIGH
> **ID Grafo**: `test-spy`

---

## Descrizione

A Test Spy records all calls made to it during the test execution, serving as an **observation point** that captures indirect outputs from the System Under Test (SUT). Unlike Mocks, which are self-validating and fail immediately on unexpected calls, Spies simply record interactions for later interrogation by the test method. After exercising the SUT, the test queries the Spy (e.g., `spy.getLoggedMessages()`) and performs assertions on the recorded calls. A special form is the **Self-Shunt**, where the test case itself implements a spy interface to capture calls. Spies occupy a middle ground between Stubs (pure control) and Mocks (control + self-validation).

## Quando usarlo

- When you need to verify what the SUT passed to a dependency (method arguments, call order) but want to keep the assertion logic explicit in the test.
- When the dependency's interface is simple and you want a lightweight alternative to a full Mock framework.
- When you want to combine observation with stubbing — a Spy can both record calls and return canned values.
- When using the Self-Shunt pattern, where the test class implements the spy interface itself for maximum simplicity.
- When you need to accumulate calls over multiple interactions and assert on the full history (e.g., "all logged messages contain a warning level").
- When the assertions on captured calls are complex enough to warrant custom assertion logic that doesn't fit the Mock framework's `verify()` syntax.

## Quando NON usarlo

- When you only need to control indirect input (return values) without observing interactions — use a Stub.
- When you need the test double to self-validate and fail automatically on unexpected calls — use a Mock.
- When the Spy's recording logic becomes as complex as the SUT's behavior — consider a Mock or Fake instead.
- When using a Mock framework is already established in the project and the Spy pattern would introduce inconsistency.
- When the calls being recorded are simple enough for a one-line `verify()` — don't build a Spy for what a Mock already does cleanly.

## Vantaggi

- **Explicit assertions**: The test method explicitly asserts on recorded calls, making the verification logic transparent and easy to read.
- **Flexibility**: Spies can record multiple types of information (call count, arguments, timestamps, call order) in a custom data structure.
- **Combination stubbing**: A single Spy can both provide canned answers (like a Stub) and record calls (like a Mock).
- **Self-Shunt simplicity**: The test class itself acts as the Spy, eliminating the need for a separate double class.
- **Custom assertions**: Complex or domain-specific assertions on interaction history are easier with a Spy than with Mock framework matchers.

## Svantaggi

- **Manual verification**: Unlike Mocks, Spies do not fail automatically — forgetting to assert on the recorded calls gives a false pass.
- **Boilerplate**: Each Spy requires custom recording infrastructure (lists, counters) and query methods (`getLoggedMessages()`, `getCallCount()`).
- **State management**: Spies accumulate state during the test; if reused across tests without reset, they cause test pollution.
- **No automatic failure messages**: When a Mock expectation fails, the framework provides a descriptive error. With a Spy, you must write your own failure messages.
- **Thread safety**: Hand-rolled Spies may not be thread-safe, requiring extra care for concurrent test scenarios.

## Regole

1. Always assert on the Spy's recorded data — a Spy that is never interrogated is dead code.
2. Reset the Spy's recording state before each test (ideally via a fresh instance in `@BeforeEach`).
3. Keep Spy implementations focused on a single responsibility — one Spy should record one type of interaction.
4. Provide intent-revealing query methods: `getSentEmails()` not `getRecords()`.
5. Document what calls are recorded and in what format, especially for team-maintained Spy classes.

## Best Practices

- Start with a Spy when the assertion on interactions is complex; simplify to a Mock when the verification becomes standard.
- Use the Self-Shunt pattern when the test class naturally implements the dependency interface (e.g., a `TestableOrderProcessor` extends `OrderProcessor`).
- Combine Spy recording with Stub return values when the SUT both reads from and writes to the same dependency.
- Name Spy query methods to match the domain: `getWarningMessages()`, `getSentNotifications()`, `getCapturedEvents()`.
- Prefer primitive collections (`List<String>`, `Map<String, Integer>`) for recording rather than complex custom objects.

## Errori comuni

- Creating a Spy but never asserting on the recorded data, making the test meaningless.
- Reusing a Spy instance across multiple tests without resetting its internal state.
- Making a Spy too generic (e.g., recording all method calls via reflection) instead of focused on the specific interaction.
- Building a Spy when a Mock framework's `ArgumentCaptor` would provide the same capability with less code.
- Exposing mutable recording state (e.g., returning a reference to the internal list) that the test can corrupt.

## Esempi

### Buon esempio: LoggerSpy records and exposes logged messages

```java
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import java.util.*;
import static org.junit.jupiter.api.Assertions.*;

// The Spy
class LoggerSpy implements Logger {
    private final List<String> infoMessages = new ArrayList<>();
    private final List<String> warningMessages = new ArrayList<>();
    private final List<String> errorMessages = new ArrayList<>();

    @Override
    public void info(String message) {
        infoMessages.add(message);
    }

    @Override
    public void warn(String message) {
        warningMessages.add(message);
    }

    @Override
    public void error(String message) {
        errorMessages.add(message);
    }

    public List<String> getInfoMessages() {
        return Collections.unmodifiableList(infoMessages);
    }

    public List<String> getWarningMessages() {
        return Collections.unmodifiableList(warningMessages);
    }

    public List<String> getErrorMessages() {
        return Collections.unmodifiableList(errorMessages);
    }

    public long getTotalCallCount() {
        return infoMessages.size() + warningMessages.size() + errorMessages.size();
    }

    public boolean containsWarningContaining(String text) {
        return warningMessages.stream().anyMatch(m -> m.contains(text));
    }
}

class PaymentProcessorTest {

    private LoggerSpy loggerSpy;
    private PaymentGateway stubGateway;
    private PaymentProcessor processor;

    @BeforeEach
    void setUp() {
        loggerSpy = new LoggerSpy();
        stubGateway = mock(PaymentGateway.class);
        processor = new PaymentProcessor(stubGateway, loggerSpy);
    }

    @Test
    void shouldLogInfoWhenPaymentSucceeds() {
        when(stubGateway.charge(any())).thenReturn(PaymentResult.SUCCESS);

        processor.processPayment(new Payment("order-1", 100.0));

        assertEquals(1, loggerSpy.getTotalCallCount());
        assertEquals(1, loggerSpy.getInfoMessages().size());
        assertTrue(loggerSpy.getInfoMessages().get(0).contains("Payment successful"));
    }

    @Test
    void shouldLogWarningWhenPaymentFails() {
        when(stubGateway.charge(any())).thenReturn(PaymentResult.FAILED);

        processor.processPayment(new Payment("order-2", 50.0));

        assertTrue(loggerSpy.containsWarningContaining("Payment failed"));
        assertEquals(0, loggerSpy.getInfoMessages().size());
    }

    @Test
    void shouldLogErrorWhenGatewayThrowsException() {
        when(stubGateway.charge(any())).thenThrow(new GatewayTimeoutException("Connection timed out"));

        processor.processPayment(new Payment("order-3", 200.0));

        assertEquals(1, loggerSpy.getErrorMessages().size());
        assertTrue(loggerSpy.getErrorMessages().get(0).contains("Gateway error"));
    }
}
```

### Cattivo esempio: Spy with mutable state exposed and no assertions

```java
// BAD: exposing mutable internal state
class NotifierSpyBad implements Notifier {
    final List<String> sentMessages = new ArrayList<>(); // BAD: public, mutable field

    @Override
    public void send(String message) {
        sentMessages.add(message);
    }
}

class OrderServiceTestBad {
    @Test
    void testNotifyCustomer() {
        NotifierSpyBad spy = new NotifierSpyBad();
        OrderService service = new OrderService(spy);

        service.placeOrder(new Order("order-99"));

        // BAD: no assertions on the Spy — test passes silently even if nothing was sent
        // The test should assert on spy.sentMessages.size() or similar
    }

    @Test
    void testNotifyCustomerAgain() {
        NotifierSpyBad spy = new NotifierSpyBad();
        OrderService service = new OrderService(spy);

        service.placeOrder(new Order("order-100"));

        // BAD: using the mutable field directly instead of a query method
        assertEquals(2, spy.sentMessages.size());
        // This works by accident but is fragile — the field is mutable and could be modified elsewhere.
    }
}
```

## Checklist

- [ ] I actively assert on the Spy's recorded data — the Spy is not dead code.
- [ ] A fresh Spy instance (or cleared state) is provided for each test.
- [ ] Query methods return unmodifiable views or copies to prevent test code from corrupting recorded data.
- [ ] I considered whether a Mock framework's `ArgumentCaptor` would be simpler than a custom Spy.
- [ ] The Spy has focused recording — it captures only the interactions relevant to its purpose.
- [ ] I have not given the Spy both recording and complex business logic — separation of concerns is maintained.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Test Double](test-double.md) | generalizzazione | Spy is a specific kind of Test Double for observation points |
| [Mock Object](mock-object.md) | confronto | Mock self-validates; Spy records for later interrogation |
| [Test Stub](test-stub.md) | confronto | Stub controls input; Spy observes output |
| [Behavior Verification](behavior-verification.md) | complementare | Spy enables Behavior Verification through recorded call history |
| [State Verification](state-verification.md) | alternativo | State Verification is preferred when outcome is observable via state |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| xUnit Test Patterns (Meszaros, 2007) | 11 | 556-560 | Definizione e implementazione di Test Spy |
| xUnit Test Patterns (Meszaros, 2007) | 11 | 559 | Self-Shunt pattern: test case as Spy |
| xUnit Test Patterns (Meszaros, 2007) | 11 | 560 | Confronto Spy vs Stub vs Mock |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
