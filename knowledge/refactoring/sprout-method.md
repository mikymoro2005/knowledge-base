# Sprout Method

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `sprout-method`

---

## Descrizione

Sprout Method is a technique for adding a new feature to legacy code by writing the new logic in a clean, separate method and calling it from the existing code. The existing method gets exactly one new line: a call to the new method. The new method is fully tested in isolation, while the existing legacy code is minimally changed. This approach minimizes invasion into existing code — you do not untangle the legacy method's internals; you simply add new behavior alongside it. The sprout method follows the Open/Closed Principle: the existing method remains closed for modification but open for extension via the new call.

## Quando usarlo

- When adding a new feature to a large, untested legacy method
- When the existing method is too tangled or complex to safely modify internally
- When you need to add post-processing after a legacy method completes its work
- When adding validation that must run before the legacy method's core logic
- When the new feature is orthogonal to the existing logic (logging, auditing, notifications)
- When you have time to write tests for the new code but not to refactor the entire legacy method

## Quando NON usarlo

- When the legacy method is already under test and the change is simple enough to add inline safely
- When the sprout method would need access to many private fields of the legacy class — consider Sprout Class instead
- When you are doing a full refactoring of the legacy method — extract the entire method rather than sprouting
- When the new behavior fundamentally changes the control flow of the existing method — Sprout Method does not alter existing logic
- When the sprout method would be called conditionally in many places — consider Wrap Method instead

## Vantaggi

- Minimal invasion of legacy code — only one line is added to the existing method
- New code is fully testable in isolation — clean inputs and outputs
- Does not require understanding the entire legacy method — just enough to know where to add the call
- Preserves the existing behavior completely — the legacy path is untouched
- Creates a natural boundary between old and new code
- Can be applied incrementally — sprout one method per feature, building a library of clean tested methods

## Svantaggi

- Can lead to a class with many unrelated "sprouted" methods if overused
- Does not reduce the complexity of the legacy method — the old mess remains
- May require passing many parameters if the sprout method needs data from the legacy method's scope
- If the legacy method has complex control flow, finding the correct insertion point for the call may be difficult
- The legacy method still has no tests — only the sprout method is tested

## Regole

1. The existing method should have exactly ONE new line added: the call to the sprout method
2. The sprout method must be independently testable — prefer parameters over accessing fields
3. Write tests for the sprout method BEFORE or simultaneous with writing its implementation
4. If the sprout method needs data from the legacy method, pass it as parameters — do not extract local variables
5. When the sprout method is added before existing logic, consider whether Wrap Method would be more appropriate

## Best Practices

- Make the sprout method package-private or protected so tests in the same package can access it
- Name the sprout method clearly about WHAT it does, not WHERE it is called (e.g., `logHighValueTransaction` not `processContinuation`)
- Keep the sprout method small and focused on a single responsibility
- If the sprout method needs many parameters, consider whether a Sprout Class (an entirely new class) would be cleaner
- Test the sprout method in isolation with unit tests, then verify the integration with a characterization test
- After adding the sprout method, the legacy method may become a candidate for Extract Method on the remaining logic

## Errori comuni

- Modifying the internals of the legacy method beyond adding the call — the goal is minimal invasion
- Making the sprout method depend on private fields of the legacy class instead of passing parameters
- Writing the sprout method inline in the legacy method first, then extracting it — defeats the purpose
- Forgetting to test the sprout method because "it's just a few lines"
- Adding multiple sprout method calls in the same legacy method instead of one
- Using Sprout Method when the behavior should wrap around the legacy method (use Wrap Method instead)

## Esempi

### ✅ Buon esempio

Adding email notification to a legacy transaction processor without touching its internals:

