---
dg-publish: true
graph-id: "wrap-class"
category: "refactoring"
tags: [refactoring]
created: 2026-06-29
---

# Wrap Class

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `wrap-class`

---

## Descrizione

Wrap existing class with new class implementing same interface (Decorator pattern). Add new behavior in wrapper. Existing callers can use wrapper or original. Also called "Decorator" in GoF.

## Quando usarlo

See .md

## Quando NON usarlo

See .md

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
// Wrap Class: avvolgi la legacy senza toccarla
public class ModernLogger implements Logger {
    private final LegacyLogger legacy;

    public ModernLogger(LegacyLogger legacy) { this.legacy = legacy; }

    @Override
    public void info(String msg) {
        legacy.log("[INFO] " + Instant.now() + " - " + msg);
    }

    @Override
    public void error(String msg, Throwable t) {
        legacy.log("[ERROR] " + Instant.now() + " - " + msg + " | " + t.getMessage());
    }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: modificare direttamente LegacyLogger -> rompe tutti i consumatori
public class LegacyLogger {
    public void log(String msg) {
        // Aggiungo timestamp... e rompo tutti i parser di log esistenti!
        System.out.println("[INFO] " + LocalDateTime.now() + " - " + msg);
    }
}
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Working Effectively with Legacy Code (Feathers) |  | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
