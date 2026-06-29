# Fake Object

> **Categoria**: testing
> **Priorita**: HIGH
> **ID Grafo**: `fake-object`

---

## Descrizione

A Fake Object is a working, simplified implementation of a dependency that is functionally correct but lighter than the real production version. Unlike Stubs and Mocks, which provide canned answers or verify interactions, Fakes contain actual (simplified) logic. A classic example is `InMemoryUserRepository` instead of `JpaUserRepository` — it stores users in a `HashMap` rather than a database, but correctly implements all repository operations. Fakes can be reused across test suites and offer more realistic behavior than Stubs, at the cost of greater implementation complexity.

## Quando usarlo

- When multiple tests or test suites need the same dependency behavior — a reusable Fake reduces duplication compared to configuring Stubs in every test.
- When the dependency manages complex state that is difficult to simulate with Stub return values (e.g., a repository with filtering, pagination, and transactional guarantees).
- When the SUT's interaction with the dependency involves multiple calls that depend on each other (e.g., save then retrieve).
- When you need realistic behavior but the real implementation is too slow, has external dependencies, or requires complex setup (e.g., an embedded database).
- When testing service layers that coordinate multiple repository operations and the interaction pattern is complex.

## Quando NON usarlo

- When a simple Stub would suffice — Fakes are more expensive to build and maintain than Stubs.
- When you need Behavior Verification — Fakes don't track call counts or argument details.
- When the Fake's logic duplicates production logic, creating a need to test the Fake itself.
- When the real implementation is fast, deterministic, and easy to set up in tests (e.g., `LocalDateTime.now()` — no Fake needed).
- When the Fake introduces subtle behavioral differences from the real implementation, leading to false confidence.
- When the Fake must simulate errors or edge cases — Stubs are better for specific error scenarios.

## Vantaggi

- **Realistic behavior**: Fakes exercise real logic paths (filtering, validation, state transitions), not canned responses.
- **Reusability**: Once built, a Fake can be used across hundreds of tests without per-test configuration.
- **Speed**: Far faster than real databases, network services, or file systems while preserving behavioral fidelity.
- **Test independence**: Each test gets its own Fake instance with fresh state, enabling clean, isolated tests.
- **Reduced brittleness**: Tests using Fakes are less coupled to implementation details than tests using Mocks.

## Svantaggi

- **Implementation cost**: Fakes require real code to write and maintain — they are not trivial to create.
- **Behavioral drift**: The Fake may diverge from the real implementation over time, leading to tests that pass but code that fails in production.
- **Testing the Fake**: Complex Fakes may develop their own bugs and need their own tests.
- **Limited error simulation**: Fakes are designed for the happy path; simulating specific error conditions (timeouts, corrupt data) is harder than with Stubs.
- **No interaction tracking**: Fakes don't record method calls, so they cannot verify call counts, order, or argument values.

## Regole

1. A Fake must implement the same interface as the real dependency — tests should be able to substitute either interchangeably.
2. The Fake's logic must be a simplified but correct version of the real implementation's contract.
3. Never add production logic to a Fake — if the Fake needs production logic, the real implementation is testable enough to use directly.
4. Keep Fakes in a dedicated test package (e.g., `src/test/java/infrastructure/fake/`) and reuse across test suites.
5. Document any behavioral differences between the Fake and the real implementation.

## Best Practices

- Start with Stubs and only introduce a Fake when multiple tests duplicate similar Stub configurations.
- Use constructor injection so that Fakes can be easily swapped with real implementations.
- Provide helper methods to pre-populate a Fake with test data (e.g., `fakeRepo.withUser(new User("alice"))`).
- Consider using an interface with both Fake and Real implementations — this makes the substitution seamless.
- Test the Fake against the same contract tests as the real implementation when possible (e.g., shared interface tests).

## Errori comuni

- Building a Fake before a Stub is proven insufficient — YAGNI applies to test infrastructure too.
- Making the Fake too complex, reproducing the full implementation instead of a simplified version.
- Sharing a single Fake instance across parallel test executions, causing race conditions and flaky tests.
- Using a database-backed Fake (e.g., H2 in-memory database) when an in-memory collection would suffice.
- Forgetting to reset the Fake's internal state between test executions, leading to test pollution.

## Esempi

### Buon esempio: InMemoryUserRepository as a Fake

