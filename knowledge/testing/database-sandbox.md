# Database Sandbox

> **Categoria**: testing
> **Priorita**: CRITICAL
> **ID Grafo**: `database-sandbox`

---

## Descrizione

Il Database Sandbox e un pattern che assegna un database di test separato per ogni sviluppatore o tester, prevenendo interferenze tra esecuzioni di test parallele. Ogni sviluppatore opera sul proprio schema isolato, con dati seed controllati. I test possono essere eseguiti in parallelo senza conflitti. Questo approccio offre il realismo di un test di integrazione reale senza i rischi di contaminazione tra test.

## Quando usarlo

- In team con piu sviluppatori che eseguono test di integrazione simultaneamente
- Quando il sistema interagisce pesantemente con il database e il mocking e insufficiente
- Per test che verificano query SQL, stored procedure, vincoli di integrita referenziale
- In pipeline CI/CD dove i test vengono eseguiti in parallelo su piu agent
- Quando si devono testare comportamenti specifici del database (transazioni, lock, concorrenza)

## Quando NON usarlo

- Per test puramente unitari che possono usare mock del database (piu veloci, meno configurazione)
- Quando il setup del database sandbox e troppo costoso rispetto al valore dei test
- Quando il database contiene dati sensibili che non possono essere replicati
- Per ambienti con risorse limitate dove sandbox multipli sono insostenibili
- Quando i test possono essere soddisfatti da un database in memoria (H2, HSQLDB)

## Vantaggi

- Isolamento completo: test paralleli non interferiscono tra loro
- Realismo: test su database reale (stesso dialetto SQL, stessi tipi, stesse performance)
- Riproducibilita: ogni esecuzione parte da uno stato seed controllato
- Sicurezza: i test non impattano il database di produzione o di staging condiviso
- Fiducia: maggiore confidence rispetto ai mock quando si testa l'integrazione col DB

## Svantaggi

- Setup costoso: creazione schema, migrazioni, seed dati per ogni sandbox
- Risorsa intensive: CPU, memoria, storage moltiplicati per il numero di sandbox
- Manutenzione: gli script di seed devono essere aggiornati quando lo schema cambia
- Complessita: gestione delle connessioni, configurazioni per-developer
- Velocita: i test su database reale sono piu lenti dei test con mock

## Regole

1. Ogni sandbox DEVE essere completamente isolata: nessun test puo leggere o scrivere dati di un'altra sandbox
2. I dati seed DEVO essere deterministici: stessa versione produce sempre lo stesso dataset
3. La creazione/rimozione della sandbox DEVE essere automatizzata (script, migration tool, container)
4. I test NON DEVO assumere che altri test abbiano popolato la sandbox (ogni test setup e autonomo)

## Best Practices

- Usare container Docker (Testcontainers) per creare database sandbox effimeri
- Versionare gli script di migrazione e seed insieme al codice
- Eseguire il teardown completo della sandbox dopo ogni esecuzione (o usare transazioni rollback)
- Mantenere i dati seed minimi: solo i dati necessari per i test
- Usare profili di configurazione (Spring @Profile, Quarkus @TestProfile) per puntare alla sandbox
- Separare i dati di test per functional area (es. `seed_customers.sql`, `seed_orders.sql`)

## Errori comuni

- Condividere una sandbox tra piu sviluppatori (perde l'isolamento)
- Dimenticare di resettare la sandbox tra esecuzioni (test che dipendono da side effect)
- Seed data troppo grande che rallenta il setup di ogni esecuzione
- Non versionare gli script di seed (inconsistenze tra ambienti)
- Usare dati di produzione offuscati come seed (troppo grandi, contengono edge case irrilevanti)

## Esempi

### Buon esempio

```java
import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.testcontainers.containers.PostgreSQLContainer;
import org.testcontainers.junit.jupiter.Container;
import org.testcontainers.junit.jupiter.Testcontainers;

@Testcontainers
class CustomerRepositoryTest {

    @Container
    static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:15")
            .withDatabaseName("testdb")
            .withUsername("test")
            .withPassword("test");

    private CustomerRepository repository;

    @BeforeEach
    void setUp() {
        // Flyway migrates schema on startup; each test gets a transaction rollback
        DatabaseConnection connection = new DatabaseConnection(
            postgres.getJdbcUrl(), postgres.getUsername(), postgres.getPassword()
        );
        repository = new CustomerRepository(connection);

        // Seed data specific to this test class
        connection.execute("INSERT INTO customers (id, email, status) VALUES (1, 'test@example.com', 'ACTIVE')");
    }

    @AfterEach
    void tearDown() {
        // Clean up seeded data
        repository.deleteAll();
    }

    @Test
    void shouldFindCustomerByEmail() {
        Customer result = repository.findByEmail("test@example.com");

        assertNotNull(result, "Customer should be found");
        assertEquals("test@example.com", result.getEmail());
        assertEquals("ACTIVE", result.getStatus());
    }
}
```

### Cattivo esempio

```java
import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class CustomerRepositoryTest {

    // Shared connection -- no isolation between tests or developers
    private static final String JDBC_URL = "jdbc:postgresql://shared-db-server:5432/team_db";
    private CustomerRepository repository = new CustomerRepository(JDBC_URL, "user", "pass");

    @Test
    void shouldFindCustomerByEmail() {
        // This test assumes another test already inserted the customer
        // OR a shared seed script ran -- fragile and order-dependent
        Customer result = repository.findByEmail("test@example.com");

        assertNotNull(result, "Customer should be found");
    }

    @Test
    void shouldInsertCustomer() {
        Customer customer = new Customer("new@example.com", "PENDING");
        repository.save(customer);

        // This insert persists and may affect other tests/developers
        Customer found = repository.findByEmail("new@example.com");
        assertNotNull(found);
    }
}
```

## Checklist

- [ ] Ogni sandbox e completamente isolata dalle altre (schema, connessione, container)
- [ ] I dati seed sono deterministici e versionati
- [ ] La creazione della sandbox e automatizzata (CI/CD, Docker, script)
- [ ] Ogni test ha il proprio setup dati o usa transazioni con rollback
- [ ] I test non dipendono da dati inseriti da altri test
- [ ] Il teardown pulisce completamente i dati dopo l'esecuzione

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Shared Fixture](shared-fixture.md) | complementare | I seed data della sandbox sono una forma di Shared Fixture |
| [Delta Assertion](delta-assertion.md) | complementare | Delta Assertion per verificare operazioni CRUD nella sandbox |
| [Guard Assertion](guard-assertion.md) | complementare | Guard Assertion verifica che i dati seed siano presenti |
| [Test Anti-Patterns](test-anti-patterns.md) | previene | Erratic Tests causati da interferenze tra test |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| xUnit Test Patterns | Database Sandbox | p. 596-600 | Definizione e pattern completo |
| xUnit Test Patterns | Shared Fixture | p. 305-309 | Relazione tra sandbox e fixture condivise |
| xUnit Test Patterns | Test Database | p. 615-618 | Variante per database di test |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
