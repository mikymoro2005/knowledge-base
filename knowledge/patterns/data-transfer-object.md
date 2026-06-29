---
dg-publish: true
graph-id: "data-transfer-object"
category: "patterns"
tags: [patterns]
created: 2026-06-29
---

# Data Transfer Object (DTO)

> **Categoria**: patterns
> **Priorità**: HIGH
> **ID Grafo**: `data-transfer-object`

---

## Descrizione

Object carrying data between processes to reduce method calls. No behavior, just getters/setters (or public fields). Serializable. Assembled by server, consumed by client. Avoids chatty remote calls.

## Quando usarlo

See .md

## Quando NON usarlo

See .md

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
// DTO: solo dati, nessuna logica. Immutabile. Serializzabile.
// Usa record (Java 14+) per DTO — automaticamente immutabile, equals/hashCode/toString
public record UserDTO(
    UUID id,
    String name,
    String email,
    LocalDateTime createdAt
) {
    // Validazione al confine (non logica di business)
    public UserDTO {
        Objects.requireNonNull(name, "name non può essere null");
        Objects.requireNonNull(email, "email non può essere null");
    }

    // Factory da entity — confinata qui, non nell'entity
    public static UserDTO from(User user) {
        return new UserDTO(
            user.getId(),
            user.getName(),
            user.getEmail().value(),
            user.getCreatedAt()
        );
    }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: DTO con logica, dipendenze esterne, mutabile
public class UserDTO {
    private String name;       // NO! Mutable, setter pubblici
    private DataSource ds;     // NO! Dipendenza da infrastruttura in un DTO!
    private double cachedTotal;// NO! Stato calcolato in un DTO

    public void setName(String name) { this.name = name; }  // NO! Setter mutabili

    public double getLifetimeValue() {  // NO! Logica di business in un DTO
        try (var conn = ds.getConnection()) {  // ORRORE: query SQL in un DTO!
            var rs = conn.createStatement().executeQuery("SELECT SUM(amount) FROM...");
            return rs.next() ? rs.getDouble(1) : 0;
        }
    }
}
```


## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | DTO isola la responsabilità del trasferimento dati tra layer |
| [[data-abstraction|Data Abstraction]] | RELATED_TO | DTO rappresenta dati astratti senza logica, supportando il principio di Data Abstraction |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| PoEAA (Fowler) |  | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
