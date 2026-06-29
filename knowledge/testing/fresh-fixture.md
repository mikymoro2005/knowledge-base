# Fresh Fixture

> **Categoria**: testing
> **Priorita**: CRITICAL
> **ID Grafo**: `fresh-fixture`

---

## Descrizione

Fresh Fixture is a test pattern in which each test method builds its own test fixture from scratch, ensuring no shared state between tests. Every test receives a clean, isolated environment, making tests fully independent and safe to execute in parallel. While this approach is slower for complex domain objects (each test rebuilds its own data), it eliminates the risks of test pollution and order dependencies. The pattern recommends using **Creation Methods** (factory methods like `createCustomerWithOverdueInvoice()`) to reduce the duplication that comes from building fresh fixtures in every test. The contrasting pattern is **Shared Fixture**, where setup is performed once and reused across tests — faster but riskier for correctness.

## Quando usarlo

- By default — every test should start with a Fresh Fixture unless there is a proven performance need for sharing.
- When tests must be fully independent and runnable in any order (the default for well-designed test suites).
- When running tests in parallel (CI, multi-threaded test execution) — Fresh Fixtures eliminate race conditions from shared mutable state.
- When the cost of building the fixture is negligible compared to the test's total runtime.
- When you want maximum confidence that a test failure is caused by the SUT, not by leftover state from a previous test.

## Quando NON usarlo

- When building the fixture is prohibitively expensive (e.g., starting an application server, populating a large database) and the fixture is immutable.
- When the shared fixture is immutable and thread-safe — sharing it is safe and improves performance.
- When the fixture is read-only data used across hundreds of tests (e.g., reference data, configuration objects).
- When the test suite is already proven to have no order-dependency issues and the shared fixture is carefully managed.
- When the time saved by sharing is significant enough to justify the added complexity of fixture cleanup.

## Vantaggi

- **Test independence**: No test can affect another test's state — the order of execution is irrelevant.
- **Parallel safety**: Tests can run in parallel without any synchronization or isolation concerns.
- **Deterministic failures**: A test failure is always caused by the test's own logic or the SUT, never by leftover state.
- **Debuggability**: Failed tests can be re-run individually with the exact same state, making debugging reliable.
- **Simpler teardown**: With Fresh Fixtures, teardown can be minimal (just resetting mocks) since the fixture will be discarded.

## Svantaggi

- **Performance**: Building the fixture from scratch for each test can be slow, especially for complex domain objects.
- **Duplication**: Without Creation Methods, each test repeats the same object construction logic.
- **Resource usage**: Memory and CPU overhead from repeatedly allocating and discarding objects.
- **Setup noise**: The fixture building code can dominate the test method, obscuring the behavior being tested.
- **Readability**: Without abstraction (Creation Methods), the test's intent can be buried in object construction details.

## Regole

1. Every test must create its own fixture — never share mutable state between tests.
2. Immutable, read-only objects can be shared (e.g., constants, reference data) but should be documented as thread-safe.
3. Use `@BeforeEach` for common fixture setup, but ensure each test can customize the fixture without affecting other tests.
4. Never rely on test execution order (JUnit does not guarantee it, though it may appear to).
5. If a shared fixture is absolutely necessary, guarantee immutability and proper cleanup in `@AfterAll`.

## Best Practices

- Use Creation Methods (factory methods) to encapsulate object construction, keeping each test method focused on the scenario being tested.
- Use the Object Mother pattern for reusable, intent-revealing test data builders: `aCustomer().withOverdueInvoice().build()`.
- Move expensive but immutable setup to `@BeforeAll` (one-time class-level setup) and mutable setup to `@BeforeEach` (per-test setup).
- Profile your tests: if Fresh Fixture overhead is measurable, target optimization at the most expensive fixture builders.
- Combine Fresh Fixture with dependency injection: inject fresh stubs/fakes into the SUT in each test's setup.

## Errori comuni

- Accidentally sharing fixtures via static fields or `@BeforeAll` setup that populates mutable objects reused across tests.
- Forgetting to reset mocks between tests when using a shared Mockito configuration — use `@Mock` with `@ExtendWith(MockitoExtension.class)` to auto-reset.
- Using `@BeforeAll` to set up mutable state that should be fresh per test — this introduces hidden dependency between tests.
- Building fixtures inline in every test without Creation Methods, leading to massive duplication and maintenance burden.
- Assuming test execution order based on observed behavior when JUnit does not guarantee alphabetical or declaration-order execution.

## Esempi

### Buon esempio: Fresh Fixture with Creation Methods

