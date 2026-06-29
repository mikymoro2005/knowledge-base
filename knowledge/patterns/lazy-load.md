# Lazy Load

## 1. Descrizione

Il **Lazy Load** e un pattern che ritarda il caricamento di un oggetto fino al momento in cui viene effettivamente richiesto. Invece di caricare tutti i dati necessari quando si carica l'oggetto principale, il Lazy Load carica i dati solo quando vengono acceduti per la prima volta, ottimizzando l'uso della memoria e il tempo di risposta iniziale.

Fowler descrive quattro varianti principali:
1. **Lazy Initialization**: l'oggetto controlla se e stato caricato; se no, lo carica al primo accesso.
2. **Virtual Proxy**: un oggetto sostituto con la stessa interfaccia dell'oggetto reale; al primo accesso a un metodo, carica l'oggetto reale.
3. **Value Holder**: un oggetto incapsula il caricamento; si chiede al Value Holder di restituire il valore, e lui lo carica se necessario.
4. **Ghost**: un oggetto parziale (solo ID) che carica il resto dei dati al primo accesso a un campo non ancora caricato.

Esempio tipico: `Order.getCustomer()` carica il Customer dal database solo quando qualcuno chiama il metodo getter, non quando l'Order viene caricato.

## 2. Quando usarlo

- Si hanno relazioni tra oggetti che non sono sempre necessarie (es. Order.items caricati solo quando serve)
- Si vogliono evitare caricamenti massivi che rallentano l'applicazione
- La memoria e una risorsa limitata e non si possono tenere tutti i dati in memoria
- Si lavora con un Domain Model che ha un grafo di oggetti complesso
- Si usa un ORM (Hibernate, JPA) che implementa nativamente il Lazy Load
- Il costo di una query aggiuntiva e inferiore al costo di caricare sempre tutto

## 3. Quando NON usarlo

- Si sa che i dati collegati saranno sempre necessari (in quel caso, caricamento eager e piu efficiente)
- Il numero di query N+1 diventerebbe inaccettabile (meglio JOIN o batch fetch)
- Si lavora in un contesto senza transazioni (lazy loading richiede una sessione aperta)
- L'oggetto e piccolo e caricarlo tutto non ha un impatto significativo
- Si accede ai dati in un loop che causerebbe molteplici caricamenti lazy
- Il database e remoto e ogni query aggiuntiva ha un costo elevato (meglio caricare tutto in una volta)

## 4. Vantaggi

- **Performance iniziale**: il caricamento iniziale e piu veloce perche carica solo lo stretto necessario
- **Efficienza di memoria**: gli oggetti non necessari non occupano memoria
- **Semplicita di programmazione**: il codice non deve gestire esplicitamente quando caricare
- **Trasparenza**: per il chiamante, il Lazy Load sembra un accesso normale
- **Ottimizzazione automatica**: carica solo quello che serve, quando serve
- **Integrazione ORM**: Hibernate/JPA supportano nativamente Lazy Load con FetchType.LAZY

## 5. Svantaggi

- **N+1 queries**: il problema piu comune — per N oggetti padre, lazy carica N oggetti figli con N query separate
- **LazyInitializationException**: accedere a una relazione lazy fuori dalla sessione Hibernate causa eccezione
- **Complessita**: le varianti (Virtual Proxy, Ghost) possono essere complesse da implementare manualmente
- **Comportamento imprevedibile**: le query lazy possono avvenire in momenti inaspettati
- **Problemi di serializzazione**: gli oggetti proxy non si serializzano facilmente
- **Session required**: richiede una sessione/persistenza contest aperta per funzionare
- **Debugging difficile**: le query generate automaticamente sono meno trasparenti

## 6. Regole

