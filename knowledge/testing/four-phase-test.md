# Four-Phase Test

> **Categoria**: testing
> **Priorita**: CRITICAL
> **ID Grafo**: `four-phase-test`

---

## Descrizione

The Four-Phase Test is a structural pattern for organizing test methods into four distinct, sequential phases: **1) Setup** — arrange the test fixture into a known state; **2) Exercise** — act on the System Under Test (SUT); **3) Verify** — check that the outcome matches expectations; **4) Teardown** — clean up any resources allocated during the test. Clear separation between phases makes tests readable, maintainable, and diagnostic. The simplified version is known as **BUILD-OPERATE-CHECK** (or Arrange-Act-Assert), which collapses Setup and Teardown into a single framing when cleanup is automatic.

## Quando usarlo

- When writing any unit or integration test, as the default structural pattern for organizing test logic.
- When you want tests to be self-documenting — the four phases guide the reader through the test's narrative.
- When diagnosing test failures — the phase structure makes it obvious whether failure occurred during setup, exercise, or verification.
- When refactoring existing tests that mix setup, exercise, and verification logic into a single block.
- When teaching testing to new team members — the explicit phase pattern is intuitive and easy to learn.

## Quando NON usarlo

- For trivial tests where phases naturally collapse (e.g., a one-line exercise and verify like `assertEquals(2, 1 + 1)`) — strict phase separation adds ceremony without value.
- When the test framework handles all setup and teardown globally (e.g., `@BeforeAll` / `@AfterAll` for expensive resources) — but still document the test's own phases clearly.
- When the phase boundary between exercise and verify is naturally fused (e.g., property-based testing where the assertion is part of the property).
- When following the BUILD-OPERATE-CHECK pattern is sufficient for simple tests and the team's standard — but prefer full four-phase for complex tests.

## Vantaggi

- **Readability**: Each phase has a clear purpose; the reader immediately knows where to look for setup, action, and verification.
- **Maintainability**: Changes to one phase (e.g., adding a new setup step) don't accidentally affect another phase.
- **Diagnostics**: A test failure in the setup phase (e.g., NullPointerException during fixture creation) is immediately distinguishable from a verification failure.
- **Standardization**: Every test follows the same structure, reducing cognitive load across the test suite.
- **Reusability**: Well-separated phases make it easier to extract common setup logic into `@BeforeEach` or creation methods.

## Svantaggi

- **Ceremony**: Strict adherence to the pattern can make simple tests look overly verbose.
- **Rigidity**: Some tests naturally blur phase boundaries (e.g., verifying intermediate states during a multi-step operation).
- **Enforcement**: Requires discipline — it's easy for tests to degrade into mixed phases over time.
- **Teardown ambiguity**: Not all tests need explicit teardown; the phase may be empty, which can confuse readers.
- **Naming inconsistency**: Some frameworks emphasize Given-When-Then or Arrange-Act-Assert, leading to terminology confusion.

## Regole

1. Separate each phase with a blank line — the visual separation is as important as the logical separation.
2. Keep each phase focused on its purpose: Setup creates state, Exercise performs exactly one action, Verify checks outcomes, Teardown cleans up.
3. The Exercise phase should contain exactly one invocation of the SUT (one method call or action).
4. Do not mix assertions into the Exercise phase — assert only in Verify.
5. Do not set up new state after the Exercise phase has begun — all setup must be complete before Exercise.

## Best Practices

- Use blank lines and optional comments (`// Setup`, `// Exercise`, `// Verify`, `// Teardown`) to demarcate phases explicitly.
- Extract complex setup logic into private helper methods or `@BeforeEach` blocks, keeping the Setup phase at a high level of abstraction.
- If teardown is handled by the framework (`@AfterEach`), keep the Teardown section implicit but document it if cleanup is not obvious.
- Use the pattern consistently across the entire test suite — consistency is more important than which pattern is chosen.
- For parameterized tests, ensure each parameter set produces a valid four-phase structure independently.

## Errori comuni

- **Mixing verify into exercise**: Performing assertions inside the same block as the action, making it unclear whether a failure is from the action or the assertion.
- **Setup scattered through the test**: Adding setup steps after the Exercise phase has already started, often due to realizing "I forgot something."
- **Multiple exercises in one test**: Calling the SUT multiple times within a single test, violating the single-action principle.
- **No blank-line separation**: Phases run together visually, making the test harder to parse.
- **Side effects in setup**: Performing permanent side effects (writing to a real database) during Setup that affect other tests.

