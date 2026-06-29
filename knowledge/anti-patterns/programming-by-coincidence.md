# Programming by Coincidence

> **Categoria**: anti-pattern
> **Priorità**: HIGH
> **ID Grafo**: `programming-by-coincidence`

---

## Descrizione

Programming by Coincidence is the anti-pattern of writing code that works without understanding why. The developer relies on trial-and-error: trying changes until the code appears to work, then moving on without understanding the underlying behavior. The classic symptom is "I changed X and Y broke but I don't understand why." The root cause is a lack of deliberate, grounded understanding of the code, the tools, or the platform. The solution is to program deliberately — only rely on things you understand, document assumptions, verify them explicitly, and never accept code that works by accident.

## Quando usarlo

This is an anti-pattern — it should NEVER be used intentionally. Recognize it so you can avoid it:
- When debugging code that "somehow works" and you are considering modifying it
- When you catch yourself thinking "I don't know why this works, but it does"
- When test results appear correct but you haven't verified why
- When you are tempted to ship code that uses features you don't understand

## Quando NON usarlo

- Never program by coincidence — always understand why your code works
- Do not rely on undocumented behavior of libraries, frameworks, or platforms
- Do not accept a passing test as proof of correctness without understanding the path it exercised
- Do not assume that because something worked once, it will always work

## Vantaggi

There are no real advantages — programming by coincidence only appears productive in the short term.

- (Perceived) Faster initial results — code seems to work with less upfront thinking
- (Perceived) Lower cognitive load — no need to deeply understand the technology

## Svantaggi

- Code breaks in unpredictable ways when underlying assumptions change
- Debugging is nearly impossible because you don't know what the code depends on
- The code is fragile — adding new features or refactoring is extremely risky
- Bugs are mysterious and hard to reproduce ("it works on my machine")
- Wastes more time in debugging than was "saved" by not understanding initially
- Erodes team trust in the codebase and in the developer

## Regole

1. Never accept code that works without understanding why — trace through the logic to verify
2. Know what your tools and libraries actually do — read documentation, not just examples
3. Document every assumption your code makes, and verify those assumptions explicitly
4. "Don't program by coincidence — rely only on deliberate programming and reliable things"
5. If you cannot explain why the code works, treat it as broken until you understand it

## Best Practices

- When you write a piece of code that works on the first try, go verify that you understand exactly why each part contributed to the result
- Use a debugger to step through code you don't fully understand — trace the execution path
- When using a library, write small exploration tests that verify your understanding of its behavior
- Before committing, ask yourself: "Can I explain to someone else exactly why this code works?"
- When something "magically" fixes a problem, investigate the root cause — the magic may be an accident
- Write assertions that document and enforce your assumptions

## Errori comuni

- Using copy-pasted code from Stack Overflow without understanding how it works
- "Fixing" a bug by adding random code until tests pass (code-and-fix debugging)
- Relying on the order of properties in a hash map (JavaScript object property order is not guaranteed)
- Assuming `==` in JavaScript behaves like `===` in most cases
- Depending on garbage collection timing for correctness
- Assuming a function parameter will be passed by reference when it's passed by value (or vice versa)

## Esempi

### Buon esempio

```typescript
// Deliberate programming — the developer understands the behavior

function parseConfig(raw: string): Config {
  const lines = raw.split('\n');
  const config: Config = {};

  for (const line of lines) {
    if (line.trim() === '' || line.startsWith('#')) {
      continue; // Skip empty lines and comments — explicitly handled
    }

    const separatorIndex = line.indexOf('=');
    if (separatorIndex === -1) {
      throw new Error(`Invalid config line (no '='): ${line}`);
    }

    const key = line.slice(0, separatorIndex).trim();
    const value = line.slice(separatorIndex + 1).trim();

    // Explicitly handle value types rather than relying on coercion
    if (value === 'true') { config[key] = true; }
    else if (value === 'false') { config[key] = false; }
    else if (/^\d+$/.test(value)) { config[key] = parseInt(value, 10); }
    else { config[key] = value; }
  }

  return config;
}
```

Spiegazione: Every assumption is explicit. Empty lines and comments are handled deliberately. The separator is explicitly found. Type coercion is controlled. The developer can explain exactly how each input maps to output.

### Cattivo esempio

```typescript
// Programming by coincidence — "it works" but nobody knows why

function processUserInput(input: string): number {
  // "I found this regex on Stack Overflow and it seems to work"
  const regex = /(.*?)\s*(\d+)\s*/;
  const match = input.match(regex);

  // "I added the -1 because the total was off by one"
  return parseInt(match?.[2] ?? '0') - 1;
  // Problem: Why -1? What if the regex doesn't match?
  // What if match[2] is undefined? What if input is null?
}

function mysteriousFix(): void {
  // "I don't know why, but adding this setTimeout fixed the bug"
  setTimeout(() => {
    // "Without this delay, the rendering breaks — I think it's a race condition"
    renderGrid();
  }, 100);
  // Problem: What if 100ms isn't enough on a slow machine?
  // What if the race condition is the root cause and should be fixed properly?
}
```

Spiegazione: Both examples are programming by coincidence. The first function uses a regex the developer doesn't understand, adds an unexplained "-1" offset, and doesn't handle null/undefined. The second relies on an arbitrary timeout to mask a race condition. Both will break unpredictably and are impossible to debug without reading the developer's mind.

## Checklist

- [ ] Can I explain exactly why every line of my code works?
- [ ] Do I understand the API contracts of all libraries and tools I'm using?
- [ ] Have I verified my assumptions with explicit assertions or tests?
- [ ] Am I relying on any undocumented behavior or implementation details?
- [ ] Are there any "magic numbers" or unexplained offsets in my code?
- [ ] Have I removed any workarounds that mask a root cause I don't understand?
- [ ] Would I be comfortable explaining this code to a colleague in a code review?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [The Pragmatic Programmer](../principles/pragmatic-programmer.md) | contrasts | Programming by coincidence is the opposite of deliberate, pragmatic programming |
| [Rubber Duck Debugging](../methodology/rubber-duck-debugging.md) | associated | Rubber duck debugging helps uncover the assumptions that underlie coincidence-driven code |
| [Temporal Coupling](temporal-coupling.md) | associated | Temporal coupling often arises from coincidence: code works because of accidental timing |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| The Pragmatic Programmer | Ch. 7 — While You Are Coding | p. 200-210 | Programming by coincidence: don't rely on accidents, document assumptions |
| The Pragmatic Programmer | Ch. 7 — While You Are Coding | p. 205 | "Don't program by coincidence — rely only on deliberate programming and reliable things" |
| The Pragmatic Programmer | Ch. 7 — While You Are Coding | p. 207 | Assume coincidence means you're relying on something accidental |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
