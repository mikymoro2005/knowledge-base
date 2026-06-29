---
dg-publish: true
graph-id: "kiss"
category: "principle"
tags: [principle, clean-code]
created: 2026-06-29
---

# KISS (Keep It Simple, Stupid)

> **Categoria**: principle
> **Priorita**: HIGH
> **ID Grafo**: `kiss`

---

## Descrizione

Simplicity should be a key goal in design. Unnecessary complexity should be avoided. The simplest solution that works correctly is usually the best. Complex solutions are harder to maintain, understand, debug, and extend over time.

## Quando usarlo

- When designing any solution -- always start with the simplest approach
- When choosing between multiple design alternatives
- When refactoring existing code that has become overly complex
- When writing APIs and interfaces that other developers will consume
- When reviewing pull requests and evaluating proposed changes

## Quando NON usarlo

- When simplicity would sacrifice correctness, safety, or robustness
- When the simple solution does not meet performance requirements and optimization is needed
- When the domain itself is inherently complex (e.g., financial calculations, medical devices) -- the solution must match the domain's complexity
- When the "simple" solution would actually be a hack that creates technical debt

## Vantaggi

- Code is easier to read and understand for other developers
- Fewer bugs due to reduced complexity and fewer edge cases
- Faster development time for initial implementation
- Easier and cheaper to maintain over the long term
- Lower cognitive load when debugging or adding features

## Svantaggi

- May sometimes appear less elegant or clever
- May not account for future requirements that could have been anticipated
- Occasionally the simple solution is less efficient (premature optimization concerns aside)
- Some developers may feel the solution is "too simple" and add unnecessary complexity

## Regole

1. The simplest solution that passes all tests and meets requirements is the best solution
2. Do not add functionality until it is actually needed (YAGNI -- You Ain't Gonna Need It)
3. Avoid clever tricks or optimizations unless they are proven necessary
4. Every piece of complexity must justify its existence with a concrete benefit
5. Code should be written to be read by humans, not as a showcase of language features

## Best Practices

- Prefer simple data structures over complex object hierarchies
- Use primitive types and standard library features before custom abstractions
- Keep methods small (under 20 lines ideally) and focused on one task
- Minimate the number of classes and methods to what is actually needed
- Eliminate dead code, unused parameters, and unnecessary abstractions
- Favor clear, descriptive names over comments that explain "clever" code
- Apply the rule of three: do something three times before abstracting it

## Errori comuni

- Writing overly generic or abstract code "in case we need it later"
- Using complex design patterns for problems that could be solved with a simple if-else
- Over-engineering with layers of indirection, factories, and visitors for trivial tasks
- Impressing other developers with "clever" solutions at the expense of readability
- Adding unnecessary configuration files, dependency injection, or frameworks to simple projects
- Premature optimization that complicates the code without proven performance gains

## Esempi

### ✅ Buon esempio

```java
// Semplice e diretto
public String formatUserName(User user) {
    return user.getFirstName() + " " + user.getLastName();
}
```

La funzione fa esattamente ciò che serve, in modo diretto. Leggibile, testabile, senza astrazioni superflue.

### ❌ Cattivo esempio

```java
// Complesso e inutilmente astratto
public interface UserNameFormatter {
    String format(User user);
}

public class FirstLastUserNameFormatter implements UserNameFormatter {
    @Override
    public String format(User user) {
        return new StringBuilder()
                .append(user.getFirstName())
                .append(" ")
                .append(user.getLastName())
                .toString();
    }
}

public class UserNameService {
    private final UserNameFormatter formatter;

    public UserNameService(UserNameFormatter formatter) {
        this.formatter = formatter;
    }

    public String execute(User user) {
        return formatter.format(user);
    }
}
```

Un formattatore di nome utente non necessita di interfacce, implementazioni separate e service layer. La complessita aggiunta non fornisce alcun beneficio reale rispetto alla semplice funzione.

## Checklist

- [ ] Il codice risolve il problema nel modo piu diretto possibile?
- [ ] Ci sono astrazioni che non sono ancora necessarie (violazione YAGNI)?
- [ ] Il codice puo essere compreso da un altro sviluppatore in pochi secondi?
- [ ] Ogni pattern, interfaccia o classe aggiunge un beneficio misurabile?
- [ ] Ci sono commenti che spiegano "come" invece di "perche"?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | complementare | SRP mantiene le classi piccole e focalizzate, supportando KISS |
| [[spaghetti-code|Spaghetti Code]] | viola | Complessita inutile porta a codice spaghetti |
| [[cohesion|Cohesion]] | complementare | Alta coesione porta a classi semplici e focalizzate |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | Emergent Design | 205+ | Related to minimal classes and methods |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
