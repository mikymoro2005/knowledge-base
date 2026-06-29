# Dependency Breaking Techniques

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `dependency-breaking`

---

## Descrizione

Dependency Breaking refers to the 24 techniques catalogued in Chapter 25 of *Working Effectively with Legacy Code* for getting code into a test harness by removing or substituting its dependencies. The most impactful techniques are: Parameterize Constructor (pass dependencies instead of creating them inside the constructor — enables Dependency Injection in legacy code), Extract and Override (Factory Method, Getter, or Call — create a testable subclass that overrides only the problem-causing method), Extract Interface (introduce an interface for a concrete class so it can be mocked in tests), Adapt Parameter (wrap an untestable parameter in a testable wrapper), and Break Out Method Object (move a complex method to a new class with constructor-injected dependencies). These techniques are applied during Step 3 of the Legacy Change Algorithm.

## Quando usarlo

- When a class creates its dependencies internally with `new` and cannot be tested in isolation
- When a method has too many dependencies to easily set up in a test
- When a class depends on external resources (database, network, file system, threading)
- When a method is too long and complex to test through its public interface alone
- When you need to mock a concrete class that does not implement an interface
- When a `final` method, `static` method, or constructor does work that blocks testing

## Quando NON usarlo

- Do not break dependencies that are not blocking your test — over-engineering leads to unnecessary complexity
- Avoid Extract Interface on classes that are already simple and testable — it adds indirection
- Do not use Parameterize Constructor when the dependency is already configurable via a setter or field
- Break Out Method Object should not be used when Sprout Method or Wrap Method would suffice
- Do not apply dependency-breaking techniques globally — apply them at the points where you need to test

## Vantaggi

- Enables testing of previously untestable code
- Each technique is well-defined and repeatable
- Most techniques can be applied mechanically with low risk of introducing bugs
- The techniques are incremental — you break one dependency at a time
- Once dependencies are broken, the code is easier to test and often easier to understand
- Many techniques align with good design principles (Dependency Inversion, Single Responsibility)

## Svantaggi

- Some techniques introduce additional classes and interfaces, increasing code volume
- Parameterize Constructor can break existing callers if they are not prepared for the change
- Extract and Override uses inheritance in tests, which can be fragile if the parent class changes
- Break Out Method Object creates a new class for a single method, which may feel heavyweight
- The techniques do not address the root cause of tight coupling — they provide a path to incremental improvement

## Regole

1. Break only the dependencies that block testing — not every dependency in the class
2. Prefer Parameterize Constructor over Extract Interface when the dependency already has a suitable abstraction
3. When using Extract and Override, override the minimum number of methods — ideally one
4. Break Out Method Object should only be used when a method is so complex that Extract Interface is impractical
5. After breaking dependencies, verify the production behavior is preserved with characterization tests

## Best Practices

- Start with the simplest technique (Parameterize Constructor) before escalating to more complex ones
- Use Extract Interface when you need to mock a class that has no interface and the class is used as a parameter type
- Use Adapt Parameter when the parameter is a concrete class from a third-party library that you cannot modify
- Use Break Out Method Object as a last resort for methods over 100 lines with many local variables and dependencies
- Combine Extract and Override with a test subclass in the test package — keep it clean
- After breaking dependencies, consider whether the resulting design is cleaner; if so, promote the test seam to production

## Errori comuni

- Breaking every dependency in a class instead of only the ones blocking the test
- Introducing interfaces for every class in the codebase ("Interface Happy Meal")
- Using Extract and Override to override methods that are critical to the class's invariant
- Breaking Out a Method Object but leaving the original method in place with all its complexity
- Adapting a Parameter with a wrapper that adds more complexity than the original dependency
- Forgetting to run the existing tests (if any) after breaking dependencies

## Esempi

### ✅ Buon esempio

Using Parameterize Constructor and Extract Interface on a legacy `InvoiceService`:

```java
// Legacy class — creates dependencies internally, untestable
public class InvoiceService {
    private EmailSender emailSender;
    private InvoiceRepository repository;

    public InvoiceService() {
        // Dependencies created inside constructor — cannot substitute in tests
        this.emailSender = new SmtpEmailSender("smtp.company.com");
        this.repository = new PostgresInvoiceRepository();
    }

    public void sendInvoice(Invoice inv) {
        emailSender.send(inv.getCustomerEmail(), inv.format());
        repository.save(inv);
    }
}

// Technique 1: Extract Interface
public interface EmailSender {
    void send(String to, String body);
}

public interface InvoiceRepository {
    void save(Invoice inv);
}

// Concrete implementation remains
public class SmtpEmailSender implements EmailSender { /* ... */ }
public class PostgresInvoiceRepository implements InvoiceRepository { /* ... */ }

// Technique 2: Parameterize Constructor — pass dependencies in
public class InvoiceService {
    private EmailSender emailSender;
    private InvoiceRepository repository;

    // Constructor takes dependencies as parameters
    public InvoiceService(EmailSender sender, InvoiceRepository repo) {
        this.emailSender = sender;
        this.repository = repo;
    }

    public void sendInvoice(Invoice inv) {
        emailSender.send(inv.getCustomerEmail(), inv.format());
        repository.save(inv);
    }
}

// Now testable!
public class InvoiceServiceTest {
    @Test
    public void sendInvoice_savesInvoiceToRepository() {
        EmailSender fakeEmail = new FakeEmailSender();
        InvoiceRepository fakeRepo = new FakeInvoiceRepository();
        InvoiceService service = new InvoiceService(fakeEmail, fakeRepo);
        Invoice inv = new Invoice("test@example.com", 100.0);

        service.sendInvoice(inv);

        assertTrue(((FakeInvoiceRepository) fakeRepo).wasSaved(inv));
    }
}

// Technique 3: Extract and Override (alternative when you cannot change constructor)
// Create a test subclass that overrides factory methods
public class InvoiceService {
    public void sendInvoice(Invoice inv) {
        getEmailSender().send(inv.getCustomerEmail(), inv.format());
        getRepository().save(inv);
    }

    // Extract and Override Getter
    protected EmailSender getEmailSender() {
        return new SmtpEmailSender("smtp.company.com");
    }

    protected InvoiceRepository getRepository() {
        return new PostgresInvoiceRepository();
    }
}

// Test subclass overrides getters
public class InvoiceServiceTest {
    class TestableInvoiceService extends InvoiceService {
        private EmailSender fakeEmail;
        private InvoiceRepository fakeRepo;

        TestableInvoiceService(EmailSender email, InvoiceRepository repo) {
            this.fakeEmail = email;
            this.fakeRepo = repo;
        }

        @Override
        protected EmailSender getEmailSender() { return fakeEmail; }

        @Override
        protected InvoiceRepository getRepository() { return fakeRepo; }
    }

    @Test
    public void sendInvoice_usesEmailSender() {
        InvoiceService service = new TestableInvoiceService(
            new FakeEmailSender(), new FakeInvoiceRepository());
        // ...
    }
}

// Technique 4: Break Out Method Object (for complex methods with many deps)
// Before: complex calculatePay method inside EmployeeService
public class PayrollCalculator {
    private final Employee employee;
    private final TaxTable taxTable;
    private final BenefitCalculator benefits;
    private final PayrollLogger logger;
    private final double hoursWorked;

    // Constructor receives all dependencies + method parameters
    public PayrollCalculator(Employee emp, TaxTable tax, BenefitCalculator ben,
                             PayrollLogger log, double hours) {
        this.employee = emp;
        this.taxTable = tax;
        this.benefits = ben;
        this.logger = log;
        this.hoursWorked = hours;
    }

    // The complex computation, now testable via constructor injection
    public PaySlip compute() {
        double grossPay = employee.getHourlyRate() * hoursWorked;
        double tax = taxTable.calculate(grossPay, employee.getTaxCode());
        double benefitsDeduction = benefits.calculate(employee);
        double netPay = grossPay - tax - benefitsDeduction;
        logger.log(employee.getId(), grossPay, tax, benefitsDeduction, netPay);
        return new PaySlip(employee.getId(), grossPay, tax, benefitsDeduction, netPay);
    }
}
```

### ❌ Cattivo esempio

Breaking dependencies that are not needed, over-engineering:

```java
// BAD: Over-engineering by breaking all dependencies, not just blocking ones
public class SimpleLogger {
    public void log(String message) {
        System.out.println(message);
    }
}

// BAD: Extracting an interface for a trivial class that doesn't need it
public interface Logger {              // Unnecessary interface
    void log(String message);
}

public class ConsoleLogger implements Logger {  // Extra class
    public void log(String message) {
        System.out.println(message);
    }
}

// BAD: Parameterize for a dependency that is easy to test as-is
public class GreetingService {
    private Logger logger;

    // Constructor injection for a System.out.println wrapper — overkill
    public GreetingService(Logger logger) {
        this.logger = logger;
    }

    public void greet(String name) {
        logger.log("Hello, " + name);
    }
}
```

This is a bad example because `SimpleLogger.log()` does not block testing — it writes to stdout, which is observable. The developer extracted an interface and created constructor injection for a trivial dependency, adding unnecessary complexity.

## Checklist

- [ ] Have I identified which specific dependencies block testing?
- [ ] Have I chosen the simplest technique that addresses the blocking dependency?
- [ ] Did I start with Parameterize Constructor before escalating?
- [ ] If using Extract and Override, am I overriding only the necessary methods?
- [ ] If using Break Out Method Object, is the original method simplified?
- [ ] Did I verify production behavior is preserved with characterization tests?
- [ ] Did I avoid introducing interfaces and abstractions for non-blocking dependencies?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Legacy Change Algorithm](legacy-change-algorithm.md) | extends | Step 3: Break dependencies using these techniques |
| [Seam Model](seam-model.md) | prerequisite | Understanding seams guides which technique to apply |
| [Sensing and Separation](sensing-separation.md) | relates | Two motivations for breaking dependencies |
| [Sprout Method](sprout-method.md) | alternative | Simpler alternative when only adding new behavior |
| [Characterization Tests](characterization-tests.md) | relates | Tests written after dependencies are broken |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Working Effectively with Legacy Code | 25 | 295-310 | All 24 dependency-breaking techniques catalogued |
| Working Effectively with Legacy Code | 11-24 | 115-294 | Detailed chapters on specific techniques |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
