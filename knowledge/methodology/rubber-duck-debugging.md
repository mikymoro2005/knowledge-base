# Rubber Duck Debugging

> **Categoria**: methodology
> **Priorità**: MEDIUM
> **ID Grafo**: `rubber-duck-debugging`

---

## Descrizione

Rubber Duck Debugging is a simple yet highly effective debugging technique: explain your problem step-by-step to someone (or something — it can be a rubber duck, a colleague, or even an inanimate object). The act of articulating the problem, its expected behavior, and the actual behavior forces you to think through the logic carefully. In doing so, you often spot the flaw yourself before the listener even says a word. "A very simple but particularly effective technique for finding the cause of a problem is to explain it to someone else." The technique has become a cultural staple in programming, with rubber ducks commonly found on developers' desks worldwide.

## Quando usarlo

- When stuck on a bug that doesn't make sense after initial investigation
- When you've been staring at the same code for too long without progress
- Before asking a colleague for help — try explaining to the duck first
- When writing a Stack Overflow question — formulating the question often reveals the answer
- When the bug is subtle or intermittent and you need to trace through the logic carefully
- As a first debugging step before escalating to pair programming or code review

## Quando NON usarlo

- Do not use it as a substitute for systematic debugging tools (debugger, logging, profiler)
- Do not use it when the problem is already well-understood — just fix it
- Do not use it if you lack the foundational knowledge to understand the domain — study first
- Do not use rubber duck debugging as an excuse to avoid learning debugging tools

## Vantaggi

- Extremely effective — often reveals the bug in minutes without any tools
- Zero cost — no tools, licenses, or setup required
- Works for any language, framework, or platform
- Builds deeper understanding of the code as a side effect
- Reduces the number of interruptions to colleagues
- Can be done anytime, anywhere, with or without an audience
- Improves communication skills — you practice explaining technical concepts

## Svantaggi

- Only as effective as your ability to reason about your own code
- May not help with bugs caused by insufficient domain knowledge
- Can be awkward if you feel self-conscious talking to an inanimate object
- Does not replace automated testing, static analysis, or systematic debugging
- The duck doesn't talk back — it cannot ask clarifying questions or suggest alternatives

## Regole

1. State the problem explicitly — what is supposed to happen and what is actually happening
2. Walk through the code step-by-step as if explaining to someone with no context
3. Articulate each assumption you are making about the code's behavior
4. Describe what you expect each line or block to do before explaining what it actually does
5. The moment you identify the gap between expectation and reality, you have found the bug

## Best Practices

- Keep a physical rubber duck on your desk as a visible reminder and conversation partner
- Before sending a Slack message or opening a GitHub issue, explain the problem to the duck first
- Write out the problem in a Markdown file or notebook — the writing process itself helps
- Use the technique in code reviews: explain your reasoning to the reviewer line by line
- In pair programming, explain your thought process to the navigator continuously
- For intermittent bugs, trace through every branch and condition out loud

## Errori comuni

- Talking to the duck without actually being methodical — just complaining about the bug
- Skipping the explanation and immediately asking a colleague for help
- Explaining too quickly or jumping to conclusions without step-by-step tracing
- Not actually listening to yourself — the technique requires genuine attention to what you're saying
- Using the duck only as a last resort instead of as a first step when stuck

## Esempi

### Buon esempio

```typescript
// Developer is debugging why users are getting duplicate welcome emails.

// "OK rubber duck, let me trace through the registration flow..."

// Step 1: The register endpoint
async function register(req: Request, res: Response): Promise<void> {
  const { email, name } = req.body;
  
  // "I expect this to create a user and return the created user"
  const user = await userService.register(email, name);
  
  // "Then we send a welcome email"
  await emailService.sendWelcome(user.email);
  
  res.status(201).json({ user });
}

// Step 2: The register method in UserService
async register(email: string, name: string): Promise<User> {
  // "I'm checking for existing users here — if the user exists, I throw"
  const existing = await this.users.findByEmail(email);
  if (existing) throw new Error('User already exists');
  
  // "Then I create and save the new user"
  const user = new User(uuid(), name, email);
  await this.users.save(user);
  
  // "Wait... this is also calling emailService.sendWelcome internally!"
  await this.emailService.sendWelcome(user.email);
  
  return user;
}

// Step 3: The bug! The register endpoint calls emailService.sendWelcome()
// AND register() internally calls emailService.sendWelcome().
// That's TWO emails! By explaining it out loud, the developer spots
// the redundant email call in the service method.
```

Spiegazione: By methodically walking through the registration flow out loud, the developer noticed that the welcome email was being sent in two places — the controller and the service. Rubber duck debugging revealed the duplication that was invisible when just scanning the code silently.

### Cattivo esempio

```typescript
// Developer is frustrated with a bug and complains vaguely

// "This stupid code doesn't work and I don't know why. The duck is useless."

// Instead of methodically tracing:
function processOrders(orders: Order[]): Summary {
  // "Ugh, it's some kind of data issue..." (vague)
  const total = orders.reduce((acc, order) => acc + order.total, 0);
  // "I already checked this a hundred times" (not methodical)
  // "Let me just ask Bob in the next cubicle" (skips the technique)
  
  // The developer never actually traced through the logic out loud.
  // If they had, they might have noticed that `order.total` is sometimes
  // undefined because of a null order in the array that wasn't filtered out.
}

// Result: Bob is interrupted, the bug is eventually found, but the
// developer missed a chance to solve it independently and practice
// their debugging skills.
```

Spiegazione: The developer skipped the methodical step-by-step explanation. They complained vaguely about the code rather than tracing through it. As a result, they didn't discover the null `order` entry themselves and unnecessarily interrupted a colleague.

## Checklist

- [ ] Have I tried explaining the problem to the rubber duck before asking someone else?
- [ ] Am I tracing through the code step-by-step, not just complaining about it?
- [ ] Am I articulating my assumptions explicitly?
- [ ] Am I describing what I expect before checking what actually happens?
- [ ] Have I checked for the gap between expectation and reality?
- [ ] Did the explanation help me identify anything I hadn't noticed before?
- [ ] Have I considered writing down the problem as an alternative to speaking?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [The Pragmatic Programmer](../principles/pragmatic-programmer.md) | associated | Rubber duck debugging embodies the pragmatic value of deliberate, methodical work |
| [Programming by Coincidence](../anti-patterns/programming-by-coincidence.md) | contrasts | Rubber duck debugging helps avoid coincidence by forcing deep understanding |
| [Tracer Bullets](tracer-bullets.md) | associated | Both provide rapid feedback — tracer bullets for system design, rubber duck for bugs |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| The Pragmatic Programmer | Ch. 7 — While You Are Coding | p. 210-212 | Rubber duck debugging: explain the problem step by step |
| The Pragmatic Programmer | Ch. 7 — While You Are Coding | p. 211 | "A very simple but particularly effective technique for finding the cause of a problem is to explain it to someone else" |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
