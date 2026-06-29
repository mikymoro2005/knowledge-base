# Creation Method

> **Categoria**: testing
> **Priorita**: HIGH
> **ID Grafo**: `creation-method`

---

## Descrizione

A Creation Method is a factory method used within a test suite to build ready-to-use test objects, encapsulating construction complexity behind an **Intent-Revealing Name** such as `createCustomerWithOverdueInvoice()`. Creation Methods implement the **Delegated Setup** pattern: each test method calls one or more creation methods from within its own body (or `@BeforeEach`), hiding the details of object construction. This reduces test code duplication, improves readability, and ensures that changes to object constructors require updating only the creation method, not every test.

## Quando usarlo

- When multiple tests need to create similar domain objects (entities, aggregates, DTOs) with slightly different configurations.
- When the object under test has a complex constructor with many parameters, most of which are irrelevant to the specific test scenario.
- When you want to communicate intent through method names: `createExpiredSubscription()` is more readable than constructing a `Subscription` with a specific date in the past.
- When the domain object's constructor frequently changes (new fields, reordered parameters) — the Creation Method localizes the impact.
- As part of the **Fresh Fixture** pattern, where each test builds its own data but uses Creation Methods to avoid repetition.

## Quando NON usarlo

- When the object is simple enough (1-2 parameters) that inline construction is just as readable (e.g., `new EmailAddress("user@example.com")`).
- When the Creation Method would need too many parameters or overloads, indicating the domain model itself may need refactoring.
- When the Creation Method duplicates actual domain factory logic — tests should not reimplement production building logic.
- When using the **Object Mother** pattern is more appropriate — Creation Methods are simpler and test-local; Object Mothers are shared across test classes.
- When the Creation Method is only used by one test — inline construction is fine for single-use scenarios.

## Vantaggi

- **Reduced duplication**: Object construction logic is written once and reused across many tests.
- **Intent-revealing names**: Method names express the test scenario, not the construction details: `createBookWithLowStock()` vs setting `stock = 3` manually.
- **Encapsulation**: Constructor changes are localized — update the Creation Method instead of every test.
- **Readability**: Test methods focus on the scenario and assertions, not on constructor parameters.
- **Consistency**: All tests use the same construction logic, reducing variance and potential mistakes.
- **Default values**: Creation Methods can provide sensible defaults, so each test only overrides what matters.

## Svantaggi

- **Hidden details**: Readers may not know what the default values are unless they read the Creation Method implementation.
- **Over-abstraction**: Too many methods with slight variations can become hard to navigate.
- **Rigid defaults**: If the defaults become outdated, tests may pass with invalid default data.
- **Maintenance**: Creation Methods need to be kept in sync with the domain model's evolving constructor and invariants.
- **Parameter explosion**: Some test scenarios require so many variations that the Creation Method needs many parameters, defeating its purpose.

## Regole

1. Use **Intent-Revealing Names**: the method name must describe the scenario, not the construction mechanism (e.g., `createCustomerWithOverdueInvoice()` not `createCustomerWithInvoiceAndDate()`).
2. Provide sensible defaults for all parameters that are not relevant to the specific test scenario.
3. Keep Creation Methods in the test class or a test-specific helper class — never mix them with production code.
4. Do not put assertions inside Creation Methods — their sole purpose is to build objects.
5. Limit each Creation Method to a single responsibility: build one type of object in one specific configuration.

## Best Practices

- Follow the pattern `create<ObjectName><Scenario>()` for consistency: `createUserWithAdminRole()`, `createOrderWithNoItems()`.
- Use a Builder alongside or instead of Creation Methods when the object has many optional parameters.
- Keep Creation Methods short (typically 3-10 lines) — if they grow too long, extract sub-methods or use a Builder.
- Document what default values are used in a comment next to the Creation Method or in a test configuration class.
- Combine Creation Methods: `createUserWithRole(createAdminRole())` composes smaller Creation Methods.
- Use overloaded Creation Methods for common variations: `createOrder()` (defaults), `createOrderWithItems(int count)`, `createOrderForCustomer(String customerId)`.

## Errori comuni

- **Copying object setup between tests** instead of extracting a Creation Method — the first sign of duplication.
- Hard-coding test data as literals in each test (e.g., `new Customer("John", "Doe", "john@test.com", ...)` in every test).
- Creating a single, monolithic Creation Method with many boolean/toggle parameters — prefer separate named methods.
- Putting Creation Methods in the production source tree — they belong in `src/test/java`.
- Over-parameterizing Creation Methods — if the method needs 8+ parameters, use a Builder or Object Mother instead.

## Esempi

### Buon esempio: Creation Methods with intent-revealing names