## Esempi

### Buon esempio: Clear four-phase structure with blank-line separation

```java
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

class InvoiceServiceTest {

    private InvoiceService invoiceService;
    private InvoiceRepository repo;
    private EmailService emailService;

    @BeforeEach
    void setUp() {
        repo = mock(InvoiceRepository.class);
        emailService = mock(EmailService.class);
        invoiceService = new InvoiceService(repo, emailService);
    }

    @Test
    void shouldMarkInvoiceAsPaidAndSendConfirmation() {
        // ===== Setup =====
        Invoice unpaidInvoice = new Invoice("INV-001", 250.00, InvoiceStatus.PENDING);
        when(repo.findById("INV-001")).thenReturn(Optional.of(unpaidInvoice));
        when(repo.save(any())).thenAnswer(inv -> inv.getArgument(0));

        // ===== Exercise =====
        Invoice result = invoiceService.markAsPaid("INV-001");

        // ===== Verify =====
        assertEquals(InvoiceStatus.PAID, result.getStatus());
        verify(repo).save(argThat(inv -> inv.getStatus() == InvoiceStatus.PAID));
        verify(emailService).sendInvoicePaidNotification("INV-001");

        // ===== Teardown =====
        // Handled by @AfterEach (mock cleanup) — no explicit teardown needed
    }

    @Test
    void shouldThrowExceptionWhenInvoiceNotFound() {
        // ===== Setup =====
        when(repo.findById("INV-999")).thenReturn(Optional.empty());

        // ===== Exercise =====
        Executable action = () -> invoiceService.markAsPaid("INV-999");

        // ===== Verify =====
        assertThrows(InvoiceNotFoundException.class, action);
        verify(emailService, never()).sendInvoicePaidNotification(any());
    }
}
```

### Cattivo esempio: Phases mixed together without clear separation

```java
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class InvoiceServiceTestBad {

    @Test
    void testPayInvoice() {
        // BAD: no blank-line separation
        InvoiceRepository repo = mock(InvoiceRepository.class);
        // BAD: assertions mixed into setup (verify called before exercise)
        verify(repo, never()).save(any());
        Invoice invoice = new Invoice("INV-002", 100.0, InvoiceStatus.PENDING);
        when(repo.findById("INV-002")).thenReturn(Optional.of(invoice));
        when(repo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        EmailService emailService = mock(EmailService.class);
        InvoiceService service = new InvoiceService(repo, emailService);
        // BAD: setup continues after exercise started
        Invoice result = service.markAsPaid("INV-002");
        // BAD: assertion mixed into exercise block
        assertNotNull(result);
        // BAD: more setup after exercise (adding discount that wasn't there during action)
        when(repo.findById("INV-002")).thenReturn(Optional.of(new Invoice("INV-002", 80.0, InvoiceStatus.PENDING)));
        assertEquals(InvoiceStatus.PAID, result.getStatus());
        verify(repo).save(any()); // BAD: verify in same block as assertions
    }
}
```

## Checklist

- [ ] The test has a clear blank-line separation between Setup, Exercise, Verify, and (if needed) Teardown.
- [ ] The Exercise phase contains exactly one action on the SUT.
- [ ] No assertions appear in the Setup or Exercise phases.
- [ ] All setup is complete before the Exercise phase begins.
- [ ] No setup or configuration appears after the Exercise phase.
- [ ] The test is readable as a three-sentence story: "Given [Setup], When [Exercise], Then [Verify]".
- [ ] If explicit Teardown is needed (closing files, rolling back transactions), it is present and reliable.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Fresh Fixture](fresh-fixture.md) | complementare | Fresh Fixture ensures each test starts with clean setup |
| [Creation Method](creation-method.md) | complementare | Creation Methods simplify the Setup phase by building test objects |
| [State Verification](state-verification.md) | collaterale | Typical verification strategy used in the Verify phase |
| [Behavior Verification](behavior-verification.md) | collaterale | Alternative verification strategy used in the Verify phase |
| [Clean Tests](clean-tests.md) | correlato | Clean tests depend on clear four-phase structure |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| xUnit Test Patterns (Meszaros, 2007) | 5 | 188-193 | Definizione del pattern Four-Phase Test |
| xUnit Test Patterns (Meszaros, 2007) | 5 | 191 | Esempio concreto di struttura in quattro fasi |
| xUnit Test Patterns (Meszaros, 2007) | 5 | 193 | Confronto con BUILD-OPERATE-CHECK e Given-When-Then |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