- Usare Lazy Load solo per relazioni che non sono sempre necessarie
- Per relazioni sempre necessarie, usare Eager Load (JOIN FETCH)
- Chiudere la sessione solo dopo che tutti i dati lazy sono stati caricati
- Implementare un meccanismo di fallback per LazyInitializationException
- Preferire batch fetching per collezioni (es. @BatchSize di Hibernate)
- Non fare lazy load in contesti di serializzazione (JSON, XML) senza aver caricato prima i dati
- Documentare le relazioni lazy e le strategie di fetch

## 7. Best Practices

- Configurare **FetchType.LAZY** come default per tutte le relazioni to-many
- Utilizzare **JOIN FETCH** in query esplicite quando si sa che i dati saranno necessari
- Applicare **@BatchSize** per caricare collezioni lazy in batch (N+1 → N/batch+1)
- In Hibernate, usare **Hibernate.initialize(proxy)** per forzare il caricamento esplicitamente
- Preferire **Entity Graphs** di JPA per specificare il fetch plan dinamicamente
- Utilizzare **DTO projections** (SELECT new) per evitare completamente il lazy loading
- Nel pattern **Open Session in View**, chiudere la sessione dopo il rendering della vista
- Utilizzare **second-level cache** per dati lazy letti frequentemente
- Considerare **eager fetch** strategico per relazioni to-one sempre necessarie

## 8. Errori comuni

- **N+1 queries**: caricare N oggetti e poi accedere a una relazione lazy per ognuno
- **LazyInitializationException**: accedere a relazioni lazy fuori dalla transazione/sessione
- **FetchType.EAGER su collezioni**: caricare sempre tutto causa performance scadenti e Cartesian product
- **Serialization problems**: Jackson/Gson che serializzano proxy Hibernate causano eccezioni
- **Sessione troppo lunga**: mantenere la sessione aperta per il lazy loading nella vista
- **Non chiudere le connessioni**: sessioni aperte che non vengono chiuse correttamente
- **Loop di lazy loading**: caricamento lazy che innesca altri caricamenti lazy in cascata
- **Ignorare il problema N+1 perche "tanto e lazy"**: non e una soluzione, e un potenziale problema

## 9. Esempi

### Buona implementazione — Lazy Initialization, Virtual Proxy e strategie di fetch

