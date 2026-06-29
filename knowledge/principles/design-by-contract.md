# Design by Contract (DbC)

> **Categoria**: principle
> **Priorità**: CRITICAL
> **ID Grafo**: `design-by-contract`

---

## Descrizione

Design by Contract (DbC) is a software design approach where components define formal, verifiable interfaces through three types of assertions: preconditions (what the caller guarantees before calling), postconditions (what the method guarantees upon return), and class invariants (what must always hold true for the object). Rights and responsibilities are made explicit between caller and callee, analogous to a legal contract. If the caller meets the preconditions, the method guarantees the postconditions. If the contract is violated, the system crashes early rather than producing incorrect results. Originally formalized by Bertrand Meyer for the Eiffel language, DbC is adapted pragmatically in mainstream languages through assertions, validation libraries, and type systems.

## Quando usarlo

- When designing public APIs, interfaces, and library boundaries
- When the cost of failure is high (financial systems, medical software, critical infrastructure)
- When building components consumed by multiple teams
- When defining abstraction layers where trust boundaries exist
- When writing complex algorithms where correctness is essential
- When establishing architectural boundaries in large systems

## Quando NON usarlo

- Do not use DbC to validate user input — that's input validation, not contract enforcement
- Do not use assertions for normal error handling (e.g., file-not-found should not crash, it should throw)
- Do not apply DbC so aggressively that performance degrades in hot paths (use assertions disabled in production)
- Do not use DbC in isolation without complementary testing strategies
- Do not write contracts that are too complex to reason about — contracts should be simple and verifiable

## Vantaggi

- Makes assumptions explicit — no hidden expectations between modules
- Catches bugs early and precisely — crashes at the violation point, not downstream
- Serves as live documentation — the contract defines exactly how to use the component
- Reduces defensive programming — if the contract says input is non-null, you skip the null check inside
- Provides a clear debugging trail — every violation tells you exactly what went wrong
- Foundation for reliable software design at scale

## Svantaggi

- Runtime assertion checking adds performance overhead (can be disabled in production)
- Requires discipline to define and maintain contracts as code evolves
- Contracts may create false confidence if not tested thoroughly
- Overly strict contracts can reduce reusability
- Not all languages provide native DbC support (Eiffel does; Java/TypeScript need libraries or discipline)

## Regole

1. Preconditions define what the caller guarantees — if violated, the caller is at fault
2. Postconditions define what the method guarantees — if violated, the method is at fault
3. Class invariants define what must always hold — if violated, the object is in an invalid state
4. Crash early — if a contract violation is detected, fail immediately, do not try to recover
5. Do not use contract violations for normal error handling — they indicate bugs, not exceptional conditions
6. The contract is part of the interface — document it clearly for all callers

## Best Practices

- Validate preconditions at the start of every public method; validate postconditions before returning
- Use your language's type system to enforce contracts where possible (non-null types, sealed classes)
- In Java, use `Objects.requireNonNull()`, `assert` statements, or libraries like Google's Preconditions
- In TypeScript, use `asserts` type guards, `never` types, and strict null checks
- Document preconditions and postconditions in JSDoc/JavaDoc for every public method
- Separate contract validation from business logic — consider aspect-oriented approaches
- Test both valid and invalid contract scenarios (boundary testing)

## Errori comuni

- Using DbC assertions for input validation (assertions can be disabled; validation must always run)
- Writing postconditions that are too vague ("returns the correct result") to be verifiable
- Ignoring invariants — they catch the most subtle object corruption bugs
- Continuing execution after a contract violation instead of crashing
- Writing contracts that leak implementation details (postconditions should describe effect, not implementation)
- Forgetting to document contracts, making them invisible to callers

## Esempi

### Buon esempio

```typescript
/**
 * Transfers funds between accounts.
 *
 * @precondition amount > 0
 * @precondition source.balance >= amount
 * @precondition source !== destination
 * @postcondition source.balance === previousSourceBalance - amount
 * @postcondition destination.balance === previousDestBalance + amount
 * @invariant this.totalBalance() === sum of all account balances
 */
class BankService {
  transfer(source: Account, destination: Account, amount: number): void {
    // Preconditions
    console.assert(amount > 0, 'Amount must be positive');
    console.assert(source !== destination, 'Cannot transfer to same account');
    console.assert(source.balance >= amount, 'Insufficient funds');

    const prevSourceBalance = source.balance;
    const prevDestBalance = destination.balance;

    // Domain logic
    source.debit(amount);
    destination.credit(amount);

    // Invariant check
    console.assert(this.checkInvariant(), 'Total balance invariant violated');

    // Postconditions
    console.assert(
      source.balance === prevSourceBalance - amount,
      'Postcondition failed: source balance'
    );
    console.assert(
      destination.balance === prevDestBalance + amount,
      'Postcondition failed: destination balance'
    );
  }

  private checkInvariant(): boolean {
    const total = this.accounts.reduce((sum, a) => sum + a.balance, 0);
    return Math.abs(total - this.totalBalance()) < 0.001;
  }
}
```

Spiegazione: The contract is explicit and verifiable. Preconditions protect against invalid input. Postconditions verify the operation had the intended effect. The invariant ensures system consistency. Violations crash early with a clear message pointing to the failure.

### Cattivo esempio

```typescript
// No contract — everything is implicit, and bugs surface in confusing ways

class ShoppingCart {
  addItem(item: Item): void {
    // No precondition checks — what if item is null? what if quantity is 0?
    this.items.push(item);
  }

  checkout(): number {
    // Silent failures — null pointer access deep in helper code
    return this.items.reduce((total, item) => total + item.price * item.qty, 0);
    // Bug: if item.qty is undefined, you get NaN instead of an error.
    // Bug: if items is empty, checkout returns 0 (maybe OK, but is it intended?)
    // Bug: no validation that items are in stock
    // Bug: no check that total is within limits
  }
}

// Problem: Caller has no idea what preconditions apply.
// Bug surfaces as NaN in the total — hard to trace.
// No invariant tells you the cart is corrupt.
```

Spiegazione: There are no contracts. The caller can pass null items, empty carts, zero quantities — the code silently produces wrong results (NaN, 0) rather than failing immediately with a clear message. Debugging requires tracing through methods hoping to spot where something goes wrong.

## Checklist

- [ ] Do all public methods have documented preconditions and postconditions?
- [ ] Are preconditions validated at method entry?
- [ ] Are postconditions verified before method return?
- [ ] Are class invariants established in constructors and maintained by all methods?
- [ ] Are contract violations distinguished from normal error handling?
- [ ] Are the contracts documented for API consumers (callers)?
- [ ] Do tests cover both valid and invalid contract scenarios?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [The Pragmatic Programmer](../principles/pragmatic-programmer.md) | associated | DbC is a pragmatic tool for building reliable software with explicit responsibility |
| [Orthogonality](orthogonality.md) | complements | DbC provides the contracts that make orthogonal components safe to compose independently |
| [Temporal Coupling](../anti-patterns/temporal-coupling.md) | associated | DbC can make temporal dependencies explicit through pre/postconditions on ordered calls |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| The Pragmatic Programmer | Ch. 4 — Pragmatic Paranoia | p. 107-118 | Design by Contract: preconditions, postconditions, invariants, crash early |
| The Pragmatic Programmer | Ch. 4 — Pragmatic Paranoia | p. 108-109 | Eiffel language, DBC concepts adapted pragmatically |
| The Pragmatic Programmer | Ch. 4 — Pragmatic Paranoia | p. 115 | "Crash early" principle |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