```java
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import java.time.LocalDate;
import static org.junit.jupiter.api.Assertions.*;

class OrderServiceTest {

    private InMemoryOrderRepository orderRepo;
    private OrderService orderService;

    @BeforeEach
    void setUp() {
        // Fresh fixture: clean repository for each test
        orderRepo = new InMemoryOrderRepository();
        orderService = new OrderService(orderRepo);
    }

    @Test
    void shouldFindOrdersPlacedInDateRange() {
        // Each test builds its own data using Creation Methods
        Order order1 = createOrder("ORD-001", LocalDate.of(2026, 6, 1), "Alice");
        Order order2 = createOrder("ORD-002", LocalDate.of(2026, 6, 15), "Bob");
        Order order3 = createOrder("ORD-003", LocalDate.of(2026, 5, 20), "Carol");
        orderRepo.save(order1);
        orderRepo.save(order2);
        orderRepo.save(order3);

        List<Order> results = orderService.findOrdersBetween(
                LocalDate.of(2026, 6, 1), LocalDate.of(2026, 6, 30));

        assertEquals(2, results.size());
        assertTrue(results.stream().anyMatch(o -> o.getId().equals("ORD-001")));
        assertTrue(results.stream().anyMatch(o -> o.getId().equals("ORD-002")));
    }

    @Test
    void shouldReturnEmptyListWhenNoOrdersMatch() {
        // Building minimal fixture for a specific scenario
        Order oldOrder = createOrder("ORD-004", LocalDate.of(2026, 4, 1), "Dave");
        orderRepo.save(oldOrder);

        List<Order> results = orderService.findOrdersBetween(
                LocalDate.of(2026, 7, 1), LocalDate.of(2026, 7, 31));

        assertTrue(results.isEmpty());
    }

    // Creation Method: hides construction complexity
    private Order createOrder(String id, LocalDate date, String customer) {
        return new Order(id, customer, date, OrderStatus.PLACED,
                List.of(new OrderLine("book", 1, 29.99)));
    }
}
```

### Cattivo esempio: Shared mutable fixture causing test pollution

```java
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class OrderServiceTestBad {

    // BAD: shared mutable state across tests
    private static InMemoryOrderRepository sharedRepo;
    private static OrderService orderService;

    @BeforeAll
    static void setUpOnce() {
        sharedRepo = new InMemoryOrderRepository(); // shared across ALL tests
        orderService = new OrderService(sharedRepo);

        // BAD: seeding data that all tests share and mutate
        sharedRepo.save(new Order("ORD-001", "Alice", LocalDate.now(), OrderStatus.PLACED, List.of()));
    }

    @Test
    void testFindOrderById() {
        // This test assumes ORD-001 exists from @BeforeAll
        Optional<Order> found = orderService.findOrderById("ORD-001");
        assertTrue(found.isPresent());
    }

    @Test
    void testCancelOrder() {
        // BAD: this test cancels ORD-001, which testFindOrderById also uses
        orderService.cancelOrder("ORD-001");

        // If testFindOrderById runs after this, it fails because ORD-001 was cancelled!
        // Test execution order is NOT guaranteed by JUnit.
    }

    @Test
    void testDeleteOrder() {
        // BAD: deleting shared data that other tests rely on
        orderService.deleteOrder("ORD-001");
        assertTrue(orderService.findOrderById("ORD-001").isEmpty());
    }
}
```

## Checklist

- [ ] Every test starts with its own fresh fixture — no mutable state is shared between tests.
- [ ] Creation Methods are used to encapsulate object construction and reduce duplication.
- [ ] `@BeforeEach` is used for per-test setup, not `@BeforeAll` for mutable shared state.
- [ ] Mocks and stubs are fresh for each test (or properly reset).
- [ ] The test suite can run in any order without failures (verified by running with `@TestMethodOrder(MethodName.class)` in random order).
- [ ] Tests can safely run in parallel (verified with JUnit 5's `@Execution(ExecutionMode.CONCURRENT)`).
- [ ] If a shared fixture is used for performance, it is immutable and documented as shared.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Creation Method](creation-method.md) | complementare | Creation Methods reduce duplication when building fresh fixtures |
| [Four-Phase Test](four-phase-test.md) | complementare | Four-Phase Test provides the structural pattern for Fresh Fixture setup |
| [Fake Object](fake-object.md) | complementare | Fakes with fresh instances per test support the Fresh Fixture pattern |
| [Clean Tests](clean-tests.md) | correlato | Clean tests depend on independent, fresh fixtures |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| xUnit Test Patterns (Meszaros, 2007) | 9 | 308-312 | Definizione del pattern Fresh Fixture |
| xUnit Test Patterns (Meszaros, 2007) | 9 | 310 | Confronto Fresh Fixture vs Shared Fixture |
| xUnit Test Patterns (Meszaros, 2007) | 9 | 312 | Quando preferire Fresh Fixture |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
