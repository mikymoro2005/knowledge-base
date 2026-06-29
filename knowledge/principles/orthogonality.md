# Orthogonality

> **Categoria**: principle
> **Priorità**: CRITICAL
> **ID Grafo**: `orthogonality`

---

## Descrizione

Orthogonality in software design means that components are independent: changing one component has no side effects on others. The term comes from mathematics, where two vectors are orthogonal if changing one does not affect the other. In software, orthogonal systems are like helicopter controls — one stick controls vertical movement, another controls lateral movement, with no cross-coupling. An orthogonal change affects exactly one component. This principle applies to code design (modules, classes, functions), team organization (independent teams can work in parallel), and tool selection (each tool does one thing well).

## Quando usarlo

- When designing module boundaries, APIs, or class hierarchies
- When splitting work across team members to minimize merge conflicts
- When designing databases, schemas, and service interfaces
- When evaluating libraries and frameworks — prefer orthogonal tools
- During refactoring to reduce coupling in existing code
- When writing unit tests — orthogonal code is easy to test in isolation

## Quando NON usarlo

- Do not confuse orthogonality with complete isolation — components must still communicate
- Do not over-decompose to the point where configuration and wiring become unmanageable
- Do not force orthogonality where the domain inherently requires coupling (e.g., transaction processing)
- Do not sacrifice cohesion for orthogonality — related behaviors should stay together

## Vantaggi

- Changes are localized — modifying one feature does not break unrelated features
- Testing is simpler — each component can be tested independently
- Teams can work in parallel without stepping on each other's work
- Debugging is faster — problems are isolated to a specific component
- The system is easier to understand and maintain
- Code reuse increases because orthogonal components are more generic

## Svantaggi

- Requires careful upfront design and clear interface contracts
- Can introduce complexity in wiring components together
- May lead to excessive indirection if over-applied
- Can be harder to implement in performance-critical paths where cross-cutting optimizations help

## Regole

1. A change in one module should not require changes in unrelated modules
2. Each component should have a single, well-defined responsibility
3. Each tool or library should do one thing well and not impose its design on your code
4. Each layer of abstraction should be independent of the implementation details of other layers
5. Your database schema should be independent of your UI, and vice versa

## Best Practices

- Design modules that expose a minimal, cohesive interface — hide implementation details
- Use dependency injection to avoid hard-coded dependencies between components
- Write unit tests that verify each component in isolation, mocking external dependencies
- When you find that changing A requires changing B, C, and D, refactor to restore orthogonality
- Keep your technology stack choices independent — your ORM should not dictate your domain model
- Use code generation or metadata-driven design to reduce coupling in repetitive patterns

## Errori comuni

- Two classes that must always be instantiated together (non-orthogonal coupling)
- A method that does several unrelated things (violates orthogonality within the method)
- A database schema that bleeds into the UI layer via tightly coupled queries
- Global state or singletons that couple unrelated parts of the system
- A framework that forces your domain objects to inherit from its base classes

## Esempi

### Buon esempio

```typescript
// Orthogonal design: each class has a single responsibility,
// and they can change independently.

class UserRepository {
  async findById(id: string): Promise<User | null> {
    // Only responsible for data access
    return db.query('SELECT * FROM users WHERE id = $1', [id]);
  }
}

class EmailService {
  async sendWelcomeEmail(email: string): Promise<void> {
    // Only responsible for sending email
    await mailer.send({ to: email, template: 'welcome' });
  }
}

class UserRegistration {
  constructor(
    private readonly users: UserRepository,
    private readonly email: EmailService
  ) {}

  async register(data: RegisterInput): Promise<User> {
    const user = await this.users.save(data.toUser());
    await this.email.sendWelcomeEmail(user.email);
    return user;
  }
}
```

Spiegazione: UserRepository, EmailService, and UserRegistration are orthogonal. We can change the email provider, swap the database, or modify the registration flow without affecting unrelated components. Each class can be tested independently.

### Cattivo esempio

```typescript
// Non-orthogonal: UserService does everything — database, email, logging, metrics.

class UserService {
  async registerUser(data: any): Promise<any> {
    // Direct database access
    const result = await pool.query(
      'INSERT INTO users (name, email) VALUES ($1, $2) RETURNING id',
      [data.name, data.email]
    );

    // Sends email inline
    await transporter.sendMail({
      to: data.email,
      subject: 'Welcome',
      text: 'Thanks for joining'
    });

    // Database-specific ID returned to caller
    return { userId: result.rows[0].id };
  }
}

// Problem: Cannot test without a database + email server.
// Cannot reuse email logic for other features.
// Changing DB library requires changes here.
// Changing email provider requires changes here.
```

Spiegazione: UserService is tightly coupled to database access, email transport, and business logic. Any change to the database library, email provider, or registration rules requires modifying this one God class. Testing requires spinning up both a database and an email server.

## Checklist

- [ ] Does changing one module require changes in unrelated modules?
- [ ] Do my classes and functions have a single, clear responsibility?
- [ ] Can I test each component in isolation without heavy setup?
- [ ] Are my technology choices independent (e.g., DB choice doesn't dictate framework)?
- [ ] Would changing the database affect the UI layer?
- [ ] Can two team members work on different components without merge conflicts?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [The Pragmatic Programmer](pragmatic-programmer.md) | associated | Orthogonality is a core pragmatic principle for reducing risk and complexity |
| [Design by Contract](design-by-contract.md) | complements | DbC provides the contracts that make orthogonal components safe to compose |
| [Temporal Coupling](../anti-patterns/temporal-coupling.md) | contrasts | Temporal coupling is a form of non-orthogonal design where order dependencies exist |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| The Pragmatic Programmer | Ch. 2 — A Pragmatic Approach | p. 34-44 | Orthogonality: helicopter controls metaphor, design, teams, tools |
| The Pragmatic Programmer | Ch. 2 — A Pragmatic Approach | p. 40-41 | Benefits: easier to change, test, debug |
| The Pragmatic Programmer | Ch. 2 — A Pragmatic Approach | p. 42-43 | Orthogonality in teams and tooling |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
