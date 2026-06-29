# Temporal Coupling

> **Categoria**: anti-pattern
> **Priorità**: HIGH
> **ID Grafo**: `temporal-coupling`

---

## Descrizione

Temporal Coupling is an anti-pattern where code depends on the order of execution in ways that are not explicit or enforced. It manifests when method A must be called before method B, but nothing in the interface or type system communicates this requirement. The coupling can be implicit (a hidden assumption about initialization order) or explicit (a required sequence of calls). Temporal coupling breaks concurrency because sequential assumptions prevent parallel execution. The solution is to make dependencies explicit through passing data between methods, using state machines to enforce valid ordering, or designing for inherent parallelism from the start.

## Quando usarlo

This is an anti-pattern — it should NEVER be used intentionally. Recognize it so you can avoid it:
- When you see methods that must be called in a specific order but don't document it
- When you encounter "call this first" comments without compiler enforcement
- When initialization sequences are fragile and break if called out of order
- When concurrent execution produces different results than sequential execution

## Quando NON usarlo

- Never design APIs with implicit ordering dependencies
- Do not require callers to know internal sequencing details that should be encapsulated
- Do not use temporal coupling as a substitute for proper state management

## Vantaggi

There are no real advantages — temporal coupling is always a design smell.

- (Perceived) Simpler initial implementation — sequential thinking is easier than concurrent design

## Svantaggi

- Fragile APIs — callers must know and follow undocumented sequences
- Breaks concurrency — sequential assumptions prevent parallel execution
- Hard to test — test setup must replicate the exact call order
- Difficult to refactor — changing internal order can break callers
- Bugs are intermittent and timing-dependent
- Code is harder to understand — implicit coupling hides the real dependencies

## Regole

1. Make ordering dependencies explicit in the interface or type system, never in comments
2. Design APIs so that any valid call order produces a correct result or fails predictably
3. Use state machines to encode and enforce valid call sequences
4. Pass data through method parameters rather than relying on shared mutable state
5. Design for parallelism by default — if it can't be parallel, make the reason explicit

## Best Practices

- Use builder pattern or factory to encapsulate complex initialization sequences
- Use state machines (enum states, TypeScript discriminated unions) to model legal transitions
- Use the `Result` pattern or monads to propagate state validation through the call chain
- In concurrent code, use structured concurrency and avoid shared mutable state
- When an ordering dependency is unavoidable, make it so the compiler enforces it (e.g., consuming a builder, returning a new type)
- Write integration tests that exercise different call orders to verify robustness

## Errori comuni

- An `open()` method that must be called before `read()` and `write()` with no compiler enforcement
- A `connect()` method that must be called before `send()` with no guarantees
- Two objects that must be constructed in a specific order because one references the other's internals
- A configuration object that must have `setters` called in a particular sequence
- Global state or singletons that implicitly depend on initialization order of modules
- Callbacks or event handlers that assume other handlers have already run

## Esempi

### Buon esempio

```typescript
// No temporal coupling — ordering is either irrelevant or enforced by the type system.

// Option 1: Parameters make dependencies explicit — no hidden order
class FileProcessor {
  async processFile(inputPath: string, outputPath: string): Promise<void> {
    // The method manages its own internal order — caller doesn't need to know
    const content = await fs.readFile(inputPath, 'utf-8');
    const processed = this.transform(content);
    await fs.writeFile(outputPath, processed);
  }

  private transform(content: string): string {
    return content.toUpperCase();
  }
}

// Option 2: Builder pattern makes order a non-issue
class QueryBuilder {
  private filters: string[] = [];
  private sortField?: string;
  private limitCount?: number;

  filter(field: string, value: string): this {
    this.filters.push(`${field}=${value}`);
    return this; // Returns this — order of .filter() calls doesn't matter
  }

  sortBy(field: string): this {
    this.sortField = field;
    return this;
  }

  take(limit: number): this {
    this.limitCount = limit;
    return this;
  }

  build(): string {
    // Order of calling filter/sortBy/take doesn't matter — build() handles it
    const parts: string[] = [];
    if (this.filters.length) parts.push(`WHERE ${this.filters.join(' AND ')}`);
    if (this.sortField) parts.push(`ORDER BY ${this.sortField}`);
    if (this.limitCount) parts.push(`LIMIT ${this.limitCount}`);
    return parts.join(' ');
  }
}
```

Spiegazione: `FileProcessor.processFile()` encapsulates its internal order — the caller doesn't need to know. `QueryBuilder` uses a fluent interface where the order of `filter()`, `sortBy()`, and `take()` calls is irrelevant because `build()` handles composition. No temporal coupling.

### Cattivo esempio

```typescript
// Temporal coupling — order is required but not enforced

class DatabaseConnection {
  private isConnected = false;
  private transaction: any;

  // MUST call connect() before query()
  connect(url: string): void {
    // ... connect to database
    this.isConnected = true;
  }

  // MUST call beginTransaction() before commit()
  // MUST NOT call beginTransaction() twice without commit()
  beginTransaction(): void {
    if (!this.isConnected) throw new Error('Not connected');
    this.transaction = { id: Date.now() };
  }

  // If you call query() without beginTransaction(), it silently fails
  query(sql: string): any[] {
    if (this.transaction) {
      return this.transaction.run(sql);
    }
    // Silent fallback — what should happen?
    return [];
  }

  // Must call beginTransaction() first, then query(), then commit()
  commit(): void {
    if (!this.transaction) {
      // Silent no-op — should this be an error?
      return;
    }
    this.transaction.commit();
    this.transaction = null;
  }
}

// Usage — fragile and error-prone:
const db = new DatabaseConnection();
db.connect('postgres://...');           // Step 1
db.beginTransaction();                   // Step 2
db.query('SELECT * FROM users');        // Step 3
db.commit();                             // Step 4
// If any step is missing or out of order, bugs are silent or confusing.
```

Spiegazione: The DatabaseConnection has four implicit ordering dependencies. Missing a step or calling them in the wrong order produces either silent failures or confusing errors. The API doesn't enforce or document the required sequence. Testing requires carefully reproducing the exact call order.

## Checklist

- [ ] Does my API require methods to be called in a specific order?
- [ ] If so, is the ordering enforced by the type system (not just documented)?
- [ ] Can methods be called concurrently without producing inconsistent results?
- [ ] Are initialization sequences encapsulated so callers don't need to know them?
- [ ] Are there any global variables or singletons that introduce implicit ordering?
- [ ] Could I use a builder, state machine, or factory to eliminate temporal coupling?
- [ ] Do my integration tests try different call orders to catch hidden dependencies?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Orthogonality](../principles/orthogonality.md) | contrasts | Temporal coupling is a form of non-orthogonal design — components are not independent |
| [Design by Contract](../principles/design-by-contract.md) | associated | DbC can make temporal dependencies explicit through preconditions on ordered calls |
| [Programming by Coincidence](programming-by-coincidence.md) | associated | Temporal coupling often works by coincidence until timing changes |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| The Pragmatic Programmer | Ch. 10 — Before the Project | p. 235-250 | Temporal coupling as a design smell |
| The Pragmatic Programmer | Ch. 3 — The Basic Tools | p. 80-90 | Dependencies and ordering in software design |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
