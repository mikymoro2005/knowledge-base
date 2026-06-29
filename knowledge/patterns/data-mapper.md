# Data Mapper

## 1. Descrizione

Il **Data Mapper** e un pattern che funge da mediatore tra gli oggetti in memoria e il database. La sua responsabilita e trasferire i dati tra i due mondi, isolandoli l'uno dall'altro. Gli oggetti del dominio non sanno nulla del database (sono "persistence ignorant"), e il database non sa nulla degli oggetti. Il Data Mapper gestisce tutto il mapping, la traduzione e le operazioni di persistenza.

E il pattern fondamentale dietro ORM come Hibernate (Java), Entity Framework (.NET) e Doctrine (PHP). Il Data Mapper gestisce:
- Mapping tra campi dell'oggetto e colonne del database
- Strategie di caricamento delle relazioni (eager, lazy)
- Gestione dell'identita degli oggetti (Identity Map)
- Strategie di ereditarieta (Single Table, Class Table, Concrete Table)
- Caricamento differito (Lazy Load)

A differenza di Active Record, il Data Mapper permette agli oggetti di dominio di essere puri POJO/POCO, completamente disaccoppiati dai dettagli di persistenza.

## 2. Quando usarlo

- Si utilizza un Domain Model ricco con relazioni complesse e comportamento significativo
- Si vuole mantenere il modello di dominio "persistence ignorant" (nessuna dipendenza dal database)
- La struttura del database e diversa dalla struttura a oggetti (impedance mismatch significativo)
- Si lavora con un database legacy o normalizzato che non corrisponde agli oggetti
- Si vuole testare il dominio senza un database (mock del mapper)
- L'applicazione ha requisiti di performance che richiedono controllo preciso sulle query
- Si ha bisogno di funzionalita avanzate: caching, lazy loading, optimistic locking

## 3. Quando NON usarlo

- La logica di business e semplice e la struttura del database corrisponde agli oggetti
- Si preferisce la semplicita di Active Record per domini CRUD
- L'applicazione e piccola e l'introduzione di un ORM completo e eccessiva
- Non c'e un Domain Model complesso da mappare
- Il team non ha familiarita con ORM e mapping complessi
- I requisiti di performance sono estremi e l'overhead dell'ORM e problematico
- Si lavora principalmente con procedure stored e logica nel database

## 4. Vantaggi

- **Separazione delle responsabilita (SRP)**: dominio e persistenza sono completamente separati
- **Persistence Ignorance**: gli oggetti di dominio sono puri POJO, testabili senza infrastruttura
- **Flessibilita di mapping**: possibilita di mappare strutture a oggetti complesse su schemi DB diverso
- **Performance avanzate**: controllo su eager/lazy loading, caching, batch operations
- **Identity Map**: garantisce che ogni riga del DB sia rappresentata da una sola istanza in memoria
- **Transaction management integrato**: Unit of Work integrato in ORM come Hibernate Session
- **Gestione automatica delle relazioni**: mappa automaticamente foreign key, join table, collection

## 5. Svantaggi

- **Complessita elevata**: configurazione e manutenzione del mapping possono essere complesse
- **Curva di apprendimento**: richiede conoscenza approfondita dell'ORM e del mapping
- **Overhead di performance**: l'ORM genera query automatiche che possono essere inefficienti
- **Problemi di N+1**: facile incappare in query N+1 se non si configurano correttamente i fetch
- **Lock-in del framework**: difficile sostituire l'ORM una volta adottato
- **Debugging difficile**: le query generate automaticamente sono difficili da tracciare e ottimizzare
- **Costi di avvio**: richiede configurazione iniziale significativa

## 6. Regole

- Gli oggetti di dominio non devono avere dipendenze dal Data Mapper o dal database
- Il mapping deve essere dichiarato esternamente (XML, annotazioni, codice di mapping)
- L'Identity Map deve essere gestita per evitare duplicati in memoria
- Le transazioni devono essere gestite esplicitamente a livello di servizio
- Il caricamento delle relazioni deve essere configurato per evitare N+1
- Le strategie di ereditarieta devono essere scelte in base al dominio, non alla convenienza
- Il Data Mapper deve gestire il versioning per optimistic locking

## 7. Best Practices

- Preferire **mapping dichiarativo** (annotazioni JPA, XML) per chiarezza e manutenibilita
- Utilizzare **FetchType.LAZY** come default e specificare **JOIN FETCH** nelle query per evitare N+1
- Configurare **batch fetching** per collezioni (`@BatchSize`) per ridurre query
- Implementare **Optimistic Locking** con `@Version` per gestire la concorrenza
- Utilizzare **second-level cache** per dati di riferimento (read-mostly)
- Scrivere **query JPQL/Criteria** tipizzate invece di SQL nativo quando possibile
- Testare le query con un database di test per verificare le performance
- Mantenere il mapping allineato con lo schema del database tramite migration

## 8. Errori comuni

