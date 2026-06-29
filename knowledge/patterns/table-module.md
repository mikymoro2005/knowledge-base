---
dg-publish: true
graph-id: "table-module"
category: "patterns"
tags: [patterns]
created: 2026-06-29
---

# Table Module

> **Categoria**: patterns
> **Priorità**: HIGH
> **ID Grafo**: `table-module`

---

## Descrizione

Single instance handling business logic for all rows in a database table/view. One object per table, not per row. Good middle ground between Transaction Script and Domain Model. Common in .NET DataSets. Revenue Recognition table example.

## Quando usarlo

See .md

## Quando NON usarlo

See .md

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
public class ProductTableModule {
    private final DataSource ds;

    public Optional<Product> findById(Long id) {
        try (var conn = ds.getConnection();
             var stmt = conn.prepareStatement("SELECT * FROM products WHERE id = ?")) {
            stmt.setLong(1, id);
            var rs = stmt.executeQuery();
            return rs.next() ? Optional.of(mapRow(rs)) : Optional.empty();
        }
    }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: SQL raw sparso ovunque -> se cambia la tabella, caccia al tesoro
public class RandomService {
    @Autowired private JdbcTemplate jdbc;
    public void doSomething() {
        jdbc.query("SELECT * FROM products WHERE price < 100", rs -> {});
    }
}
public class AnotherService {
    @Autowired private JdbcTemplate jdbc;
    public void doOther() {
        jdbc.query("SELECT * FROM products WHERE price < 100", rs -> {}); // Duplicato!
    }
}
```

## Collegamenti

| Target | Relazione | Descrizione |
|--------|-----------|-------------|
| [[domain-model|Domain Model]] | ALTERNATIVE_TO | domain-model e table-module sono pattern architetturali alternativi per la business logic |
| [[transaction-script|Transaction Script]] | ALTERNATIVE_TO | transaction-script e table-module sono pattern architetturali alternativi per la business logic |
| `domain-model` | ALTERNATIVE_TO | domain-model e table-module sono pattern architetturali alternativi per la business logic |
| `transaction-script` | ALTERNATIVE_TO | transaction-script e table-module sono pattern architetturali alternativi per la business logic |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| PoEAA (Fowler) |  | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
