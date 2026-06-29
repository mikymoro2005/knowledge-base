# Reversibility

> **Categoria**: principle
> **Priorità**: HIGH
> **ID Grafo**: `reversibility`

---

## Descrizione

Reversibility is the principle that there are no final decisions in software development. Every architectural decision should be reversible — you should be able to change your mind about technology choices without rewriting the entire system. Rather than committing irrevocably to a database, framework, or deployment platform, design your architecture so that decisions can be revisited. As the authors state, "Think of your code as being more like a temporary structure" than a permanent monument. This principle counters the common tendency to make irreversible decisions early in a project when you have the least information.

## Quando usarlo

- When choosing core technologies like databases, frameworks, and cloud providers
- When designing system architecture for a new project
- When writing code that interacts with external systems or services
- When making build-or-buy decisions for infrastructure components
- When the project requirements or market conditions are uncertain
- When operating in a rapidly changing technology landscape

## Quando NON usarlo

- Do not use reversibility as an excuse for not making decisions — indecision is also costly
- Do not over-abstract to the point of YAGNI — add indirection only where change is likely
- Do not sacrifice performance for reversibility if performance is a hard requirement
- Do not assume every decision needs to be reversible; some decisions truly are final (or nearly so)

## Vantaggi

- Reduces risk of poor technology choices — you can pivot without massive rewrites
- Keeps options open as requirements evolve and new technologies emerge
- Encourages clean separation of concerns and good architectural boundaries
- Makes the system more adaptable to changing business needs
- Reduces fear of making decisions — no choice is irreversible

## Svantaggi

- Requires additional abstraction layers that increase initial complexity
- Can lead to over-engineering if applied to decisions unlikely to change
- Adds indirection that makes the code harder to navigate initially
- May introduce performance overhead from abstraction layers

## Regole

1. Every significant technology decision should have a clearly defined abstraction boundary
2. External dependencies should be behind interfaces that you own and control
3. Your domain/business logic should not depend on infrastructure details (database, framework, UI)
4. Configuration should be externalized so that deployment decisions can change
5. "Think of your code as being more like a temporary structure" — design for change, not permanence

## Best Practices

- Put your domain model at the center with no dependencies on frameworks or infrastructure (Hexagonal Architecture / Ports & Adapters)
- Define repository interfaces in your domain layer, with implementations in infrastructure
- Use dependency injection to swap implementations without changing business logic
- Externalize all configuration (database URLs, API keys, feature flags) from code
- Wrap third-party libraries in thin adapter interfaces so they can be replaced
- Use feature flags to make functionality decisions reversible without redeployment

## Errori comuni

- Abstracting too early for decisions that are unlikely to change, creating needless complexity
- Using a persistence framework that tightly couples your domain to the database vendor
- Hard-coding cloud provider API calls directly into business logic
- Making framework choices that are woven throughout the entire codebase (e.g., using Spring's `@Autowired` in domain objects)
- Treating deployment decisions as permanent (e.g., hard-coded IPs, assumptions about single-region deployment)

## Esempi

### Buon esempio

```typescript
// Domain layer — no dependency on database or framework
interface UserRepository {
  findById(id: string): Promise<User | null>;
  save(user: User): Promise<void>;
}

// Application service — depends on abstraction, not implementation
class UserService {
  constructor(private readonly users: UserRepository) {}
}

// Infrastructure layer — implements the interface
class PostgresUserRepository implements UserRepository {
  async findById(id: string): Promise<User | null> {
    const row = await pg.query('SELECT * FROM users WHERE id = $1', [id]);
    return row ? User.fromSnapshot(row) : null;
  }
}

// Another implementation — swap databases without touching domain
class MongoUserRepository implements UserRepository {
  async findById(id: string): Promise<User | null> {
    const doc = await mongo.collection('users').findOne({ _id: id });
    return doc ? User.fromSnapshot(doc) : null;
  }
}

// Wire up via configuration
const repo: UserRepository =
  process.env.DB_TYPE === 'mongo'
    ? new MongoUserRepository()
    : new PostgresUserRepository();
```

Spiegazione: The domain defines a `UserRepository` interface. The database choice is encapsulated behind this boundary. Switching from PostgreSQL to MongoDB requires a new implementation class, not changes to business logic. The decision is reversible.

### Cattivo esempio

```typescript
// Domain logic is tightly coupled to a specific ORM and database.

@Entity('users')
class User {
  @PrimaryGeneratedColumn()
  id!: number;

  @Column()
  name!: string;

  @Column()
  email!: string;

  // Business logic mixed with ORM annotations
  async sendWelcomeEmail(): Promise<void> {
    // Direct email sending in domain object
    await nodemailer.createTransport({...}).sendMail({
      to: this.email,
      subject: 'Welcome'
    });
  }
}

// Problem: Switching from TypeORM to Prisma means rewriting every entity.
// Switching from PostgreSQL to MongoDB is impossible with this schema.
// Business logic is tangled with infrastructure concerns.
```

Spiegazione: The domain model is tightly coupled to TypeORM decorators and a relational schema. Switching databases, ORMs, or even adding a caching layer would require modifying domain entities. The decision to use TypeORM has become irreversible.

## Checklist

- [ ] Can I change my database without rewriting business logic?
- [ ] Can I swap my framework/library with a different one through an adapter layer?
- [ ] Does my domain code have zero imports from frameworks or infrastructure libraries?
- [ ] Are external service calls abstracted behind interfaces I control?
- [ ] Is all configuration externalized from the code?
- [ ] Would changing deployment platform (e.g., AWS to Azure) require minimal changes?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Orthogonality](orthogonality.md) | associated | Reversibility depends on orthogonal design to isolate decisions |
| [Design by Contract](design-by-contract.md) | complements | Contracts at abstraction boundaries make swapping implementations safe |
| [Tracer Bullets](../methodology/tracer-bullets.md) | associated | Tracer bullets help validate decisions early before investing in irreversibility |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| The Pragmatic Programmer | Ch. 2 — A Pragmatic Approach | p. 45-50 | Reversibility: no final decisions, temporary structures |
| The Pragmatic Programmer | Ch. 2 — A Pragmatic Approach | p. 46 | "Think of your code as being more like a temporary structure" |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