```java
import org.junit.jupiter.api.Test;
import java.time.LocalDate;
import static org.junit.jupiter.api.Assertions.*;

class InvoiceServiceTest {

    private final InMemoryInvoiceRepository invoiceRepo = new InMemoryInvoiceRepository();
    private final InvoiceService invoiceService = new InvoiceService(invoiceRepo);

    @Test
    void shouldApplyLateFeeToOverdueInvoice() {
        Invoice overdueInvoice = createOverdueInvoice("INV-001", 500.0, 15); // 15 days overdue

        invoiceRepo.save(overdueInvoice);
        invoiceService.applyLateFees();

        Invoice updated = invoiceRepo.findById("INV-001").orElseThrow();
        assertEquals(500.0 + 500.0 * 0.02, updated.getTotal(), 0.01);
    }

    @Test
    void shouldNotApplyLateFeeToPaidInvoice() {
        Invoice paidInvoice = createPaidInvoice("INV-002", 300.0);

        invoiceRepo.save(paidInvoice);
        invoiceService.applyLateFees();

        Invoice updated = invoiceRepo.findById("INV-002").orElseThrow();
        assertEquals(300.0, updated.getTotal(), 0.01); // no change
    }

    @Test
    void shouldHandleMultipleInvoicesStatuses() {
        invoiceRepo.save(createOverdueInvoice("INV-010", 100.0, 5));
        invoiceRepo.save(createPaidInvoice("INV-011", 200.0));
        invoiceRepo.save(createOverdueInvoice("INV-012", 300.0, 30));
        invoiceRepo.save(createPendingInvoice("INV-013", 400.0)); // not overdue yet

        invoiceService.applyLateFees();

        assertEquals(102.0, invoiceRepo.findById("INV-010").orElseThrow().getTotal(), 0.01);
        assertEquals(200.0, invoiceRepo.findById("INV-011").orElseThrow().getTotal(), 0.01);
        assertEquals(306.0, invoiceRepo.findById("INV-012").orElseThrow().getTotal(), 0.01);
        assertEquals(400.0, invoiceRepo.findById("INV-013").orElseThrow().getTotal(), 0.01);
    }

    // ===== Creation Methods =====

    private Invoice createOverdueInvoice(String id, double amount, int daysOverdue) {
        return new Invoice(
                id,
                "CUST-" + id,
                amount,
                LocalDate.now().minusDays(daysOverdue),
                LocalDate.now().minusDays(daysOverdue).plusDays(30),
                InvoiceStatus.UNPAID
        );
    }

    private Invoice createPaidInvoice(String id, double amount) {
        return new Invoice(
                id,
                "CUST-" + id,
                amount,
                LocalDate.now().minusDays(60),
                LocalDate.now().minusDays(30),
                InvoiceStatus.PAID
        );
    }

    private Invoice createPendingInvoice(String id, double amount) {
        return new Invoice(
                id,
                "CUST-" + id,
                amount,
                LocalDate.now(),
                LocalDate.now().plusDays(30),
                InvoiceStatus.UNPAID
        );
    }
}
```

### Cattivo esempio: Duplicated setup and over-parameterized method

```java
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class InvoiceServiceTestBad {

    @Test
    void testLateFeeApplication() {
        // BAD: copying object setup — three identical constructions with minor differences
        Invoice inv1 = new Invoice("INV-001", "CUST-1", 500.0,
                LocalDate.now().minusDays(15), LocalDate.now().plusDays(15), InvoiceStatus.UNPAID);
        // ... save and test
    }

    @Test
    void testAnotherInvoiceScenario() {
        // BAD: copying the exact same construction pattern
        Invoice inv2 = new Invoice("INV-002", "CUST-2", 300.0,
                LocalDate.now().minusDays(30), LocalDate.now(), InvoiceStatus.UNPAID);
        // ...
    }

    // BAD: single monolithic creation method with boolean parameters instead of named methods
    private Invoice createInvoice(String id, double amount, boolean isOverdue,
                                  boolean isPaid, boolean hasDiscount) {
        LocalDate issueDate = isOverdue ? LocalDate.now().minusDays(30) : LocalDate.now();
        LocalDate dueDate = isOverdue ? LocalDate.now().minusDays(1) : LocalDate.now().plusDays(30);
        InvoiceStatus status = isPaid ? InvoiceStatus.PAID : InvoiceStatus.UNPAID;
        // BAD: discount logic inside a Creation Method
        if (hasDiscount) amount = amount * 0.9;
        return new Invoice(id, "CUST-" + id, amount, issueDate, dueDate, status);
    }
}
```

## Checklist

- [ ] Creation Methods have Intent-Revealing Names that describe the scenario, not the construction mechanism.
- [ ] No test copies object construction logic inline when a Creation Method could be reused.
- [ ] Creation Methods provide sensible defaults for parameters not relevant to the specific scenario.
- [ ] Creation Methods are placed in test source code (`src/test/java`), not in production code.
- [ ] No single Creation Method has more than 5-6 parameters — if it does, consider a Builder.
- [ ] Creation Methods do not contain assertions.
- [ ] Common defaults are documented (comments or constants) so test readers know what they are.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Fresh Fixture](fresh-fixture.md) | complementare | Creation Methods reduce duplication when implementing Fresh Fixture |
| [Four-Phase Test](four-phase-test.md) | complementare | Creation Methods simplify the Setup phase of the Four-Phase Test |
| [Fake Object](fake-object.md) | complementare | Creation Methods help populate Fakes with test data |
| [Clean Tests](clean-tests.md) | correlato | Creation Methods are essential for writing clean, DRY test code |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| xUnit Test Patterns (Meszaros, 2007) | 9 | 348-355 | Definizione e implementazione di Creation Method |
| xUnit Test Patterns (Meszaros, 2007) | 9 | 350 | Intent-Revealing Names per Creation Methods |
| xUnit Test Patterns (Meszaros, 2007) | 9 | 353 | Delegated Setup pattern e Creation Methods |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
