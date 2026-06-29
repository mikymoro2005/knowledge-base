---
dg-publish: true
graph-id: "two-hats"
category: "principle"
tags: [principle, refactoring]
created: 2026-06-29
---

# Two Hats Metaphor

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `two-hats`

---

## Descrizione

When developing, you constantly swap between two hats: the "adding function" hat and the "refactoring" hat. When wearing the adding-function hat, you add new capabilities and write tests — but you do not change existing code structure. When wearing the refactoring hat, you restructure code without adding any new functionality — and you do not add new tests. You must always be consciously aware of which hat you are wearing at any moment. Swapping between hats is frequent — typically every few minutes during a development session.

## Quando usarlo

- Every time you sit down to write or modify code — clarify which hat you start with
- When you encounter ugly code that needs cleanup before adding a feature
- After completing a refactoring session, before adding the next feature
- During code review, to separate structural feedback from functional feedback
- When committing — each commit should represent a single hat
- When explaining changes to teammates or in pull requests

## Quando NON usarlo

- When you lack the discipline to separate changes — mixing hats inadvertently
- In emergency fixes where speed trumps structure (but pay debt later)
- When the team does not use version control properly to distinguish change types
- When the refactoring is trivial (e.g., fixing a typo) — use judgment on granularity

## Vantaggi

- Makes changes easier to review — each commit has a clear intent
- Prevents accidental behavior changes during restructuring
- Enables safe, confident refactoring because you know exactly what you changed
- Improves communication — "this commit is pure refactoring, no behavior change"
- Makes git bisect more effective since each commit is focused
- Builds discipline and intentionality in the development process

## Svantaggi

- Requires mental discipline to maintain awareness of which hat you are wearing
- Can feel slow — swapping hats every few minutes requires context switching
- Produces more commits, which some teams may not prefer
- Difficult to maintain in high-pressure, deadline-driven environments
- New developers may struggle to distinguish refactoring from functional changes

## Regole

1. While wearing the adding-function hat: do not change any existing code structure; only add new code and new tests.
2. While wearing the refactoring hat: do not add any new functionality; do not add new tests; only restructure existing code.
3. If you need to do both, finish one hat completely before putting on the other.
4. Commit after each hat session — refactoring and features go into separate commits.
5. If you catch yourself switching hats mid-edit, stop, commit what you have, and consciously switch.

## Best Practices

- Start a coding session by deciding which hat to put on first.
- Use your IDE's local history or frequent commits to separate hat changes.
- When you see code that needs refactoring while adding a feature, note it down and switch hats explicitly.
- Use descriptive commit messages that indicate the hat: "refactor: extract discount calculation" vs "feat: add holiday pricing".
- Pair programming helps — one partner can call out when the other unconsciously switches hats.
- Keep refactoring sessions short (5-15 minutes) to maintain focus.

## Errori comuni

- Adding a small feature during a refactoring session because "it's just one line."
- Renaming a method (refactoring) while also adding a new caller (feature) in the same edit.
- Forgetting which hat you're wearing and making both types of change in a single commit.
- Refactoring to enable a new feature, then adding the feature without committing the refactoring first.
- Using "refactoring" as an excuse to sneak in unrelated behavioral changes.

## Esempi

### ✅ Buon esempio

```java
// === HAT 1: Refactoring (commit: "refactor: extract validation logic") ===
// BEFORE
public void registerUser(String username, String email, String password) {
    if (username == null || username.trim().isEmpty()) {
        throw new IllegalArgumentException("Username required");
    }
    if (email == null || !email.contains("@")) {
        throw new IllegalArgumentException("Invalid email");
    }
    if (password == null || password.length() < 8) {
        throw new IllegalArgumentException("Password too short");
    }
    User user = new User(username, email, password);
    userDao.save(user);
}

// AFTER — only restructuring, no new behavior
public void registerUser(String username, String email, String password) {
    validateRegistrationInput(username, email, password);
    User user = new User(username, email, password);
    userDao.save(user);
}

private void validateRegistrationInput(String username, String email, String password) {
    if (username == null || username.trim().isEmpty()) {
        throw new IllegalArgumentException("Username required");
    }
    if (email == null || !email.contains("@")) {
        throw new IllegalArgumentException("Invalid email");
    }
    if (password == null || password.length() < 8) {
        throw new IllegalArgumentException("Password too short");
    }
}

// === HAT 2: Adding function (commit: "feat: add phone number to registration") ===
public void registerUser(String username, String email, String password, String phone) {
    validateRegistrationInput(username, email, password, phone);
    User user = new User(username, email, password, phone);
    userDao.save(user);
}

private void validateRegistrationInput(String username, String email,
                                       String password, String phone) {
    // ... existing validations ...
    if (phone == null || !phone.matches("\\d{10}")) {
        throw new IllegalArgumentException("Invalid phone number");
    }
}
```

Each hat produces a separate commit. The refactoring commit changes only structure. The feature commit adds the phone parameter and its validation. Tests pass after each commit.

### ❌ Cattivo esempio

```java
// Single commit mixing both hats — impossible to review safely
// "feat: add order history and cleanup order service"
public class OrderService {
    private final OrderRepository repository;

    // REFACTORING: renamed from findOrders to findOrdersByCustomerId
    // FEATURE: added sortByDate parameter (new functionality)
    public List<Order> findOrdersByCustomerId(Long customerId, boolean sortByDate) {
        // REFACTORING: collapsed two separate queries into one
        List<Order> orders = repository.findByCustomerId(customerId);
        // FEATURE: added sorting logic
        if (sortByDate) {
            orders.sort(Comparator.comparing(Order::getOrderDate));
        }
        return orders;
    }

    // REFACTORING: removed the old findOrders method (callers updated)
    // FEATURE: added total spent calculation
    public BigDecimal getTotalSpent(Long customerId) {
        return repository.findByCustomerId(customerId).stream()
                .map(Order::getTotal)
                .reduce(BigDecimal.ZERO, BigDecimal::add);
    }
}
```

This single commit contains method renames, structural changes, and new functionality. If a test breaks, it is impossible to tell whether the break is from the rename, the query change, or the new sorting logic. The reviewer cannot verify behavior preservation.

## Checklist

- [ ] I know which hat I am wearing right now — refactoring or adding function.
- [ ] My current edit either only restructures code OR only adds new capability — not both.
- [ ] Each commit belongs to a single hat.
- [ ] I committed my refactoring before starting to add new features.
- [ ] I committed my feature work before switching to a refactoring session.
- [ ] My commit messages clearly indicate which hat was worn.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[refactoring-definition|Refactoring Defined]] | foundation | The core definition of refactoring |
| [[self-testing-code|Self-Testing Code]] | prerequisite | Tests let you refactor with confidence |
| [[technical-debt|Technical Debt]] | consequence | Mixing hats increases technical debt |
| [[rule-of-three|Rule of Three]] | rule | When to decide to refactor |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler) | Ch. 2 | p. 57-58 | Two hats metaphor |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
