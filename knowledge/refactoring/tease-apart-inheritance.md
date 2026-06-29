---
dg-publish: true
graph-id: "tease-apart-inheritance"
category: "refactoring"
tags: [refactoring]
created: 2026-06-29
---

# Tease Apart Inheritance

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `tease-apart-inheritance`

---

## Descrizione

An inheritance hierarchy does two jobs at once. Create two hierarchies and use delegation to invoke one from the other. Big refactoring. Ch.12

## Quando usarlo

See Markdown file.

## Quando NON usarlo

See Markdown file.

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
// DOPO: composizione al posto dell'ereditarieta forzata
public class SchedulingTask {
    private final TaskRepository repository; // Composizione, non ereditarieta

    public SchedulingTask(TaskRepository repository) { this.repository = repository; }

    public void run() {
        /* esegue il task */
        repository.markCompleted(id); // Delega la persistenza
    }
}
```

### ❌ Cattivo esempio

```java
// PRIMA: SchedulingTask eredita save/delete che non gli servono
public abstract class PersistableObject {
    protected void save() { /* salva su DB */ }
    protected void delete() { /* cancella da DB */ }
}

public class SchedulingTask extends PersistableObject {
    // Ereditato save/delete che non c'entrano nulla col task scheduling!
    public void run() { /* ... */ }
}
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring | 1-12 | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