- **N+1 queries**: non configurare correttamente il fetch di relazioni
- **LazyInitializationException**: accedere a relazioni lazy fuori dalla transazione
- **Caricare troppo in una transazione**: causare performance scadenti
- **Non gestire il flush**: modifiche non persistite prima della commit
- **Modificare oggetti detached senza mergiarli correttamente**
- **Ignorare l'Identity Map**: creare duplicati in memoria
- **Sottovalutare il costo delle query generate**: non analizzare le query SQL prodotte
- **Cascade eccessivo**: operazioni a cascata che caricano/salvano troppo

## 9. Esempi

### Buona implementazione — Data Mapper con JPA/Hibernate

```java
// ========================================
// DOMAIN MODEL — Persistence Ignorant
// ========================================

// Value Object
public class Money {
    private final BigDecimal amount;
    private final String currency;

    public Money(BigDecimal amount, String currency) {
        this.amount = amount;
        this.currency = currency;
    }

    public BigDecimal getAmount() { return amount; }
    public String getCurrency() { return currency; }

    public Money add(Money other) {
        if (!this.currency.equals(other.currency))
            throw new IllegalArgumentException("Currency mismatch");
        return new Money(this.amount.add(other.amount), this.currency);
    }
}

// Entity di dominio — puro, senza annotazioni JPA
public class Order {
    private Long orderId;
    private Customer customer;
    private List<OrderLine> lineItems = new ArrayList<>();
    private OrderStatus status;
    private LocalDateTime createdAt;

    public Order(Customer customer) {
        this.customer = customer;
        this.status = OrderStatus.PENDING;
        this.createdAt = LocalDateTime.now();
    }

    public void addLineItem(Product product, int quantity, Money price) {
        this.lineItems.add(new OrderLine(product, quantity, price));
    }

    public Money calculateTotal() {
        return lineItems.stream()
                .map(OrderLine::calculateSubtotal)
                .reduce(new Money(BigDecimal.ZERO, "USD"), Money::add);
    }

    public void submit() {
        if (lineItems.isEmpty()) throw new IllegalStateException("Empty order");
        this.status = OrderStatus.SUBMITTED;
    }

    // Getter per il Data Mapper
    public Long getOrderId() { return orderId; }
    public Customer getCustomer() { return customer; }
    public List<OrderLine> getLineItems() { return lineItems; }
    public OrderStatus getStatus() { return status; }
    public LocalDateTime getCreatedAt() { return createdAt; }
}

// ========================================
// DATA MAPPER — Mapping JPA
// ========================================

// Entity Class con mapping JPA — separato dalla logica di dominio
@Entity
@Table(name = "orders")
@Access(AccessType.FIELD)
public class OrderEntity {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "order_id")
    private Long orderId;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "customer_id", nullable = false)
    private CustomerEntity customer;

    @OneToMany(mappedBy = "order", cascade = CascadeType.ALL, orphanRemoval = true,
               fetch = FetchType.LAZY)
    private List<OrderLineEntity> lineItems = new ArrayList<>();

    @Enumerated(EnumType.STRING)
    @Column(nullable = false)
    private OrderStatus status;

    @Column(name = "created_at", nullable = false)
    private LocalDateTime createdAt;

    @Version
    @Column(nullable = false)
    private long version;

    // Costruttore default per JPA
    protected OrderEntity() {}

    // Factory method per creare dal dominio
    public static OrderEntity fromDomain(Order order) {
        OrderEntity entity = new OrderEntity();
        entity.status = order.getStatus();
        entity.createdAt = order.getCreatedAt();
        if (order.getOrderId() != null) {
            entity.orderId = order.getOrderId();
        }
        return entity;
    }

    // Convert to domain object
    public Order toDomain() {
        Order order = new Order(this.customer.toDomain());
        // ... mapping fields
        return order;
    }

    // Getter/JPA...
}

// Repository — usa il Data Mapper (EntityManager)
@Repository
public class OrderRepository {

    @PersistenceContext
    private EntityManager em;

    public Order findById(Long id) {
        OrderEntity entity = em.find(OrderEntity.class, id);
        return entity != null ? entity.toDomain() : null;
    }

    public List<Order> findByCustomerId(Long customerId) {
        return em.createQuery(
            "SELECT o FROM OrderEntity o JOIN FETCH o.lineItems " +
            "WHERE o.customer.id = :customerId", OrderEntity.class)
            .setParameter("customerId", customerId)
            .getResultList()
            .stream()
            .map(OrderEntity::toDomain)
            .toList();
    }

    @Transactional
    public void save(Order order) {
        OrderEntity entity = OrderEntity.fromDomain(order);
        if (order.getOrderId() == null) {
            em.persist(entity);
        } else {
            em.merge(entity);
        }
    }

    @Transactional
    public void delete(Order order) {
        OrderEntity entity = em.find(OrderEntity.class, order.getOrderId());
        if (entity != null) {
            em.remove(entity);
        }
    }
}
```

### Cattiva implementazione — Data Mapper configurato male (N+1, Lazy load fuori contesto)