```java
// ========================================
// 1. LAZY INITIALIZATION — Manuale
// ========================================

public class Order {
    private Long id;
    private Customer customer;   // Puo essere null se non caricato
    private List<OrderItem> items; // Puo essere null se non caricato
    private boolean customerLoaded = false;
    private boolean itemsLoaded = false;

    // Lazy initialization per Customer
    public Customer getCustomer() {
        if (!customerLoaded) {
            loadCustomer();
            customerLoaded = true;
        }
        return customer;
    }

    public List<OrderItem> getItems() {
        if (!itemsLoaded) {
            loadItems();
            itemsLoaded = true;
        }
        return items;
    }

    private void loadCustomer() {
        // Carica dal database solo quando richiesto
        this.customer = DataSource.findCustomerByOrderId(this.id);
    }

    private void loadItems() {
        this.items = DataSource.findOrderItemsByOrderId(this.id);
    }
}

// ========================================
// 2. VIRTUAL PROXY — Proxy trasparente
// ========================================

// Interfaccia dell'oggetto reale
public interface Customer {
    Long getId();
    String getName();
    String getEmail();
    boolean isVip();
}

// Oggetto reale
public class CustomerImpl implements Customer {
    private Long id;
    private String name;
    private String email;
    private boolean vip;
    // getter...
}

// Virtual Proxy — ha la stessa interfaccia
public class CustomerProxy implements Customer {
    private Long id;
    private CustomerImpl realCustomer;

    public CustomerProxy(Long id) {
        this.id = id;
    }

    private CustomerImpl getRealCustomer() {
        if (realCustomer == null) {
            realCustomer = loadFromDatabase(id);
        }
        return realCustomer;
    }

    @Override
    public String getName() {
        return getRealCustomer().getName();
    }

    @Override
    public String getEmail() {
        return getRealCustomer().getEmail();
    }

    @Override
    public boolean isVip() {
        return getRealCustomer().isVip();
    }

    @Override
    public Long getId() {
        return id;
    }

    private CustomerImpl loadFromDatabase(Long id) {
        // Carica dal database...
        return new CustomerImpl(/* ... */);
    }
}

// ========================================
// 3. LAZY LOAD CON JPA/HIBERNATE — Best practice
// ========================================

@Entity
@Table(name = "orders")
@NamedEntityGraph(name = "Order.withCustomerAndItems",
    attributeNodes = {
        @NamedAttributeNode("customer"),
        @NamedAttributeNode("items")
    }
)
public class OrderEntity {

    @Id
    private Long id;

    // LAZY di default per to-one (in Hibernate)
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "customer_id")
    private CustomerEntity customer;

    // LAZY di default per to-many
    @OneToMany(mappedBy = "order", fetch = FetchType.LAZY)
    @BatchSize(size = 10) // Carica in batch di 10
    private List<OrderItemEntity> items;

    // Getter...
}

// Repository con fetch strategies corrette
@Repository
public class OrderRepository {

    @PersistenceContext
    private EntityManager em;

    // JOIN FETCH — carica eager quando serve
    public OrderEntity findByIdWithCustomer(Long id) {
        return em.createQuery(
            "SELECT o FROM OrderEntity o JOIN FETCH o.customer WHERE o.id = :id",
            OrderEntity.class)
            .setParameter("id", id)
            .getSingleResult();
    }

    // Entity Graph — fetch plan dinamico
    public OrderEntity findByIdWithAll(Long id) {
        EntityGraph<?> graph = em.getEntityGraph("Order.withCustomerAndItems");
        Map<String, Object> hints = new HashMap<>();
        hints.put("javax.persistence.fetchgraph", graph);
        return em.find(OrderEntity.class, id, hints);
    }

    // DTO Projection — evita completamente lazy loading
    public OrderDTO findDTOById(Long id) {
        return em.createQuery(
            "SELECT new com.example.OrderDTO(o.id, c.name, o.status) " +
            "FROM OrderEntity o JOIN o.customer c WHERE o.id = :id",
            OrderDTO.class)
            .setParameter("id", id)
            .getSingleResult();
    }

    // Batch fetch implicito con @BatchSize su relazione
    public List<OrderEntity> findAll() {
        return em.createQuery("SELECT o FROM OrderEntity o", OrderEntity.class)
                .getResultList();
        // Quando si accede a o.getItems() per ogni ordine,
        // Hibernate carica items in batch (es. 10 ordini per query)
    }

    // Inizializzazione esplicita
    @Transactional
    public OrderEntity findAndInitializeItems(Long id) {
        OrderEntity order = em.find(OrderEntity.class, id);
        Hibernate.initialize(order.getItems()); // Forza caricamento
        return order;
    }
}
```

### Cattiva implementazione — Lazy Load mal gestito

