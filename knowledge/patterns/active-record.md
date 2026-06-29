# Active Record

## 1. Descrizione

L'**Active Record** e un pattern in cui un oggetto incapsula sia i dati di una riga del database che la logica di business che opera su quei dati. Ogni istanza corrisponde a una riga del database e ogni attributo dell'oggetto corrisponde a una colonna. Oltre ai dati, l'oggetto include metodi per la persistenza (save, delete) e per il comportamento di dominio.

Tipicamente si usa cosi: `Person.find(1).setName("John").save()`. L'oggetto sa come caricarsi, salvarsi, e cancellarsi dal database, e contiene anche metodi di business come `getFullName()`, `isEligibleForDiscount()`, ecc.

E' diverso da Row Data Gateway perche quest'ultimo contiene solo persistenza senza logica di business. E' diverso da Domain Model perche l'Active Record e strettamente legato alla struttura del database, mentre il Domain Model puo essere indipendente.

## 2. Quando usarlo

- La logica di business e semplice e consiste principalmente in operazioni CRUD
- La struttura del database e stabile e simile agli oggetti del dominio
- La mappatura tra tabella e oggetto e diretta (1:1 o quasi)
- L'applicazione non ha stratificazione complessa (modello + persistenza insieme)
- Si lavora con framework che supportano Active Record (Rails ActiveRecord, Spring Data JDBC, Micronaut Data)
- Il team e piccolo e vuole minimizzare il codice boilerplate

## 3. Quando NON usarlo

