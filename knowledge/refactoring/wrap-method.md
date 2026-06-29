# Wrap Method

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `wrap-method`

---

## Descrizione

Wrap Method is a technique for adding behavior before or after an existing method without changing the method's internals. The existing method is renamed (e.g., `pay()` becomes `oldPay()`), and a new method with the original name is created that calls the renamed method plus the new behavior. This creates a wrapper that can add cross-cutting concerns like logging, timing, validation, or transaction management without modifying the original method's logic. Unlike Sprout Method (which adds a call inside the existing method), Wrap Method places the existing method inside a new method.

## Quando usarlo

- When you need to add behavior that runs BEFORE every call to a legacy method (e.g., input validation, authentication check)
- When you need to add behavior that runs AFTER every call (e.g., logging, timing, audit trail)
- When the legacy method has multiple callers and you need the new behavior for all of them
- When adding cross-cutting concerns (logging, metrics, transactions, security checks) to a legacy method
- When you cannot modify the legacy method's internals because they are too tangled or untested
- When you want to preserve the original method signature for backward compatibility

## Quando NON usarlo

- When the new behavior is specific to a single call site — add it at the call site instead of wrapping
- When the legacy method is already testable and you can safely add the behavior inline
- When Sprout Method is more appropriate (the new behavior fits naturally inside the existing method)
- When the wrapper introduces significant overhead (e.g., wrapping a tight loop in a transaction manager)
- When keeping both old and new method names creates confusion — the rename `oldPay()` may be misleading

## Vantaggi

- Zero changes to the existing method's logic — reduces risk of introducing bugs
- The new behavior applies uniformly to all callers through the renamed original method
- Preserves the public API signature — callers do not need to change
- Enables testing the wrapper behavior independently from the wrapped logic
- Can be applied incrementally — wrap one method at a time
- Works well for cross-cutting concerns that would otherwise be scattered across callers

## Svantaggi

- Leaves the legacy method exactly as tangled as before — the old mess is untouched
- The renamed method (`oldPay()`) creates an ugly API that may be accidentally called by future developers
- If the legacy method is later refactored, the wrapper adds an extra indirection layer to remove
- Cannot add behavior that depends on the internal state of the legacy method's execution
- The wrapping happens at the whole-method level — cannot wrap only specific branches within

## Regole

1. The renamed method must be given a name that indicates it is the old version (prefix with `old` or `legacy`)
2. The new method (with the original name) must call the renamed method to preserve existing behavior
3. The wrapper method must be tested independently with characterization tests
4. Do NOT modify the internals of the renamed legacy method — treat it as a black box
5. Ensure backward compatibility — all existing callers continue to work through the new wrapper method

## Best Practices

- Make the renamed method package-private or protected to discourage external callers from bypassing the wrapper
- Write characterization tests for the legacy method BEFORE renaming it, to capture its exact behavior
- Add the wrapper logic in a separate, testable method (Combine with Sprout Method for the new logic)
- Consider using Extract and Override instead of Wrap Method if the legacy method is virtual
- After wrapping, update any direct calls to the old name within the same class to go through the wrapper
- Clearly document in a comment why the wrap was applied and when it can be removed

## Errori comuni

- Modifying the internals of the legacy method after renaming it — defeats the purpose of wrapping
- Forgetting to update internal calls within the same class, causing bypass of the wrapper
- Naming the renamed method confusingly (e.g., `payInternal` instead of `oldPay`)
- Adding too many wrappers over time, creating deep nesting of method calls
- Not testing the wrapper method — assuming "it's just a simple wrapper" is a common trap
- Using Wrap Method when the new behavior should only apply conditionally — use Decorator pattern instead

## Esempi

### ✅ Buon esempio

Adding timing instrumentation to a legacy `pay()` method without modifying its logic:

```java
// Legacy class — untested, tangled, but working in production
public class PayrollService {
    private Database database;
    private TaxCalculator taxCalc;

    // Legacy method — 150 lines of complex payroll logic, no tests
    public void pay(Employee employee) {
        // ... complex payroll calculations ...
        // ... tax withholding logic ...
        // ... direct deposit processing ...
        database.savePayment(employee, amount);
    }

    // Step 1: Rename the old method
    void oldPay(Employee employee) {
        // ... original 150 lines, untouched ...
        database.savePayment(employee, amount);
    }

    // Step 2: Create new method with the original name
    public void pay(Employee employee) {
        // New behavior BEFORE the legacy logic
        long startTime = System.nanoTime();

        // Call the renamed legacy method
        oldPay(employee);

        // New behavior AFTER the legacy logic
        long duration = System.nanoTime() - startTime;
        MetricsCollector.record("payroll.pay.duration", duration, "ms");
        Logger.getLogger("Performance")
            .info("pay() for employee " + employee.getId()
                + " took " + duration / 1_000_000 + "ms");
    }
}

// Test the wrapper method independently
public class PayrollServiceTest {
    @Test
    public void pay_recordsTimingMetrics() {
        PayrollService service = new PayrollService();
        // Use test subclass to bypass real database
        PayrollService spy = new PayrollService() {
            @Override
            void oldPay(Employee employee) {
                // No-op — we just want to test the wrapper
            }
        };

        spy.pay(new Employee(42, 50000.0));

        // Verify metrics were recorded (using a fake MetricsCollector)
        assertTrue(FakeMetricsCollector.hasMetric("payroll.pay.duration"));
    }
}
```

### ❌ Cattivo esempio

Modifying the legacy method after renaming it:

```java
// BAD: Renamed the method but also modified its internals
public class PayrollService {
    // Step 1: Rename
    public void oldPay(Employee employee) {
        // BAD: Added timing code INSIDE the legacy method
        long startTime = System.nanoTime();
        // ... original logic ...
        // BAD: Modified the original code path
        if (employee.getSalary() > 1_000_000) {
            // Added new validation inside legacy code
            throw new IllegalArgumentException("Executive payroll must be approved");
        }
        // ... more original logic ...
        database.savePayment(employee, amount);
        // BAD: Added logging inside legacy method
        long duration = System.nanoTime() - startTime;
        Logger.getLogger("Performance").info("Took " + duration);
    }

    // Wrapper that calls the modified method
    public void pay(Employee employee) {
        // What does this even wrap now?
        oldPay(employee);
    }
}
```

This is a bad example because the legacy method's internals were modified. The whole point of Wrap Method is to avoid touching the original code. By modifying `oldPay()`, the developer introduced risk without any of the benefits of wrapping. Additionally, the timing code placed inside the method could have been placed in the wrapper.

## Checklist

- [ ] Did I rename the original method and leave its internals entirely unchanged?
- [ ] Does the new method (with the original name) call the renamed method?
- [ ] Are all internal callers updated to use the new wrapper method?
- [ ] Have I written characterization tests for the legacy behavior before wrapping?
- [ ] Have I written tests for the new wrapper behavior?
- [ ] Does the wrapper apply to all callers (or should I have wrapped at specific call sites)?
- [ ] Is the renamed method sufficiently hidden (protected/package-private) to prevent bypass?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Sprout Method](sprout-method.md) | alternative | Adding behavior inside the method vs. wrapping around it |
| [Legacy Change Algorithm](legacy-change-algorithm.md) | relates | Step 5 technique for making changes safely |
| [Seam Model](seam-model.md) | relates | Understanding where to apply the wrap |
| [Legacy Code](legacy-code.md) | prerequisite | Context: code without tests |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Working Effectively with Legacy Code | 7 | 49-56 | Wrap Method technique described alongside Sprout Method |
| Working Effectively with Legacy Code | 11 | 115-126 | Using Wrap Method for dependency breaking |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
