# The Pragmatic Programmer

> **Categoria**: principle
> **Priorità**: CRITICAL
> **ID Grafo**: `pragmatic-programmer`

---

## Descrizione

The Pragmatic Programmer mindset is a philosophy of software development centered on personal responsibility, continuous learning, and craftsmanship. It encourages developers to take ownership of their work, maintain quality proactively, think critically about every decision, and approach programming as a craft rather than a mechanical task. The core tenets include caring about your work, refusing to live with "broken windows" (low-quality code), being a catalyst for positive change, and always keeping the big picture in mind.

## Quando usarlo

- As a foundational mindset at the start of any software project
- When onboarding new team members to establish team culture
- During code reviews to evaluate decisions against pragmatic principles
- When facing technical debt or quality degradation in a codebase
- When mentoring junior developers on professional software development
- Every day as a guiding philosophy for all development activities

## Quando NON usarlo

- Do not use pragmatism as an excuse for expediency that sacrifices long-term quality
- Do not apply it dogmatically — pragmatism requires judgment, not rigid rules
- Do not use "catalyzing change" to push unnecessary changes without team buy-in
- Do not confuse "taking responsibility" with taking on blame or working in isolation

## Vantaggi

- Produces more reliable, maintainable, and higher-quality software
- Fosters a culture of ownership and professional pride on the team
- Reduces accumulation of technical debt by addressing issues early
- Encourages continuous improvement both of the codebase and of personal skills
- Builds trust with stakeholders through reliable delivery and transparent communication

## Svantaggi

- Requires discipline and constant attention — easy to slip into lazy habits
- Can feel exhausting if team culture does not support the same values
- Initial time investment in quality may seem slower to management focused on short-term output
- The "broken window" theory can create guilt when working in legacy codebases with existing issues

## Regole

1. Take responsibility for your work — if you make a mistake, admit it and offer options, not excuses
2. Don't live with broken windows — fix bad designs, wrong decisions, and poor code as soon as you see them
3. Be a catalyst for change — drive improvements rather than waiting for others
4. Remember the big picture — understand how your code fits into the larger system and business goals
5. Care about your craft — take pride in the software you produce

## Best Practices

- When you encounter a "broken window" (a poorly designed function, a missing error check, etc.), fix it immediately if possible, or schedule it for the next commit
- When proposing a change, do the initial work yourself ("grow a starter culture") rather than asking others to do it
- Regularly step back and assess whether your current task aligns with the larger project goals
- Invest time in learning new tools, languages, and techniques — treat your skills as a portfolio
- Communicate openly about problems and timelines; under-promise and over-deliver

## Errori comuni

- Fixating on perfecting trivial details while ignoring major architectural issues
- Using "broken window" theory to justify large refactors that introduce risk without clear value
- Taking responsibility for everything instead of empowering the team to share ownership
- Confusing "being pragmatic" with cutting corners on quality
- Becoming the bottleneck by trying to fix every problem personally

## Esempi

### Buon esempio

```typescript
// A team member notices the error handling utility is inconsistent across modules.
// Instead of ignoring it, they refactor it into a shared module and update consumers.

// shared/error-handler.ts
export class AppError extends Error {
  constructor(
    message: string,
    public readonly code: string,
    public readonly statusCode: number,
    public readonly details?: unknown
  ) {
    super(message);
    this.name = 'AppError';
  }
}

export function assertDefined<T>(
  value: T | null | undefined,
  name: string
): asserts value is T {
  if (value == null) {
    throw new AppError(`${name} is required`, 'REQUIRED_FIELD', 400);
  }
}
```

Spiegazione: The developer sees a "broken window" (inconsistent error handling) and fixes it by creating a shared, typed error utility. This prevents the problem from spreading and establishes a standard pattern for the team.

### Cattivo esempio

```typescript
// A developer adds a new feature but doesn't handle edge cases because
// "the error handling is already messy, one more bad path won't matter."

function processOrder(order: any): void {
  // Saves to database, sends email — but no validation or error handling
  // because "we'll clean it up later"
  saveToDatabase(order);
  sendConfirmationEmail(order.email, order.id);
}
```

Spiegazione: This is a classic "broken window" mentality — instead of fixing or improving the surrounding quality, the developer adds to the problem. The pragmatic programmer would either fix the error handling first or at minimum handle errors in the new code properly.

## Checklist

- [ ] Do I understand how this code fits into the broader system?
- [ ] Have I addressed any broken windows in the area I'm modifying?
- [ ] Am I taking ownership of the quality of my work?
- [ ] Have I considered long-term maintainability, not just short-term delivery?
- [ ] Am I communicating clearly about problems and timelines?
- [ ] Have I taken a moment to think about my approach before writing code?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Orthogonality](orthogonality.md) | complements | Orthogonal design supports the pragmatic principle of keeping components independent and manageable |
| [Knowledge Portfolio](knowledge-portfolio.md) | associated | Knowledge Portfolio is a practical application of the "invest regularly" pragmatic mindset |
| [Programming by Coincidence](../anti-patterns/programming-by-coincidence.md) | contrasts | Programming by coincidence is the opposite of deliberate, pragmatic programming |
| [Tracer Bullets](../methodology/tracer-bullets.md) | associated | Tracer bullets provide the immediate feedback that pragmatic development relies on |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| The Pragmatic Programmer | Ch. 1 — A Pragmatic Philosophy | p. 2-33 | Core mindset, broken windows, catalyst for change, big picture |
| The Pragmatic Programmer | Ch. 7 — While You Are Coding | p. 200-230 | Programming deliberately, avoiding coincidence |
| The Pragmatic Programmer | Ch. 8 — Before the Project | p. 235-250 | The requirements pit, solving real problems |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
