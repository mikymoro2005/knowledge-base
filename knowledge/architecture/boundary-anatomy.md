---
---

# Boundary Anatomy

> **Categoria**: architecture
> **Priorità**: CRITICAL
> **ID Grafo**: `boundary-anatomy`

---

## Descrizione

La Boundary Anatomy descrive come i confini architetturali vengono attraversati in un sistema, a diversi livelli di separazione. In un **Monolith**, i confini sono attraversati tramite chiamate a funzione con il Dependency Inversion Principle che controlla la direzione delle dipendenze. Nei **Deployment Components**, i confini sono attraversati tramite librerie condivise (JAR, DLL). Nei **Thread**, i confini sono attraversati tramite comunicazione tra thread. Nei **Local Processes**, i confini sono attraversati tramite comunicazione inter-processo e le dipendenze del codice sorgente sono risolte a link time. Nei **Services**, i confini sono attraversati tramite comunicazione di rete. I trade-off aumentano a ogni livello di separazione.

## Quando usarlo

- Durante la progettazione architetturale per decidere il tipo di confine appropriato
- Quando si valutano i costi e benefici di separare componenti in deployment diversi
- Per comprendere le implicazioni di performance, latenza e deployment di ogni scelta
- Nelle fasi di analisi dei trade-off tra monolite, moduli e microservizi
- Quando si educa il team sulle diverse forme che un confine architetturale può assumere

## Quando NON usarlo

- In sistemi dove la separazione non è ancora un requisito (monolite iniziale)
- In contesti dove tutti i componenti sono necessariamente nello stesso processo
- Quando non c'è ancora chiarezza sui confini architetturali del sistema
- Come guida prescrittiva: ogni contesto ha esigenze diverse

## Vantaggi

- Chiara categorizzazione dei livelli di separazione architetturale
- Comunicazione precisa dei trade-off a ogni livello
- Guida per decidere quando e come separare i componenti
- Vocabolario comune per discutere di confini architetturali
- Collega principi DIP alla realizzazione pratica

## Svantaggi

- Non è una ricetta: ogni sistema ha esigenze uniche
- I confini ibridi (es. monolite che usa anche servizi) creano ambiguità
- L'aumento di complessità a ogni livello non è lineare
- Può portare a over-engineering se applicato dogmaticamente

## Regole

1. Le dipendenze del codice sorgente devono sempre puntare verso i livelli di policy più alti (Dependency Rule)
2. A ogni livello di separazione, i trade-off di latenza, complessità e deployment devono essere valutati esplicitamente
3. Un confine architetturale deve essere valicabile in entrambe le direzioni a livello di design, anche se a livello di deployment è unidirezionale
4. Il tipo di confine deve essere una decisione architetturale esplicita, non accidentale
5. I confini di servizio (rete) devono essere considerati solo quando i benefici superano chiaramente i costi

## Best Practices

- Iniziare con un monolite ben strutturato con confini a livello sorgente (DIP)
- Separare in deployment components solo quando i vantaggi di deployment indipendente sono reali
- Valutare i confini di thread solo per carichi di lavoro concorrenti ben definiti
- Preferire processi locali a servizi di rete quando la latenza è critica
- Mantenere interfacce di confine sottili per ridurre il costo di attraversamento

## Errori comuni

- Saltare direttamente ai servizi (microservizi) senza considerare i livelli intermedi
- Ignorare la latenza di attraversamento del confine (chiamate di rete)
- Creare confini di servizio per componenti che cambiano insieme (scheduling di deployment accoppiato)
- Sottovalutare la complessità della comunicazione inter-processo rispetto a quella in-process
- Non applicare il DIP ai confini intra-processo (monolite senza interfacce)

## Esempi

### ✅ Buon esempio: Confine a livello sorgente con DIP in un monolite

