# Legacy Change Algorithm

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `legacy-change-algorithm`

---

## Descrizione

The Legacy Change Algorithm is a structured five-step process for safely modifying code that lacks tests. It ensures that every change to legacy code is preceded by creating a safety net of characterization tests, breaking dependencies as needed, and making the change with minimal risk. The algorithm is: (1) Identify change points, (2) Find test points, (3) Break dependencies, (4) Write characterization tests, (5) Make changes and refactor. Each step builds on the previous one, creating a repeatable, disciplined approach to legacy code modification.

## Quando usarlo

- Before making any behavioral change to a class or method that has zero test coverage
- When adding a new feature to a legacy system — follow the algorithm to identify where to intervene
- When fixing a bug in untested code — the algorithm reveals where tests must be written first
- During code review of legacy code changes — verify the algorithm was followed
- When estimating a legacy code task — the algorithm provides a structured breakdown
- Any time fear of breaking something prevents confident refactoring

## Quando NON usarlo

- When the code already has comprehensive test coverage — skip to step 5 (make changes + refactor)
- For greenfield development — use TDD instead
- When the change is purely cosmetic (comment, formatting) and cannot affect behavior
- When the legacy code is scheduled for replacement and the change is a temporary workaround — still use the algorithm but at reduced rigor

## Vantaggi

- Provides a repeatable, step-by-step process that removes guesswork from legacy code changes
- Separates the concerns of understanding, testing, and modifying code
- Reduces risk by ensuring tests exist before any behavioral change
- Creates documentation of existing behavior through characterization tests
- Breaks large, intimidating changes into manageable steps

## Svantaggi

- Can feel slow and bureaucratic for small changes (e.g., changing a single constant)
- Requires discipline to follow every step, especially under time pressure
- Step 3 (breaking dependencies) can be complex and require multiple iterations
- The algorithm assumes you can safely break dependencies, which may not always be true
- Does not address what to do when the codebase has systemic coupling problems

## Regole

1. NEVER skip to step 5 before completing steps 1-4 for the code being changed
2. Step 1 (Identify change points) must include all transitive effects — not just the direct edit
3. Step 2 (Find test points) must identify a seam that can be enabled with a test harness
4. Step 4 characterization tests must pass on the unmodified code FIRST, before any changes
5. Step 5 changes must be verified by the characterization tests failing before and passing after

## Best Practices

- In step 1, search for all callers and callees of the method you are changing to understand ripple effects
- In step 2, look for the simplest seam — sometimes a public method is already testable without breaking dependencies
- In step 3, break only the dependencies that block testing — not every dependency in the class
- In step 4, write the minimum number of characterization tests needed to cover the change path
- In step 5, make the behavioral change in the smallest possible increment, then run tests
- Iterate the algorithm for each independent change — do not try to fix everything at once

## Errori comuni

- Jumping directly to step 5 and writing production code without tests
- Writing characterization tests in step 4 that cover too broad a scope, making them brittle
- Breaking dependencies in step 3 that are not actually blocking the test harness
- Spending days on step 3 trying to achieve a "clean" design rather than just enough to test
- Failing to verify that characterization tests pass on the original code before changing it
- Skipping the identification of change points (step 1) and discovering late that the change has unintended effects

## Esempi

### ✅ Buon esempio

Complete application of the algorithm to add a logging requirement to a legacy `InvoiceService`:

```java
// Step 1: Identify change points
// We need to add logging after invoice is sent via email.
// Change point: InvoiceService.sendInvoice() method.

// Step 2: Find test points
// InvoiceService depends on EmailSender (SMTP) and Database - hard to test.
// Test point: We can test via the public sendInvoice() method if we
// can substitute EmailSender and Database.

// Step 3: Break dependencies
// Break dependencies by extracting interfaces and using a test subclass.
public interface EmailSender {
    void send(Email email);
}

public interface Database {
    void save(Invoice invoice);
}

public class InvoiceService {
    private EmailSender emailSender;
    private Database database;

    // Constructor injection for testability
    public InvoiceService(EmailSender sender, Database db) {
        this.emailSender = sender;
        this.database = db;
    }

    public void sendInvoice(Invoice inv) {
        Email email = new Email(inv.getCustomerEmail(), inv.format());
        emailSender.send(email);
        database.save(inv);
    }
}

// Step 4: Write characterization tests
public class InvoiceServiceTest {
    @Test
    public void sendInvoice_createsEmailWithCorrectContent() {
        EmailSender fakeSender = new FakeEmailSender();
        Database fakeDb = new FakeDatabase();
        InvoiceService service = new InvoiceService(fakeSender, fakeDb);
        Invoice inv = new Invoice("cust@test.com", 100.0);

        service.sendInvoice(inv);

        FakeEmailSender sent = (FakeEmailSender) fakeSender;
        assertEquals("cust@test.com", sent.getLastEmail().getTo());
        assertTrue(sent.getLastEmail().getBody().contains("100.0"));
    }
}

// Step 5: Make changes + refactor
// Add logging using Sprout Method (add new method, call from existing)
public class InvoiceService {
    // ... existing fields and constructor

    public void sendInvoice(Invoice inv) {
        Email email = new Email(inv.getCustomerEmail(), inv.format());
        emailSender.send(email);
        database.save(inv);
        logInvoiceSent(inv);   // One-line change
    }

    // New sprout method — fully tested
    void logInvoiceSent(Invoice inv) {
        Logger.getLogger("Invoice").info(
            "Sent invoice " + inv.getId() + " to " + inv.getCustomerEmail()
        );
    }
}
```

### ❌ Cattivo esempio

Skipping to step 5 directly:

```java
// Step 5 directly, without steps 1-4
public class InvoiceService {
    public void sendInvoice(Invoice inv) {
        Email email = new Email(inv.getCustomerEmail(), inv.format());
        emailSender.send(email);
        database.save(inv);
        // Direct edit: adding logging inline
        Logger.getLogger("Invoice").info("Sent invoice");
        // Problem: no test exists, we changed behavior without a safety net
    }
}

// No test class exists — change was made blindly
// If emailSender.send() throws, the log line is skipped — untested path
// No characterization test documents the before-state
```

This is a bad example because the developer made a behavioral change to untested code without ever understanding the existing behavior or creating a safety net.

## Checklist

- [ ] Have I identified the exact change point (method, class)?
- [ ] Have I identified all test points needed to cover the change?
- [ ] Have I broken every dependency that prevents testing?
- [ ] Did the characterization tests pass on the unmodified code?
- [ ] Did I make the change in the smallest possible increment?
- [ ] Do the characterization tests still pass after the change?
- [ ] Did I run all existing tests to check for regressions?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Legacy Code](legacy-code.md) | prerequisite | Foundation: code without tests is legacy |
| [Characterization Tests](characterization-tests.md) | prerequisite | Tests that document actual current behavior |
| [Seam Model](seam-model.md) | prerequisite | Where and how to alter behavior without editing |
| [Sprout Method](sprout-method.md) | technique | Step 5 technique for adding new code alongside old |
| [Wrap Method](wrap-method.md) | technique | Step 5 technique for adding behavior before/after |
| [Dependency Breaking](dependency-breaking.md) | prerequisite | Step 3 techniques for breaking dependencies |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Working Effectively with Legacy Code | 2 | 15-22 | The legacy code change algorithm |
| Working Effectively with Legacy Code | 5 | 29-35 | The importance of the test harness |
| Working Effectively with Legacy Code | 7 | 49-56 | Identifying change points |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
