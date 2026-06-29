---
---

# Polymorphism as the Foundation of Architecture

> **Categoria**: principle
> **Priorita**: CRITICAL
> **ID Grafo**: `polymorphism-dependency-inversion`

---

## Descrizione

La programmazione orientata agli oggetti e la capacita di ottenere il controllo assoluto sulle dipendenze del codice sorgente attraverso il polimorfismo. Prima dell'OOP: il flusso di controllo dettava le dipendenze. Con l'OOP: le dipendenze possono puntare nella direzione opposta al flusso di controllo (dependency inversion). Risultato: le regole di business non dipendono dall'interfaccia utente, dal database o da qualsiasi dettaglio. Tutte le dipendenze del codice sorgente possono essere invertite inserendo interfacce. L'architettura a plugin diventa universalmente applicabile.

## Quando usarlo

- Quando si vuole isolare il dominio di business dai dettagli tecnici
- Quando si progetta un'architettura a plugin o microservizi
- Quando si vuole ritardare le decisioni su DB, UI, framework
- Quando si vogliono testare unitariamente le regole di business senza infrastruttura
- Quando si costruiscono sistemi che devono durare nel tempo

## Quando NON usarlo

- Quando il sistema e molto piccolo e l'astrazione sarebbe superflua
- Quando si usa un linguaggio che non supporta il polimorfismo
- In contesti dove la semplicita immediata e prioritaria rispetto all'estensibilita futura

## Vantaggi

- Le regole di business rimangono indipendenti e testabili
- Si possono cambiare DB, UI, servizi esterni senza modificare il dominio
- Le decisioni sui dettagli possono essere rimandate
- L'architettura a plugin permette estensione senza modifica del core
- Le dipendenze fluiscono nella direzione corretta: dettagli → dominio

## Svantaggi

- Aumento del numero di interfacce e classi
- Puo portare a over-engineering se applicato indiscriminatamente
- Richiede una chiara comprensione di cosa e "dettaglio" e cosa e "dominio"
- Complessita iniziale piu alta rispetto a un approccio diretto

## Regole

1. Le dipendenze del codice sorgente devono puntare verso l'interno (dai dettagli al dominio)
2. Le interfacce appartengono al dominio, non all'infrastruttura
3. Il flusso di controllo e le dipendenze possono andare in direzioni opposte
4. Ogni confine architetturale deve avere un'interfaccia che inverte la dipendenza

## Best Practices

- Definire le interfacce dei repository nel package di dominio
- Implementare le interfacce nei package infrastrutturali
- Iniettare le dipendenze tramite costruttore (Constructor Injection)
- Usare il pattern Adapter per adattare i servizi esterni alle interfacce del dominio
- Mantenere il dominio libero da annotazioni di framework e librerie esterne

## Errori comuni

- Mettere le interfacce dei repository nel package infrastrutturale (dipendenza dal dettaglio)
- Usare attivamente classi concrete di framework nel dominio (es. HttpServletRequest in un use case)
- Non riuscire a distinguere tra dipendenze di dominio e dipendenze di dettaglio
- Creare un livello di servizio che semplicemente replica il repository (astrazione leaky)

## Esempi

### ✅ Buon esempio: Dipendenza invertita con interfaccia nel dominio

```java
// REGOLA DI BUSINESS — package: com.myapp.domain
// Interfaccia nel dominio: il dominio possiede il contratto
public interface UserRepository {
    User findById(UserId id);
    void save(User user);
}

// Use case: dipende dall'INTERFACCIA, non dall'implementazione
public class CreateUserUseCase {
    private final UserRepository userRepo;
    private final EmailNotifier emailNotifier;

    public CreateUserUseCase(UserRepository userRepo, EmailNotifier emailNotifier) {
        this.userRepo = userRepo;
        this.emailNotifier = emailNotifier;
    }

    public User execute(String email, String name) {
        User user = User.create(email, name);
        userRepo.save(user);
        emailNotifier.sendWelcome(user);
        return user;
    }
}

// IMPLEMENTAZIONE — package: com.myapp.infrastructure.persistence
public class PostgresUserRepository implements UserRepository {
    private final DataSource dataSource;

    public PostgresUserRepository(DataSource dataSource) {
        this.dataSource = dataSource;
    }

    @Override
    public User findById(UserId id) {
        // implementazione con JDBC/JPA/qualsiasi
        return new User();
    }

    @Override
    public void save(User user) {
        // implementazione
    }
}
```

Il flusso di controllo va dal use case al DB, ma la dipendenza del codice sorgente va dal DB al dominio. Le regole di business non sanno nulla di PostgreSQL, JDBC, o HTTP.

### ❌ Cattivo esempio: Il dominio dipende dall'infrastruttura

```java
// REGOLA DI BUSINESS CONTAMINATA — package: com.myapp.domain
// Il dominio dipende direttamente da un dettaglio infrastrutturale
import com.myapp.infrastructure.JdbcTemplate;
import com.myapp.infrastructure.EmailSender;

public class CreateUserService {
    private final JdbcTemplate jdbc;     // dipende da dettaglio DB
    private final EmailSender sender;    // dipende da dettaglio email

    public CreateUserService(JdbcTemplate jdbc, EmailSender sender) {
        this.jdbc = jdbc;
        this.sender = sender;
    }

    public void execute(String email, String name) {
        // Business logic
        jdbc.update("INSERT INTO users VALUES (?, ?)", email, name); // DB nel dominio!
        sender.send(email, "Welcome!"); // Email nel dominio!
    }
}
```

La regola di business dipende direttamente da dettagli concreti (JdbcTemplate, EmailSender). Cambiare libreria DB o servizio email significa modificare il dominio. Le dipendenze del codice sorgente seguono il flusso di controllo, senza inversione.

## Checklist

- [ ] Le interfacce dei servizi esterni sono definite nel dominio, non nell'infrastruttura
- [ ] Il dominio non ha import verso package infrastrutturali
- [ ] Le dipendenze del codice sorgente puntano verso l'interno (dettagli → dominio)
- [ ] Le regole di business sono testabili senza infrastruttura (mock delle interfacce)
- [ ] Le decisioni su DB, UI, framework possono essere rimandate
- [ ] Non ci sono annotazioni di framework nel codice di dominio

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[dependency-inversion-principle|Dependency Inversion Principle]] | fondamento | DIP: astrazioni non devono dipendere da dettagli |
| [[liskov-substitution-principle|Liskov Substitution Principle]] | prerequisito | LSP garantisce che il polimorfismo usato per l'inversione sia sicuro |
| [[packaging-principles|Packaging Principles]] | applicazione | Come organizzare i package per realizzare l'inversione delle dipendenze |
| [[architecture-goal|Architecture Goal]] | correlato | L'inversione delle dipendenze minimizza lo sforzo di modifica |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 5 | — | Polymorphism as the Foundation of Architecture, plugin architecture, dependency inversion |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