```java
// ERRORE: Lazy loading causa N+1 e LazyInitializationException

@Entity
@Table(name = "orders")
public class OrderEntity {

    // ERRORE: EAGER su collezioni — pericoloso!
    @OneToMany(mappedBy = "order", fetch = FetchType.EAGER)
    private List<OrderItemEntity> items;

    // ERRORE: EAGER su piu' collezioni — Cartesian product!
    @ManyToMany(fetch = FetchType.EAGER)
    private Set<ProductEntity> products;

    @ManyToMany(fetch = FetchType.EAGER)
    private Set<TagEntity> tags;
}

// ERRORE: N+1 queries non gestito
@Service
public class OrderService {

    @PersistenceContext
    private EntityManager em;

    @Transactional(readOnly = true)
    public List<OrderEntity> findAllOrdersNPlus1() {
        // 1 query
        List<OrderEntity> orders = em.createQuery(
            "SELECT o FROM OrderEntity o", OrderEntity.class)
            .getResultList();

        // ERRORE: N query per items (N+1 totale)
        for (OrderEntity order : orders) {
            // Ogni accesso a items fa una query se e' LAZY
            // Con EAGER, carica tutto in un Cartesian product
            int size = order.getItems().size();
            System.out.println("Order " + order.getId() + " has " + size + " items");
        }
        return orders;
    }

    // ERRORE: LazyInitializationException
    public OrderEntity getOrderWithoutTransaction(Long id) {
        // ERRORE: senza @Transactional, la sessione si chiude dopo la query
        OrderEntity order = em.find(OrderEntity.class, id);

        // ERRORE: items e' LAZY — la sessione e' chiusa!
        // order.getItems().size(); // LazyInitializationException!

        return order;
    }

    // ERRORE: Serializzazione di proxy
    public String getOrderJson(Long id) {
        OrderEntity order = em.find(OrderEntity.class, id);
        // ERRORE: Jackson prova a serializzare customer (proxy Lazy)
        // Se la sessione e' chiusa → eccezione
        // Se la sessione e' aperta → carica tutto il grafo!
        return objectMapper.writeValueAsString(order);
    }
}
```

## 10. Checklist

- [ ] Le relazioni non sempre necessarie usano FetchType.LAZY
- [ ] Le relazioni sempre necessarie usano JOIN FETCH esplicito
- [ ] Non ci sono N+1 queries note nel codice di produzione
- [ ] Il batch fetching (@BatchSize) e configurato per collezioni lazy
- [ ] Non ci sono LazyInitializationException nei log (o sono gestite)
- [ ] Le Entity Graph o DTO projections sono usate per fetch plan specifici
- [ ] La serializzazione (JSON/XML) gestisce correttamente i proxy Hibernate
- [ ] La sessione Hibernate e gestita con scope appropriato (non troppo corto, non troppo lungo)
- [ ] Il pattern Open Session in View e usato consapevolmente con i suoi pro/contro
- [ ] I test verificano gli scenari di caricamento lazy
- [ ] Le eccezioni di lazy loading hanno fallback o messaggi chiari
- [ ] Si e valutato se una strategia di fetch alternativa (eager, DTO) e piu appropriata

## 11. Collegamenti

- **Data Mapper**: implementa il Lazy Load per le relazioni del Domain Model — [data-mapper.md](data-mapper.md)
- **Unit of Work**: gestisce il contesto di persistenza necessario per il Lazy Load — [unit-of-work.md](unit-of-work.md)
- **Domain Model**: beneficia del Lazy Load per navigare il grafo di oggetti — [domain-model.md](domain-model.md)
- **Service Layer**: gestisce la transazione che mantiene aperta la sessione per il Lazy Load — [service-layer.md](service-layer.md)
- **ORM Inheritance**: le strategie di ereditarieta interagiscono con il Lazy Load — [orm-inheritance.md](orm-inheritance.md)
- **Active Record**: implementazioni Active Record hanno Lazy Load integrato — [active-record.md](active-record.md)
- **Row Data Gateway**: richiede caricamento esplicito delle relazioni — [row-data-gateway.md](row-data-gateway.md)

## 12. Fonti

- Fowler, Martin. *Patterns of Enterprise Application Architecture*. Addison-Wesley, 2002. Chapter 11: Object-Relational Behavioral Patterns (pp. 200-214). ISBN: 978-0321127426.
- Bauer, Christian & King, Gavin. *Java Persistence with Hibernate*. Manning, 2015. (Capitolo sul fetching strategies e proxy patterns.)
- Gamma, Erich et al. *Design Patterns: Elements of Reusable Object-Oriented Software*. Addison-Wesley, 1994. (Proxy pattern, base del Virtual Proxy.)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[active-record|Active Record]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[data-mapper|Data Mapper]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[identity-map|Identity Map]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | lazy-load incapsula la logica di persistenza in una classe con responsabilità unica |
| [[row-data-gateway|Row Data Gateway]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[table-data-gateway|Table Data Gateway]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |

