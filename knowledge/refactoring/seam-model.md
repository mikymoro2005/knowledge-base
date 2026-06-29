# Seam Model

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `seam-model`

---

## Descrizione

A seam is a place where you can alter behavior in your program without editing at that place. Every seam has an enabling point — the place where you make a decision to use one behavior or another. The Seam Model, defined by Michael Feathers, provides a mental framework for identifying where and how to break dependencies in legacy code to get it under test. Three primary seam types exist: Object Seam (subclass and override), Preprocessing Seam (compile-time conditional compilation), and Link Seam (swap library at link time). In Java, the Object Seam is the dominant form — you create a test subclass that overrides problematic methods.

## Quando usarlo

- When a class has dependencies that prevent it from being tested in isolation
- When you need to substitute a real dependency (database, network, file system) with a test double
- When a method is `final` or a class is `sealed` — the seam is blocked and must be opened differently
- When identifying enabling points in a legacy codebase to plan dependency-breaking interventions
- When deciding between different dependency-breaking techniques (extract interface, subclass and override, etc.)

## Quando NON usarlo

- Do not create a seam where none is needed — simple classes with no external dependencies may be testable directly
- Do not over-engineer seams by making every method protected "just in case" — open seams only when required
- Avoid using the Seam Model to justify making everything public "for testing" — this breaks encapsulation
- Do not rely on a single seam type exclusively — different situations call for Object, Preprocessing, or Link seams

## Vantaggi

- Provides a precise vocabulary for discussing testability problems ("the seam at method X has no enabling point")
- Creates clear separation between the seam (where behavior changes) and the enabling point (where you decide)
- Applies across languages — the model generalizes beyond Java to C++, C#, Python, and others
- Enables incremental testing — you open one seam at a time, test incrementally
- Helps identify the minimum intervention needed to get code under test

## Svantaggi

- Requires understanding the language's seam types — not all languages support all seam types
- Subclassing to create a seam can be fragile if the parent class changes internal behavior
- The enabling point may require constructor or factory changes that ripple through the codebase
- Developers unfamiliar with the model may create seams incorrectly or in the wrong place
- Preprocessing seams are language-specific and not available in Java

## Regole

1. ALWAYS identify both the seam AND its enabling point — a seam without an enabling point is not actionable
2. NEVER break encapsulation more than necessary to open a seam — prefer protected methods over public
3. The enabling point should be as close to the seam as possible — avoid global switches
4. When a seam is blocked (`final`, `private`, `sealed`), use Extract Interface as an alternative
5. Each test should use the minimum number of seams needed — fewer seams mean less risk of behavior mismatch

## Best Practices

- Prefer Object Seams in Java — create a test subclass and override the method that blocks testing
- Use Extract Interface when the class has no virtual methods or the subclass approach is too invasive
- Make enabling points explicit at construction time (constructor injection) rather than hidden in factories
- Document the seam and its enabling point in a comment so future maintainers understand the design choice
- When overriding a method in a test subclass, verify the original behavior is preserved by calling super()

## Errori comuni

- Confusing the seam (where behavior changes) with the enabling point (where you decide which behavior to use)
- Making all methods protected to enable subclassing in tests — this opens unnecessary seams
- Creating a test subclass that overrides too many methods, diverging from the production behavior
- Using a Link Seam in Java (swapping JARs) when an Object Seam (subclass and override) would be simpler
- Forgetting that `final` methods in Java block Object Seams — you must use extraction or adapt parameter instead

## Esempi

### ✅ Buon esempio

Object Seam in Java: creating a test subclass that overrides a problematic method:

```java
// Production class with a dependency that blocks testing
public class PayPalPaymentGateway {
    public boolean charge(String creditCardNumber, double amount) {
        // Makes real HTTP call to PayPal API — cannot run in tests
        HttpClient client = new HttpClient();
        HttpResponse response = client.post(
            "https://api.paypal.com/charge",
            Map.of("card", creditCardNumber, "amount", amount)
        );
        return response.getStatusCode() == 200;
    }
}

public class OrderProcessor {
    private PayPalPaymentGateway gateway;

    public OrderProcessor() {
        this.gateway = new PayPalPaymentGateway();
    }

    public boolean processOrder(Order order) {
        // Some order processing logic...
        return gateway.charge(order.getCreditCard(), order.getTotal());
    }
}

// Seam: the charge() method is a place where behavior changes
// Enabling point: the constructor where PayPalPaymentGateway is created
// We need to make the enabling point accessible to open the seam

// Step 1: Make the enabling point explicit via constructor injection
public class OrderProcessor {
    private PayPalPaymentGateway gateway;

    // Constructor injection — the enabling point
    public OrderProcessor(PayPalPaymentGateway gateway) {
        this.gateway = gateway;
    }

    public boolean processOrder(Order order) {
        // Logic stays the same
        return gateway.charge(order.getCreditCard(), order.getTotal());
    }
}

// Step 2: Create a test subclass that overrides the HTTP-calling method
public class OrderProcessorTest {
    // Test subclass — the Object Seam
    class FakePayPalGateway extends PayPalPaymentGateway {
        @Override
        public boolean charge(String creditCardNumber, double amount) {
            // No HTTP call — return controlled result
            return true;  // Always approve in tests
        }
    }

    @Test
    public void processOrder_approvedPayment_returnsTrue() {
        OrderProcessor processor = new OrderProcessor(new FakePayPalGateway());
        Order order = new Order("4111-1111-1111-1111", 99.99);

        boolean result = processor.processOrder(order);

        assertTrue(result);
    }
}
```

### ❌ Cattivo esempio

Opening a seam by making everything public and relying on the test to create a real instance:

```java
// Bad approach: making the method public just to test it
public class PayPalPaymentGateway {
    // Making this public "for testing" — exposes internal concerns
    public HttpClient getClient() {
        return new HttpClient();
    }

    public boolean charge(String creditCardNumber, double amount) {
        // Still makes the real HTTP call
        HttpClient client = getClient();
        // ...
    }
}

// Test still cannot control the HTTP call — no real seam was created
public class OrderProcessorTest {
    @Test
    public void processOrder_approvedPayment_returnsTrue() {
        // Still calls real PayPal — test is slow and unreliable
        OrderProcessor processor = new OrderProcessor(new PayPalPaymentGateway());
        // ...
    }
}
```

This is a bad example because making methods public does not create a seam. The enabling point is missing — there is no way to substitute behavior. The test is still calling the real payment gateway.

## Checklist

- [ ] Have I identified the blocking dependency (the seam)?
- [ ] Have I identified the enabling point (where the decision is made)?
- [ ] Is the enabling point accessible from the test (constructor, factory method, setter)?
- [ ] Have I chosen the simplest seam type (Object Seam preferred in Java)?
- [ ] Does my test subclass faithfully represent the original behavior for the tested path?
- [ ] Is encapsulation preserved — have I avoided making things public just for testing?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Dependency Breaking](dependency-breaking.md) | extends | Concrete techniques for opening seams |
| [Legacy Change Algorithm](legacy-change-algorithm.md) | relates | Step 3: Break dependencies via seam identification |
| [Sensing and Separation](sensing-separation.md) | relates | Two reasons to break dependencies via seams |
| [Characterization Tests](characterization-tests.md) | relates | Tests written after seam is opened |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Working Effectively with Legacy Code | 4 | 23-28 | Definition of seam, enabling point, and seam types |
| Working Effectively with Legacy Code | 25 | 295-310 | Dependency-breaking techniques categorized by seam type |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
