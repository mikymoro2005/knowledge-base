# Sensing and Separation

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `sensing-separation`

---

## Descrizione

Sensing and Separation are the two fundamental reasons for breaking dependencies in legacy code. Sensing means breaking dependencies to get observations out — you need to detect effects through return values, state changes, or mock interactions. Separation means breaking dependencies to get code into a test harness by removing compile-time or link-time dependencies that prevent the code from running in a test environment. These two concerns are distinct but often addressed by the same dependency-breaking technique. Faking collaborators is achieved through Fake objects (simpler, manually written, focused on state) or Mock objects (framework-based, focused on interaction verification), each suited to different contexts.

## Quando usarlo

- Use SENSING when you need to observe what a method does but its effects are hidden (void methods, writes to database, sends to network)
- Use SEPARATION when a class or method has compile-time dependencies that prevent it from being instantiated or run in a test environment
- Use Fake objects when you need to capture state for later assertion (simple, no framework required)
- Use Mock objects when you need to verify that specific interactions occurred (method called with exact parameters, order of calls)
- Apply both concepts in sequence: first separate the code from its dependencies, then sense what it does

## Quando NON usarlo

- Do not use sensing via mocks when you can observe the effect through a simple return value
- Do not use separation when the dependency is lightweight and can be used directly in tests (e.g., in-memory data structures)
- Avoid complex mock setups that verify implementation details rather than behavior
- Fake objects are not suitable when you need to verify call order or exact invocation count
- Mock objects are overkill when you only need to capture state — use a Fake object instead

## Vantaggi

- Provides a clear decision framework: "Am I breaking this dependency for sensing or separation?"
- Sensing reveals hidden behavior — void methods, side effects, and collaborator interactions
- Separation enables tests in environments where production dependencies (database, network, file system) are unavailable
- Fakes are simple, fast, and easy to understand — no mocking framework required
- Mocks provide precise interaction verification — exact call counts, parameter matching, call ordering
- The same dependency-breaking technique often serves both sensing and separation simultaneously

## Svantaggi

- Overuse of mocks leads to brittle tests that break on refactoring
- Fakes must be maintained to stay in sync with the real implementation
- Separation sometimes requires more invasive changes than sensing alone would need
- Developers often conflate sensing and separation, applying the wrong technique
- Mock-based sensing can verify implementation details rather than observable behavior, reducing test value

## Regole

1. ALWAYS identify whether you are breaking a dependency for sensing, separation, or both
2. Prefer sensing through observable effects (return values, public state) before using mocks
3. Use Fake objects for sensing state changes — they are simpler and less brittle than mocks
4. Use Mock objects for sensing interaction patterns — call occurrence, order, and parameters
5. Separation must be addressed first if the code cannot even be compiled or loaded into the test harness

## Best Practices

- When both sensing and separation are needed, start with separation (get code into the test harness), then add sensing
- Write a Fake object when you need to simulate a collaborator's state across multiple test methods
- Use a mock for a single test when the interaction pattern is what matters (e.g., "was the email sent to the right address?")
- Avoid mocking value objects — mock at the architectural boundary (database, network, file system, external API)
- Document which dependencies were broken for sensing and which for separation
- After separation is achieved, consider if a simpler testing approach avoids sensing altogether

## Errori comuni

- Using Mock objects for sensing when a Fake would be simpler and produce less brittle tests
- Breaking dependencies for separation but forgetting to verify the behavior (sensing) afterward
- Mocking internal implementation details (e.g., verifying that the code called `repository.findAll()`) instead of observable behavior
- Not separating enough — the test still touches the database because dependencies were incompletely broken
- Over-separating — breaking dependencies that do not block compilation or testing, adding unnecessary complexity
- Using a mocking framework without understanding whether the test is sensing or separating

## Esempi

### ✅ Buon esempio

Sensing via Fake Logger and Separation via Extract Interface:

```java
// Production class with dependencies that block both sensing and separation
public class OrderService {
    private Database database;
    private EmailService emailService;
    private AuditLogger auditLogger;

    public OrderService() {
        // Production dependencies — block SEPARATION (can't compile/run in test)
        this.database = new PostgresDatabase("jdbc:postgresql://prod-db/orders");
        this.emailService = new SmtpEmailService("smtp.company.com");
        this.auditLogger = new FileAuditLogger("/var/log/orders.log");
    }

    public void placeOrder(Order order) {
        database.save(order);
        emailService.sendOrderConfirmation(order);
        auditLogger.log("Order placed: " + order.getId());
    }
}

// Step 1: SEPARATION — break compile-time dependencies via Extract Interface
public interface Database {
    void save(Order order);
}

public interface EmailService {
    void sendOrderConfirmation(Order order);
}

public interface AuditLogger {
    void log(String message);
}

// Modify constructor to accept interfaces
public class OrderService {
    private Database database;
    private EmailService emailService;
    private AuditLogger auditLogger;

    public OrderService(Database db, EmailService email, AuditLogger audit) {
        this.database = db;
        this.emailService = email;
        this.auditLogger = audit;
    }

    public void placeOrder(Order order) {
        database.save(order);
        emailService.sendOrderConfirmation(order);
        auditLogger.log("Order placed: " + order.getId());
    }
}

// Step 2: SENSING — use Fake objects to observe effects
public class OrderServiceTest {
    // Fake for sensing — captures state for later assertion
    class FakeDatabase implements Database {
        private Order savedOrder;
        public void save(Order order) { this.savedOrder = order; }
        public Order getSavedOrder() { return savedOrder; }
    }

    // Fake for sensing — captures interaction
    class FakeEmailService implements EmailService {
        private Order lastConfirmation;
        public void sendOrderConfirmation(Order order) { this.lastConfirmation = order; }
        public Order getLastConfirmation() { return lastConfirmation; }
    }

    // Fake for sensing — captures log messages
    class FakeAuditLogger implements AuditLogger {
        private String lastMessage;
        public void log(String msg) { this.lastMessage = msg; }
        public String getLastMessage() { return lastMessage; }
    }

    @Test
    public void placeOrder_savesToDatabaseAndSendsConfirmation() {
        FakeDatabase db = new FakeDatabase();
        FakeEmailService email = new FakeEmailService();
        FakeAuditLogger audit = new FakeAuditLogger();
        OrderService service = new OrderService(db, email, audit);
        Order order = new Order(42);

        service.placeOrder(order);

        // Sensing via Fake objects — observe state changes
        assertNotNull(db.getSavedOrder());
        assertEquals(42, db.getSavedOrder().getId());
        assertNotNull(email.getLastConfirmation());
        assertEquals(42, email.getLastConfirmation().getId());
        assertTrue(audit.getLastMessage().contains("42"));
    }
}

// Alternative: Sensing via Mock (when interaction verification matters)
import static org.mockito.Mockito.*;

@Test
public void placeOrder_auditLogsOrderPlacement() {
    Database db = mock(Database.class);
    EmailService email = mock(EmailService.class);
    AuditLogger audit = mock(AuditLogger.class);
    OrderService service = new OrderService(db, email, audit);
    Order order = new Order(42);

    service.placeOrder(order);

    // Mock-based sensing: verify exact interaction
    verify(audit).log("Order placed: 42");
}
```

### ❌ Cattivo esempio

Using Mock for sensing when a Fake is more appropriate:

```java
// BAD: Using Mock to verify state that a Fake would capture more cleanly
@Test
public void placeOrder_savesOrderWithCorrectStatus() {
    Database db = mock(Database.class);
    EmailService email = mock(EmailService.class);
    AuditLogger audit = mock(AuditLogger.class);
    OrderService service = new OrderService(db, email, audit);
    Order order = new Order(42);

    service.placeOrder(order);

    // BAD: Mock-based sensing verifies a method call, not the resulting state
    ArgumentCaptor<Order> captor = ArgumentCaptor.forClass(Order.class);
    verify(db).save(captor.capture());
    Order saved = captor.getValue();

    // This would be simpler with a Fake that stores the saved order
    assertEquals(OrderStatus.PENDING, saved.getStatus());
}
```

This is a bad example because a Fake `Database` would naturally capture the saved order for later assertion. The mocking framework adds complexity (ArgumentCaptor, verify call) where a simple Fake class would suffice. The result is a more brittle test that knows about the `save()` method signature instead of just checking the observable outcome.

## Checklist

- [ ] Have I identified which dependencies block SEPARATION (cannot compile/run the code)?
- [ ] Have I identified which dependencies block SENSING (cannot observe the effect)?
- [ ] Did I address separation first, then sensing?
- [ ] Did I choose the simplest sensing technique (Fake over Mock when possible)?
- [ ] Are my Fakes simple enough to trust — not replicating the production logic?
- [ ] Are my Mocks only verifying interaction patterns, not implementation details?
- [ ] Can I observe the effect through a simpler mechanism (return value, public state)?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Dependency Breaking](dependency-breaking.md) | extends | Concrete techniques for achieving sensing and separation |
| [Seam Model](seam-model.md) | prerequisite | Seams identify where to break for sensing and separation |
| [Effect Analysis](effect-analysis.md) | relates | Identifies where effects need sensing |
| [Characterization Tests](characterization-tests.md) | relates | Tests written after sensing and separation are achieved |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Working Effectively with Legacy Code | 11 | 115-126 | Sensing and Separation as motivations for breaking dependencies |
| Working Effectively with Legacy Code | 25 | 295-310 | Techniques categorized by sensing vs. separation utility |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