```java
// Legacy class — 300 lines, no tests, tangled logic
public class TransactionProcessor {
    private AccountRepository accountRepo;

    public void processTransaction(Transaction tx) {
        // 200 lines of complex legacy logic: validation, database updates,
        // fee calculations, currency conversion — untested and tangled
        // ... lots of code ...

        accountRepo.updateBalance(tx.getAccountId(), tx.getAmount());

        // ... more legacy code ...
    }
}

// Step 1: Add one line to the legacy method
public void processTransaction(Transaction tx) {
        // ... 200 lines of legacy logic ...

        accountRepo.updateBalance(tx.getAccountId(), tx.getAmount());

        // ... more legacy code ...

        // ONE LINE added — call the sprout method
        sendNotificationForHighValue(tx);
}

// Step 2: Create the sprout method — fully testable
void sendNotificationForHighValue(Transaction tx) {
    if (tx.getAmount() > 10000) {
        NotificationService notify = NotificationService.getInstance();
        notify.sendEmail(
            tx.getAccountEmail(),
            "High Value Transaction Alert",
            "A transaction of $" + tx.getAmount() + " was processed."
        );
    }
}

// Step 3: Test the sprout method in isolation
public class TransactionProcessorTest {
    @Test
    public void sendNotificationForHighValue_aboveThreshold_sendsEmail() {
        TransactionProcessor processor = new TransactionProcessor();
        Transaction tx = new Transaction(50000, "test@example.com");
        // No need to mock AccountRepository — sprout method doesn't use it

        processor.sendNotificationForHighValue(tx);

        // Verify email was sent (using a test spy on NotificationService)
        // ...
    }

    @Test
    public void sendNotificationForHighValue_belowThreshold_doesNotSendEmail() {
        TransactionProcessor processor = new TransactionProcessor();
        Transaction tx = new Transaction(100, "test@example.com");

        processor.sendNotificationForHighValue(tx);

        // Verify no email was sent
        // ...
    }
}
```

### ❌ Cattivo esempio

Modifying the legacy method's internals instead of using Sprout Method:

```java
// BAD: Inline modification of legacy method instead of sprouting
public void processTransaction(Transaction tx) {
        // ... 200 lines of legacy logic ...

        accountRepo.updateBalance(tx.getAccountId(), tx.getAmount());

        // BAD: Added 15 lines inline in the middle of legacy code
        // This mixes new logic with old, cannot test this path easily
        if (tx.getAmount() > 10000 && tx.getAccountEmail() != null) {
            try {
                NotificationService notify = NotificationService.getInstance();
                MimeMessage msg = new MimeMessage(session);
                msg.setRecipients(Message.RecipientType.TO, tx.getAccountEmail());
                msg.setSubject("Alert");
                msg.setText("Large transaction: " + tx.getAmount());
                Transport.send(msg);
            } catch (MessagingException e) {
                logger.error("Failed to send notification", e);
            }
        }

        // ... more legacy code ...
}
```

This is a bad example because the notification logic is tangled inside the legacy method. It cannot be tested independently, adds 15+ lines to already complex code, and any future change to notification behavior requires modifying the legacy class.

## Checklist

- [ ] Did I add exactly one line to the existing method?
- [ ] Is the sprout method independently testable with clear inputs and outputs?
- [ ] Are tests written for the sprout method?
- [ ] Did I pass data as parameters rather than accessing private fields?
- [ ] Is the sprout method at the correct position (before or after the legacy logic)?
- [ ] Would Wrap Method be a better choice for this scenario?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Wrap Method](wrap-method.md) | alternative | Adding behavior around an existing method instead of inside it |
| [Legacy Change Algorithm](legacy-change-algorithm.md) | relates | Step 5 technique for making changes safely |
| [Legacy Code](legacy-code.md) | prerequisite | Context: code without tests |
| [Seam Model](seam-model.md) | relates | Understanding where to insert the sprout call |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Working Effectively with Legacy Code | 7 | 49-56 | Sprout Method technique described |
| Working Effectively with Legacy Code | 8 | 57-66 | Sprout Class as alternative when Sprout Method is insufficient |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