```java
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import java.util.*;
import static org.junit.jupiter.api.Assertions.*;

// The Fake implementation
class InMemoryUserRepository implements UserRepository {
    private final Map<Long, User> store = new HashMap<>();
    private long nextId = 1;

    @Override
    public User save(User user) {
        if (user.getId() == null) {
            user.setId(nextId++);
        }
        store.put(user.getId(), user);
        return user;
    }

    @Override
    public Optional<User> findById(Long id) {
        return Optional.ofNullable(store.get(id));
    }

    @Override
    public List<User> findAll() {
        return new ArrayList<>(store.values());
    }

    @Override
    public void deleteById(Long id) {
        store.remove(id);
    }

    @Override
    public Optional<User> findByEmail(String email) {
        return store.values().stream()
                .filter(u -> u.getEmail().equals(email))
                .findFirst();
    }

    public void clear() {
        store.clear();
        nextId = 1;
    }
}

class UserServiceTest {

    private InMemoryUserRepository userRepo;
    private UserService userService;

    @BeforeEach
    void setUp() {
        userRepo = new InMemoryUserRepository();
        userService = new UserService(userRepo);
    }

    @Test
    void shouldCreateAndFindUser() {
        User saved = userService.createUser("alice@example.com", "Alice");

        assertNotNull(saved.getId());
        Optional<User> found = userService.findUserById(saved.getId());
        assertTrue(found.isPresent());
        assertEquals("Alice", found.get().getName());
    }

    @Test
    void shouldFindUserByEmail() {
        userService.createUser("bob@example.com", "Bob");

        Optional<User> found = userService.findUserByEmail("bob@example.com");
        assertTrue(found.isPresent());
        assertEquals("Bob", found.get().getName());
    }

    @Test
    void shouldReturnEmptyOptionalWhenEmailNotFound() {
        Optional<User> found = userService.findUserByEmail("nonexistent@test.com");

        assertTrue(found.isEmpty());
    }

    @Test
    void shouldDeleteUserById() {
        User saved = userService.createUser("carol@test.com", "Carol");

        userService.deleteUser(saved.getId());

        assertTrue(userService.findUserById(saved.getId()).isEmpty());
    }
}
```

### Cattivo esempio: Fake that duplicates production complexity

```java
// BAD: This Fake is as complex as the real implementation, including SQL-like behavior
class InMemoryUserRepositoryBadFake implements UserRepository {
    // BAD: reproducing pagination, sorting, and caching logic from real implementation
    private final Map<Long, User> store = new ConcurrentHashMap<>();
    private final List<Consumer<User>> listeners = new ArrayList<>(); // duplicates event logic
    private long nextId = 1;
    private int maxPageSize = 100;

    @Override
    public User save(User user) {
        // BAD: validating business rules inside a Fake
        if (user.getEmail() == null || !user.getEmail().contains("@")) {
            throw new IllegalArgumentException("Invalid email");
        }
        if (user.getName() == null || user.getName().isBlank()) {
            throw new IllegalArgumentException("Name required");
        }
        // ... more validation that duplicates the real service layer
        listeners.forEach(l -> l.accept(user)); // duplicates event publishing
        return super.save(user); // wouldn't compile — Fake is not a real impl
    }

    // BAD: too many methods that mirror the real implementation exactly
    // If the Fake is identical to production, just use an in-memory database or the real impl.
}
```

## Checklist

- [ ] I have confirmed that a Stub is insufficient for the testing scenario before building a Fake.
- [ ] The Fake is a simplified but correct implementation of the dependency's contract.
- [ ] The Fake is placed in a dedicated test package and reused across test suites.
- [ ] Each test creates its own Fake instance with fresh state (or clears state in `@BeforeEach`).
- [ ] The Fake does not duplicate business logic or validation that belongs in the domain layer.
- [ ] Behavioral differences between the Fake and the real implementation are documented.
- [ ] The Fake is not shared across parallel test executions without proper isolation.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Test Double](test-double.md) | generalizzazione | Fake is a specific kind of Test Double with simplified implementation |
| [Test Stub](test-stub.md) | confronto | Stub provides canned answers; Fake has real simplified logic |
| [Mock Object](mock-object.md) | confronto | Mock verifies interactions; Fake does not track calls |
| [Fresh Fixture](fresh-fixture.md) | complementare | Fresh Fixture pattern ensures each test gets a clean Fake instance |
| [Creation Method](creation-method.md) | complementare | Creation Methods help build test data for Fake-based tests |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| xUnit Test Patterns (Meszaros, 2007) | 11 | 540-543 | Definizione e implementazione di Fake Object |
| xUnit Test Patterns (Meszaros, 2007) | 11 | 475 | Confronto Fake vs Stub vs Mock |
| xUnit Test Patterns (Meszaros, 2007) | 12 | 580 | Quando preferire Fake a Mock |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
