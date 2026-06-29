---
dg-publish: true
graph-id: "dependency-inversion-principle"
category: "principle"
tags: [principle, clean-code, clean-architecture]
created: 2026-06-29
---

# Dependency Inversion Principle

> **Categoria**: principle
> **Priorita**: HIGH
> **ID Grafo**: `dip`

---

## Descrizione

Depend on abstractions, not on concretions. High-level modules should not depend on low-level modules; both should depend on abstractions. Abstractions should not depend on details; details should depend on abstractions. Achieved through interfaces and dependency injection.

## Quando usarlo

- When designing modules that should be independent of concrete implementations
- When writing code that interacts with external systems (databases, APIs, file systems)
- When you need to test a module in isolation (mock/stub dependencies)
- When the implementation of a dependency is likely to change
- When building layered architectures where higher layers should not depend on lower layers directly

## Quando NON usarlo

- For stable, low-level utilities (e.g., `StringUtils`, `MathHelper`) that have no abstractions and never vary
- In simple CRUD applications where the implementation is the only one and will never change
- When the cost of maintaining interfaces equals or outweighs the benefit of decoupling
- For value objects and data transfer objects that carry data and have no behavior

## Vantaggi

- High-level modules are decoupled from low-level implementation details
- Dependencies can be swapped without changing the dependent code
- Modules are more testable with mocks and stubs
- Reduces the impact of changes to low-level modules
- Enforces clean architecture boundaries and separation of concerns

## Svantaggi

- Increases the number of interfaces and classes
- Adds indirection that can make the code harder to navigate
- Requires a dependency injection mechanism (DI container or manual wiring)
- Can lead to over-abstraction if applied everywhere without judgment

## Regole

1. High-level modules should not import anything from low-level modules
2. Both high-level and low-level modules should depend on abstractions (interfaces, abstract classes)
3. Abstractions should define what behavior is needed, not how it is implemented
4. Dependencies should be injected (constructor, setter, or parameter), not created internally
5. Do not depend on concrete classes that are volatile (subject to frequent change)

## Best Practices

- Use constructor injection as the primary mechanism for supplying dependencies
- Define interfaces in the same package/module as the consumer, not the implementor
- Use a dependency injection framework (Spring, Guice) or manual wiring for object graphs
- Keep interfaces stable and focused on the needs of the client
- Avoid leaking implementation details through abstraction interfaces
- Consider the direction of dependencies: source code dependencies should point inward toward high-level policy

## Errori comuni

- Creating interfaces only because "you might need them later" (YAGNI violation)
- Depending on concrete classes directly in high-level modules
- Putting the interface definition in the low-level module (inverted ownership)
- Making the interface mirror the concrete class rather than the client's needs
- Using service locator pattern as a substitute for proper dependency injection

## Esempi

### ✅ Buon esempio

```java
// Alta astrazione: definita dal consumatore
public interface UserRepository {
    User findById(String id);
    void save(User user);
}

// Alto livello: dipende dall'astrazione, non dal dettaglio
public class UserService {
    private final UserRepository userRepository;

    public UserService(UserRepository userRepository) {
        this.userRepository = userRepository;
    }

    public User getUser(String id) {
        return userRepository.findById(id);
    }
}

// Basso livello: implementa l'astrazione
public class PostgresUserRepository implements UserRepository {
    @Override
    public User findById(String id) {
        // Logica di accesso al database Postgres
        return new User(id, "Mario");
    }

    @Override
    public void save(User user) {
        // Salva su Postgres
    }
}
```

Sia `UserService` (alto livello) che `PostgresUserRepository` (basso livello) dipendono dall'astrazione `UserRepository`. L'implementazione puo essere sostituita (es. con `MongoUserRepository`) senza modificare `UserService`.

### ❌ Cattivo esempio

```java
// Alto livello dipende direttamente dal basso livello
public class UserService {
    private final PostgresUserRepository userRepository;

    public UserService() {
        this.userRepository = new PostgresUserRepository();
    }

    public User getUser(String id) {
        return userRepository.findById(id);
    }
}

public class PostgresUserRepository {
    public User findById(String id) {
        // Logica di accesso al database Postgres
        return new User(id, "Mario");
    }
}
```

`UserService` dipende direttamente da `PostgresUserRepository` concreto. Non e possibile testare `UserService` in isolamento senza un database reale, e cambiare implementazione (es. passare a MongoDB) richiede di modificare `UserService`.

## Checklist

- [ ] Le dipendenze sono iniettate (costruttore, setter o parametro)?
- [ ] I modelli di alto livello importano solo interfacce/astrazioni?
- [ ] Le interfacce sono possedute dal consumatore, non dall'implementatore?
- [ ] Le implementazioni concrete possono essere sostituite senza modificare il consumatore?
- [ ] I test possono utilizzare implementazioni mock/stub delle dipendenze?
- [ ] Non ci sono chiamate a `new` per oggetti che rappresentano dipendenze volatili?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[open-closed-principle|Open-Closed Principle]] | complementare | DIP fornisce le astrazioni per rendere il codice estensibile |
| [[single-responsibility-principle|Single Responsibility Principle]] | complementare | SRP mantiene ogni classe focalizzata sulla sua responsabilita |
| [[factory-pattern|Factory Pattern]] | implementa | Factory pattern aiuta a gestire la creazione di dipendenze |
| [[adapter-pattern|Adapter Pattern]] | implementa | Adapter adatta interfacce esterne alle astrazioni del sistema |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 11 | 210+ | Dependency Injection and DIP |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