```java
// ERRORE: Mapper con problemi di performance e gestione
@Service
public class OrderController {

    @PersistenceContext
    private EntityManager em;

    // ERRORE: N+1 queries — carica ordini e poi per ogni ordine carica linee
    public List<Order> findAllOrdersNPlus1() {
        // Una query per gli ordini
        List<Order> orders = em.createQuery("SELECT o FROM OrderEntity o", Order.class)
                .getResultList();

        // Per ogni ordine, una query per le linee (N query!)
        for (Order o : orders) {
            System.out.println(o.getLineItems().size()); // Lazy load triggers query
        }
        return orders;
    }

    // ERRORE: LazyInitializationException — accesso fuori dalla transazione
    public Order getOrderWithoutTransaction(Long id) {
        OrderEntity entity = em.find(OrderEntity.class, id);
        // ERRORE: la transazione non e attiva qui
        // entity.getLineItems().size(); // LazyInitializationException!
        return entity;
    }

    // ERRORE: Cascade troppo aggressivo
    @OneToMany(cascade = CascadeType.ALL, fetch = FetchType.EAGER)
    // EAGER carica tutto sempre, anche quando non serve
    private List<OrderLineEntity> lineItems;

    // ERRORE: FetchType.EAGER su molteplici associazioni → Cartesian product
    @ManyToMany(fetch = FetchType.EAGER)
    private Set<TagEntity> tags;

    @ManyToMany(fetch = FetchType.EAGER)
    private Set<CategoryEntity> categories;

    // ERRORE: Non gestire il flush esplicito
    @Transactional
    public void saveWithoutFlush(Order order) {
        em.persist(order);
        // READ: order non e ancora nel DB (flush non chiamato)
        // Se un'altra operazione fa una query, Hibernate fa flush automatico
        // Ma se si solleva un'eccezione dopo, tutto e perso
    }
}
```

## 10. Checklist

- [ ] Gli oggetti di dominio sono "persistence ignorant" (nessuna dipendenza da JPA/Hibernate)
- [ ] Il mapping e dichiarato separatamente dal dominio (annotazioni su classi separate o XML)
- [ ] FetchType.LAZY e il default; EAGER e usato solo consapevolmente
- [ ] JOIN FETCH e usato nelle query per evitare N+1
- [ ] L'Identity Map e configurata correttamente
- [ ] Optimistic locking e implementato con @Version
- [ ] Le transazioni sono gestite al livello del servizio, non nel mapper
- [ ] Le query generate sono monitorate e ottimizzate
- [ ] La strategia di ereditarieta e scelta consapevolmente
- [ ] Il cascade e configurato in modo preciso, non genericamente su tutto
- [ ] I test di integrazione verificano le query prodotte
- [ ] Il batch fetching e configurato per collezioni grandi

## 11. Collegamenti

- **Domain Model**: il modello che il Data Mapper persiste — [domain-model.md](domain-model.md)
- **Unit of Work**: integrato nel Data Mapper (Hibernate Session) — [unit-of-work.md](unit-of-work.md)
- **Lazy Load**: implementato dal Data Mapper per il caricamento differito — [lazy-load.md](lazy-load.md)
- **ORM Inheritance**: strategie di ereditarieta gestite dal Data Mapper — [orm-inheritance.md](orm-inheritance.md)
- **Active Record**: alternativa che non separa persistenza e dominio — [active-record.md](active-record.md)
- **Row Data Gateway**: alternativa piu semplice ma meno potente — [row-data-gateway.md](row-data-gateway.md)
- **Table Data Gateway**: alternativa ancora piu semplice — [table-data-gateway.md](table-data-gateway.md)
- **Service Layer**: coordina le operazioni usando Repository basati su Data Mapper — [service-layer.md](service-layer.md)
- **Transaction Script**: alternativa senza Domain Model — [transaction-script.md](transaction-script.md)

## 12. Fonti

- Fowler, Martin. *Patterns of Enterprise Application Architecture*. Addison-Wesley, 2002. Chapter 10: Data Source Architectural Patterns (pp. 165-174). ISBN: 978-0321127426.
- Bauer, Christian & King, Gavin. *Java Persistence with Hibernate*. Manning, 2015. (Implementazione di riferimento del Data Mapper pattern.)
- Gamma, Erich et al. *Design Patterns: Elements of Reusable Object-Oriented Software*. Addison-Wesley, 1994. (Mediator pattern.)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[active-record|Active Record]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | data-mapper incapsula la logica di persistenza in una classe con responsabilità unica |
| [[identity-map|Identity Map]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[lazy-load|Lazy Load]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[row-data-gateway|Row Data Gateway]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[table-data-gateway|Table Data Gateway]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[repository|Repository (DDD)]] | RELATED_TO | Repository usa spesso Data Mapper per mappare oggetti |
| [[active-record|Active Record]] | ALTERNATIVE_TO | Active Record vs Data Mapper: due approcci opposti alla persistenza |

