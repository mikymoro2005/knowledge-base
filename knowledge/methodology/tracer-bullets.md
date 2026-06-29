# Tracer Bullets

> **Categoria**: methodology
> **Priorità**: HIGH
> **ID Grafo**: `tracer-bullets`

---

## Descrizione

Tracer Bullets is a development approach inspired by military tracer ammunition. Just as tracer rounds show a gunner where their bullets are landing so they can adjust aim in real time, tracer bullet development builds a thin end-to-end slice of the system first — from user interface through business logic to database — giving the team immediate, visible feedback that the system works. Once the tracer bullet is flying, the team iterates, adding features incrementally while always keeping a working system. This differs from prototyping: tracer bullet code is production-quality and is kept; prototypes are disposable.

## Quando usarlo

- When starting a new project with uncertain requirements or architecture
- When the team needs early validation that the technology stack works end-to-end
- When stakeholders need visible progress before the system is "complete"
- When integrating multiple technologies that have never been used together before
- When building systems with high integration risk (external APIs, complex infrastructure)
- When rapid feedback on architectural decisions is valuable

## Quando NON usarlo

- Do not use in safety-critical systems where every path must be verified before production
- Do not use when the requirements are well-understood and the architecture is straightforward
- Do not confuse tracer bullets with quick-and-dirty hacks — tracer code must be production quality
- Do not use when the cost of building even a thin slice is prohibitive (rare, but possible)
- Do not use if stakeholders cannot accept an incomplete but functional system early on

## Vantaggi

- Provides visible, immediate feedback that the system works end-to-end
- Reduces integration risk by finding problems early when they are cheapest to fix
- Gives stakeholders a concrete demonstration of progress, not just plans
- Builds team confidence through early momentum
- Creates a repeatable build and deploy pipeline from day one
- Avoids the "big bang" integration nightmare at the end of the project

## Svantaggi

- The initial tracer bullet may skip important edge cases and error handling
- Stakeholders may mistake the early working system for a nearly complete product
- The end-to-end slice may impose architectural decisions that later constrain the system
- Requires discipline to keep the tracer code production-quality rather than hacking it together
- Some teams struggle with the iterative mindset and want to finish one layer completely before moving on

## Regole

1. Build a thin end-to-end slice first: user interface -> business logic -> database
2. The tracer bullet code is production-quality and is kept, unlike a prototype
3. Iterate by fleshing out features incrementally while always keeping a working system
4. "Find the target before you fire the big guns" — validate the approach with the tracer first
5. Each iteration adds horizontal or vertical depth to the existing working system

## Best Practices

- Start with the simplest feature that exercises the entire stack (e.g., "Create a User" from UI to DB)
- Automate build, test, and deploy from the very first tracer bullet commit
- Use real tools and real configurations from the start — no mock databases or stub services in the tracer
- Fix the tracer bullet if it goes off target before adding more features
- Show the tracer bullet to stakeholders early and often for feedback
- Add error handling, logging, and monitoring incrementally as you expand the tracer

## Errori comuni

- Writing a throwaway prototype and calling it a tracer bullet (tracer code is kept)
- Building the tracer bullet with mock or simplified components instead of real ones
- Making the first tracer slice too thick or too thin — find the minimal end-to-end path
- Never iterating — leaving the tracer as the entire system with no additional depth
- Not showing the tracer to stakeholders, missing the feedback opportunity
- Letting scope creep bloat the initial tracer into a full release before gathering feedback

## Esempi

### Buon esempio

```typescript
// TRACER BULLET — User Registration (end-to-end, production-quality, minimal)

// 1. Database schema (real, not mock)
// CREATE TABLE users (id UUID PRIMARY KEY, name TEXT NOT NULL, email TEXT UNIQUE);

// 2. Repository layer
interface UserRepository {
  save(user: User): Promise<void>;
  findByEmail(email: string): Promise<User | null>;
}

// 3. Service layer
class RegistrationService {
  constructor(private readonly users: UserRepository) {}

  async register(input: { name: string; email: string }): Promise<User> {
    const existing = await this.users.findByEmail(input.email);
    if (existing) throw new Error('Email already registered');
    const user = new User(crypto.randomUUID(), input.name, input.email);
    await this.users.save(user);
    return user;
  }
}

// 4. API layer (Express route)
app.post('/api/register', async (req, res) => {
  const service = new RegistrationService(new PostgresUserRepository());
  const user = await service.register(req.body);
  res.status(201).json({ id: user.id, name: user.name, email: user.email });
});
```

Spiegazione: This is a complete, production-quality tracer bullet. It exercises the entire stack (Express route -> service -> Postgres repository), uses real components not mocks, and is kept. The team can see the system is working end-to-end. Now they can add error handling, validation, email notifications, etc. incrementally while always having a working system.

### Cattivo esempio

```typescript
// Pseudo-code prototype mistaken for tracer bullet (disposable, not kept)

// "We'll build a quick prototype to validate the concept"

function fakeProcessOrder(order: any): any {
  // No real database — returns hardcoded data
  return { id: 'mock-123', status: 'processed' };
}

// Fake UI with hardcoded data
// Fake API endpoints
// No error handling, no real integration
// "We'll rewrite this properly once the prototype is approved"
```

Spiegazione: This is a prototype, not a tracer bullet. It uses mock data, has no real integration with external systems, and is intended to be thrown away. Incredibly, the team plans to rewrite it anyway. The difference is crucial: a tracer bullet uses real components and production-quality code so it can be evolved into the final system. A prototype is disposable and teaches you much less about real integration challenges.

## Checklist

- [ ] Does the tracer bullet exercise the entire stack end-to-end (UI -> logic -> DB)?
- [ ] Is the tracer bullet code production-quality and intended to be kept?
- [ ] Is the build and deploy pipeline automated from the first tracer commit?
- [ ] Have stakeholders seen the working tracer bullet and provided feedback?
- [ ] Is there a clear plan for what features to add incrementally?
- [ ] Are real components used (no mock databases, no stub services)?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [The Pragmatic Programmer](../principles/pragmatic-programmer.md) | associated | Tracer bullets embody the pragmatic value of visible, immediate feedback |
| [Programming by Coincidence](../anti-patterns/programming-by-coincidence.md) | contrasts | Tracer bullets provide deliberate, visible validation unlike coincidence-driven coding |
| [Rubber Duck Debugging](rubber-duck-debugging.md) | associated | Both provide rapid feedback through externalizing understanding |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| The Pragmatic Programmer | Ch. 2 — A Pragmatic Approach | p. 51-57 | Tracer bullets: end-to-end slicing, iteration, comparison with prototypes |
| The Pragmatic Programmer | Ch. 2 — A Pragmatic Approach | p. 51 | "Find the target before you fire the big guns" |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