```java
// === Livello Policy (nucleo del dominio) ===
public interface UserRepository {
    Optional<User> findById(UserId id);
    List<User> findActiveUsers();
    void save(User user);
}

// === Use Case (dipende dall'interfaccia, non dall'implementazione) ===
public class RegisterUserUseCase {
    private final UserRepository userRepository;
    private final EmailService emailService;

    public RegisterUserUseCase(UserRepository userRepository,
                                EmailService emailService) {
        this.userRepository = userRepository;
        this.emailService = emailService;
    }

    public UserId execute(RegisterUserCommand command) {
        User user = User.create(command.name(), command.email());
        userRepository.save(user);
        emailService.sendWelcomeEmail(user.getEmail());
        return user.getId();
    }
}

// === Livello Database (implementazione concreta) ===
// La dipendenza del codice sorgente va dall'implementazione all'interfaccia
// (DIP), ma a runtime la chiamata è diretta nello stesso processo/JVM.
public class JpaUserRepository implements UserRepository {
    private final EntityManager entityManager;

    public JpaUserRepository(EntityManager entityManager) {
        this.entityManager = entityManager;
    }

    @Override
    public Optional<User> findById(UserId id) {
        UserEntity entity = entityManager.find(UserEntity.class, id.getValue());
        return Optional.ofNullable(entity).map(this::toDomain);
    }

    @Override
    public List<User> findActiveUsers() {
        return entityManager
            .createQuery("SELECT u FROM UserEntity u WHERE u.active = true",
                         UserEntity.class)
            .getResultList().stream()
            .map(this::toDomain)
            .toList();
    }

    @Override
    public void save(User user) {
        entityManager.persist(toEntity(user));
    }

    private User toDomain(UserEntity entity) { /* mapping... */ }
    private UserEntity toEntity(User domain) { /* mapping... */ }
}

// === Punto di ingresso (Assembly) ===
public class Application {
    public static void main(String[] args) {
        EntityManagerFactory emf = Persistence.createEntityManagerFactory("my-pu");
        UserRepository userRepo = new JpaUserRepository(emf.createEntityManager());
        EmailService emailSvc = new SmtpEmailService("smtp.example.com");

        RegisterUserUseCase registerUseCase =
            new RegisterUserUseCase(userRepo, emailSvc);

        // Tutto nello stesso processo — chiamate dirette a funzione
        RegisterUserCommand cmd = new RegisterUserCommand("Mario", "mario@example.com");
        UserId id = registerUseCase.execute(cmd);
        System.out.println("Utente creato: " + id);
    }
}
```

Spiegazione: In un monolite, i confini sono attraversati con chiamate a funzione dirette (stesso heap, stesso stack). Il DIP controlla la direzione delle dipendenze a livello di codice sorgente: `RegisterUserUseCase` dipende dall'interfaccia `UserRepository`, non da `JpaUserRepository`. Il confine esiste a livello di design ma non a livello di deployment.

### ❌ Cattivo esempio: Dipendenza diretta tra strati senza interfaccia

```java
// === Nessun confine architetturale — dipendenza diretta ===
public class UserService {
    // Dipendenza diretta dall'implementazione concreta del database
    private final JpaUserRepository jpaRepository;

    public UserService(JpaUserRepository jpaRepository) {
        this.jpaRepository = jpaRepository;
    }

    public void deactivateUser(String userId) {
        // Il service conosce i dettagli del database (JPA entity)
        UserEntity entity = jpaRepository.findById(userId)
            .orElseThrow(() -> new EntityNotFoundException(userId));
        entity.setActive(false);
        entity.setDeactivatedAt(LocalDateTime.now());
        jpaRepository.save(entity);
    }
}

// === Problemi ===
// 1) UserService dipende da JpaUserRepository — non c'e' interfaccia
// 2) UserService gestisce entity JPA — conosce dettagli di persistenza
// 3) Non si puo' testare unitariamente UserService senza database
// 4) Cambiare database richiede modifiche a UserService
// 5) Non esiste un confine architetturale: e' tutto accoppiato
```

Spiegazione: L'assenza di un'interfaccia tra lo strato di servizio e quello di persistenza crea un sistema senza confini architetturali. Il `UserService` dipende direttamente da classi di infrastruttura (`JpaUserRepository`, `UserEntity`), violando la Dependency Rule. Non e' possibile testare i use case senza database, e cambiare tecnologia di persistenza richiede modifiche in piu' strati.

## Checklist

- [ ] Il tipo di confine (sorgente, deployment, thread, processo, servizio) e' una decisione esplicita
- [ ] In un monolite, il DIP e' applicato a ogni confine architetturale
- [ ] I trade-off di latenza e complessita' sono documentati per ogni confine
- [ ] Le interfacce di confine sono sottili e focalizzate
- [ ] I componenti che cambiano insieme non sono separati da confini di servizio
- [ ] La direzione delle dipendenze rispetta la Dependency Rule

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[partial-boundaries|Partial Boundaries]] | estensione | Versioni leggere dei confini architetturali completi |
| [[humble-object-pattern|Humble Object Pattern]] | correlazione | Come Humble Object viene applicato ai confini architetturali |
| [[database-gateway|Database Gateway]] | implementazione | Esempio di confine a livello sorgente con DIP |
| [[test-boundary|Test Boundary]] | correlazione | I test come componenti al di fuori dei confini del sistema |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 18 | -- | Anatomia dei confini architetturali a vari livelli |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