- La logica di business e complessa con molte regole che non corrispondono alla struttura tabellare
- Il database ha uno schema divergente dagli oggetti del dominio (normalizzazione, legacy)
- Si vuole una separazione netta tra dominio e persistenza (Domain Model + Data Mapper)
- Esistono ereditarieta complesse o polimorfismo che non si mappano bene a tabelle singole
- Si testa il dominio con unit test e si vuole mockare la persistenza (l'Active Record e difficile da mockare)
- L'applicazione ha requisiti transazionali complessi che richiedono una gestione esplicita dell'Unit of Work

## 4. Vantaggi

- **Semplicita e produttivita**: combinare dati, persistenza e comportamento in un unico oggetto riduce il codice
- **Convenzione su configurazione**: framework come Rails ActiveRecord forniscono molto comportamento automaticamente
- **Intuitivo**: facile da capire e usare, specialmente per domini semplici
- **Rapido sviluppo**: CRUD e semplice logica di business si implementano velocemente
- **Meno file**: un oggetto per concetto invece di DTO + Gateway + Service
- **Ottimo per prototipi**: si parte velocemente e si itera rapidamente

## 5. Svantaggi

- **Accoppiamento persistenza-dominio**: logica di business e dettagli di database sono mescolati
- **Violazione SRP**: l'oggetto ha troppe responsabilita (dati, persistenza, business logic)
- **Difficolta di test**: testare la logica di business richiede un database o mock complessi
- **Scala male con complessita**: logiche di business complesse rendono l'oggetto enorme
- **DB-first**: la struttura del database guida il design dell'oggetto, non il dominio
- **N+1 queries**: facile incorrere in problemi di performance con relazioni eager/lazy

## 6. Regole

- Ogni Active Record corrisponde a una e una sola tabella del database
- I metodi di persistenza devono essere separati dalla logica di business (almeno logicamente)
- Le relazioni devono essere esplicite (belongs_to, has_many) e gestite con caricamento controllato
- La validazione dei dati deve avvenire prima del salvataggio
- Non inserire logica di business complessa nell'Active Record; estrarre in servizi se necessario
- Gestire esplicitamente optimistic locking per la concorrenza

## 7. Best Practices

- Utilizzare **callbacks** (before_save, after_create) per logica trasversale, ma con moderazione
- Mantenere gli Active Record snelli: logica di business complessa va in servizi separati
- Utilizzare **scope** e **query methods** per operazioni di find comuni
- Applicare **validazioni dichiarative** (es. @NotNull, @Size) per l'integrita dei dati
- Sfruttare **migration** per versionare lo schema del database
- Preferire **lazy loading** esplicito con eager loading controllato (es. `JOIN FETCH`)
- Separare i **test di unita** (dominio) dai **test di integrazione** (persistenza)
- Documentare le **query N+1** note e le strategie per evitarle

## 8. Errori comuni

- Inserire troppa logica di business nell'Active Record, creando "God Object"
- Dimenticare di validare i dati prima del salvataggio, causando inconsistenze
- Non gestire la concorrenza: due utenti sovrascrivono la stessa riga
- Creare dipendenze eccessive tra Active Record (callback che chiamano altri AR)
- Ignorare il problema N+1 nelle relazioni
- Estendere l'Active Record con logica di presentazione (formattazione, serializzazione)
- Utilizzare Active Record quando la logica di business e chiaramente separabile dal database
- Non utilizzare transazioni esplicite per operazioni che coinvolgono piu Active Record

## 9. Esempi

### Buona implementazione — Active Record per Person con logica semplice

```java
// Active Record: dati + persistenza + logica di business semplice
@Entity
@Table(name = "persons")
public class Person {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @NotNull
    @Size(min = 1, max = 100)
    @Column(name = "first_name", nullable = false)
    private String firstName;

    @NotNull
    @Size(min = 1, max = 100)
    @Column(name = "last_name", nullable = false)
    private String lastName;

    @Column
    private LocalDate dateOfBirth;

    @Column
    @Email
    private String email;

    // Costruttori
    public Person() {}

    public Person(String firstName, String lastName) {
        this.firstName = firstName;
        this.lastName = lastName;
    }

    // --- Logica di business semplice (nel dominio) ---

    public String getFullName() {
        return firstName + " " + lastName;
    }

    public int getAge() {
        if (dateOfBirth == null) return 0;
        return Period.between(dateOfBirth, LocalDate.now()).getYears();
    }

    public boolean isAdult() {
        return getAge() >= 18;
    }

    public boolean isEmailValid() {
        return email != null && email.contains("@") && email.contains(".");
    }

    public boolean hasName(String name) {
        return firstName.equalsIgnoreCase(name) || lastName.equalsIgnoreCase(name);
    }

    // --- I metodi CRUD sono forniti dal framework (JPA/Hibernate) ---
    // - entityManager.persist(this) per insert
    // - entityManager.merge(this) per update
    // - entityManager.remove(this) per delete
    // - entityManager.find(Person.class, id) per find by ID

    // Getter e setter necessari per JPA
    public Long getId() { return id; }
    public void setFirstName(String firstName) { this.firstName = firstName; }
    public String getFirstName() { return firstName; }
    public void setLastName(String lastName) { this.lastName = lastName; }
    public String getLastName() { return lastName; }
    public void setDateOfBirth(LocalDate dob) { this.dateOfBirth = dob; }
    public LocalDate getDateOfBirth() { return dateOfBirth; }
    public void setEmail(String email) { this.email = email; }
    public String getEmail() { return email; }
}

// Repository (layer sottile sopra JPA — se serve astrazione)
@Repository
public class PersonRepository {

    @PersistenceContext
    private EntityManager em;

    public Person findById(Long id) {
        return em.find(Person.class, id);
    }

    public List<Person> findAllAdults() {
        return em.createQuery(
            "SELECT p FROM Person p WHERE p.dateOfBirth IS NOT NULL " +
            "AND p.dateOfBirth <= :adultDate", Person.class)
            .setParameter("adultDate", LocalDate.now().minusYears(18))
            .getResultList();
    }

    @Transactional
    public void save(Person person) {
        if (person.getId() == null) {
            em.persist(person);
        } else {
            em.merge(person);
        }
    }

    @Transactional
    public void delete(Person person) {
        em.remove(em.contains(person) ? person : em.merge(person));
    }
}

// Utilizzo
public class PersonController {
    private final PersonRepository repository;

    public void example() {
        // Creazione e salvataggio
        Person person = new Person("John", "Doe");
        person.setDateOfBirth(LocalDate.of(1990, 1, 15));
        person.setEmail("john.doe@example.com");
        repository.save(person);

        // Caricamento e modifica
        Person loaded = repository.findById(person.getId());
        loaded.setEmail("john.new@example.com");
        repository.save(loaded);

        // Business logic
        System.out.println(loaded.getFullName()); // John Doe
        System.out.println(loaded.isAdult()); // true
    }
}
```

### Cattiva implementazione — Active Record con troppa logica e dipendenze

```java
// ERRORE: Active Record che viola SRP — fa troppe cose
@Entity
@Table(name = "orders")
public class Order {

    @Id private Long id;
    private String customerEmail;
    private BigDecimal total;
    private String status;

    // ERRORE: logica di business complessa nell'Active Record
    public void validateAndProcess() {
        // Validazione incrociata
        if (customerEmail == null || !customerEmail.contains("@")) {
            throw new IllegalArgumentException("Invalid email");
        }
        // ERRORE: logica di prezzo nell'oggetto
        if (total.compareTo(BigDecimal.ZERO) <= 0) {
            throw new IllegalArgumentException("Invalid total");
        }
        // ERRORE: dipendenza da servizio esterno
        EmailService emailService = new EmailService(); // Hardcoded!
        emailService.sendOrderConfirmation(customerEmail, id);

        // ERRORE: dipendenza da servizio di pagamento
        PaymentGateway paymentGateway = new PaymentGateway();
        paymentGateway.charge(customerEmail, total);

        // ERRORE: dipendenza da repository
        InventoryService inventoryService = new InventoryService();
        inventoryService.reserveItems(id);

        this.status = "PROCESSED";
    }

    // ERRORE: logica di presentazione nell'Active Record
    public String toHtmlTable() {
        return "<tr><td>" + id + "</td><td>" + total + "</td></tr>";
    }

    // ERRORE: logica di reportistica
    public String toCsvLine() {
        return id + "," + total + "," + status;
    }

    // ERRORE: callback che fanno cose impreviste
    @PrePersist
    public void prePersist() {
        // Side effect inaspettato: logga, invia email, ecc.
        Logger.log("Saving order: " + id);
        AuditTrail.record("ORDER_CREATED", id);
    }

    // Setter/getter...
}
```

## 10. Checklist

- [ ] L'Active Record contiene solo logica di business semplice e direttamente correlata ai suoi dati
- [ ] Le relazioni con altri Active Record sono esplicite e gestite
- [ ] La logica di business complessa e stata estratta in servizi separati
- [ ] Le validazioni sono dichiarative e consistenti
- [ ] I callback sono usati con moderazione e non hanno side effect nascosti
- [ ] La gestione della concorrenza e implementata (optimistic locking)
- [ ] I test coprono sia la logica di business che la persistenza
- [ ] Non ci sono dipendenze a servizi infrastrutturali (email, pagamento, logging) nell'AR
- [ ] Le query N+1 sono identificate e gestite con eager loading controllato
- [ ] La logica di presentazione (HTML, CSV, JSON) non e nell'Active Record
- [ ] L'Active Record non viola SRP in modo eccessivo
- [ ] Si e valutato se un Domain Model + Data Mapper sarebbe piu appropriato

## 11. Collegamenti

- **Row Data Gateway**: come Active Record ma senza logica di business — [row-data-gateway.md](row-data-gateway.md)
- **Domain Model**: alternativa per logica di business complessa con persistenza separata — [domain-model.md](domain-model.md)
- **Data Mapper**: disaccoppia completamente oggetti e database — [data-mapper.md](data-mapper.md)
- **Table Data Gateway**: per accesso ai dati senza istanza per riga — [table-data-gateway.md](table-data-gateway.md)
- **Unit of Work**: coordina il salvataggio di piu Active Record modificati — [unit-of-work.md](unit-of-work.md)
- **Lazy Load**: gestisce il caricamento differito delle relazioni — [lazy-load.md](lazy-load.md)
- **Transaction Script**: alternativa per logica di business semplice — [transaction-script.md](transaction-script.md)
- **Service Layer**: puo orchestrare operazioni che coinvolgono piu Active Record — [service-layer.md](service-layer.md)

## 12. Fonti

- Fowler, Martin. *Patterns of Enterprise Application Architecture*. Addison-Wesley, 2002. Chapter 10: Data Source Architectural Patterns (pp. 160-165). ISBN: 978-0321127426.
- Ruby, Sam et al. *Agile Web Development with Rails 7*. Pragmatic Bookshelf, 2023. (Implementazione di riferimento del pattern Active Record.)
- Gamma, Erich et al. *Design Patterns: Elements of Reusable Object-Oriented Software*. Addison-Wesley, 1994.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | active-record incapsula la logica di persistenza in una classe con responsabilità unica |
| [[data-mapper|Data Mapper]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[identity-map|Identity Map]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[lazy-load|Lazy Load]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[row-data-gateway|Row Data Gateway]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[table-data-gateway|Table Data Gateway]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[domain-model|Domain Model]] | RELATED_TO | Active Record accoppia il modello al database, a differenza di Data Mapper |
| [[data-mapper|Data Mapper]] | ALTERNATIVE_TO | Active Record vs Data Mapper: due approcci opposti alla persistenza |

