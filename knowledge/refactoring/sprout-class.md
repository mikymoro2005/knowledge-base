---
dg-publish: true
graph-id: "sprout-class"
category: "refactoring"
tags: [refactoring]
created: 2026-06-29
---

# Sprout Class

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `sprout-class`

---

## Descrizione

Add new feature by creating a NEW class with clean tested code, then instantiate from legacy code. For features too complex for a single method. Old code creates SproutClass, calls its methods.

## Quando usarlo

See .md

## Quando NON usarlo

See .md

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
// Sprout Class: nuova classe pulita invece di allungare la legacy
public class ReportFormatter { // Nuova, testabile, iniettata
    private final TemplateEngine engine;
    public ReportFormatter(TemplateEngine engine) { this.engine = engine; }
    public Report format(ReportData data) {
        return new Report(engine.render("monthly-report", data.toMap()), data.getMonth());
    }
}

// Classe legacy: chiama la sprout class invece di crescere
public class LegacyReportGenerator {
    private final ReportFormatter formatter; // Iniettata!
    public Report generateMonthlyReport(Month month) {
        ReportData data = collectData(month);
        return formatter.format(data); // Delega al nuovo codice
    }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: aggiungere 200 linee alla legacy -> 5200 linee, zero nuovi test
public class LegacyReportGenerator {
    public Report generateMonthlyReport(Month month) {
        // ...5000 linee...
        // Nuove 200 linee aggiunte qui -> classe ancora piu grossa e fragile
    }
}
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Working Effectively with Legacy Code (Feathers) |  | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
