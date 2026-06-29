# Unit of Work

## 1. Descrizione

L'**Unit of Work** mantiene una lista di oggetti modificati durante una transazione di business e coordina la scrittura di queste modifiche in un'unica operazione atomica. Tiene traccia di tutto cio che si fa durante una transazione di business che puo influenzare il database. Alla fine della transazione, l'Unit of Work determina cosa e cambiato e persiste tutte le modifiche in un unico commit.

Mantiene quattro insiemi di oggetti:
- **New**: oggetti creati e che devono essere inseriti nel database
- **Dirty**: oggetti caricati che sono stati modificati e devono essere aggiornati
- **Removed**: oggetti che devono essere cancellati
- **Clean**: oggetti caricati che non sono stati modificati

Esempi concreti: Hibernate Session, Entity Framework DbContext, ActiveRecord save/rollback.

## 2. Quando usarlo

- Si hanno operazioni di business che modificano piu oggetti e devono essere atomiche
- Si vuole evitare di fare update/cancellazioni individuali al database per ogni modifica
- Si usa un Domain Model con Data Mapper (Hibernate/JPA include gia l'Unit of Work)
- Si vogliono minimizzare i round trip al database raggruppando le operazioni
- Si ha bisogno di un pattern per gestire la concorrenza e l'atomicita
- Si lavora con piu tabelle/record che devono essere coerenti dopo il commit

## 3. Quando NON usarlo

- Le operazioni sono semplici e coinvolgono un singolo oggetto/record
- Si usa un Transaction Script con accesso diretto a JDBC, dove le transazioni sono gestite manualmente
- L'applicazione non ha bisogno di tracking automatico delle modifiche
- La performance e critica e il tracking degli oggetti introduce overhead inaccettabile
- Si lavora principalmente in lettura con poche scritture
- Non c'e un contesto transazionale ben definito (es. applicazioni stateless pure)

## 4. Vantaggi

- **Atomicita**: tutte le modifiche sono committate o rollbackate insieme
- **Performance ridotta**: minimizza le scritture al database (flusso unico alla fine)
- **Coerenza**: garantisce che le modifiche siano coerenti tra loro
- **Tracking automatico**: rileva automaticamente quali oggetti sono stati modificati
- **Semplificazione del codice**: gli sviluppatori non devono chiamare save() esplicitamente per ogni oggetto
- **Isolamento**: fornisce un confine transazionale chiaro
- **Ordinamento automatico**: gestisce l'ordine delle operazioni per rispettare i vincoli del DB

## 5. Svantaggi

- **Complessita**: aggiunge un layer di infrastruttura che deve essere configurato e gestito
- **Consumo di memoria**: deve mantenere copie degli oggetti originali per il rilevamento delle modifiche
- **Overhead di tracking**: il meccanismo di rilevamento delle modifiche ha un costo
- **Problemi di flush**: flush non intenzionale puo causare modifiche premature
- **Difficolta di debug**: modifiche fatte in transazioni lunghe possono essere difficili da tracciare
- **Rischio di transazioni lunghe**: mantenere un Unit of Work aperto per troppo tempo puo causare lock e concorrenza
- **Scope confusion**: determinare quando iniziare e terminare un Unit of Work puo essere difficile

## 6. Regole

- L'Unit of Work deve iniziare e terminare in corrispondenza di un confine transazionale del servizio
- Tutte le modifiche devono essere rilevate e registrate prima del commit
- Il commit deve essere atomico: o tutte le modifiche persistono o nessuna
- Il rollback deve ripristinare lo stato originale degli oggetti
- L'Unit of Work non deve essere condiviso tra richieste diverse
- Il flush deve essere esplicito o controllato, non automatico in momenti imprevisti

## 7. Best Practices

- Utilizzare **Unit of Work per request**: creare un UoW all'inizio di ogni richiesta e chiuderla alla fine
- Separare la **registrazione delle modifiche** dal **commit**: registrare durante l'elaborazione, committare alla fine
- Utilizzare il pattern **Open Session in View** con cautela (puo causare lazy loading fuori contesto)
- Preferire **flush esplicito** a quello automatico per avere controllo sulle performance
- Implementare **optimistic locking** per gestire la concorrenza tra transazioni
- Non mescolare piu Unit of Work nella stessa transazione
- Testare gli scenari di rollback e le condizione di errore

## 8. Errori comuni

- **Session in the view**: mantenere l'Unit of Work aperto nel layer di presentazione
- **Transazioni troppo lunghe**: UoW che rimane aperto per interazioni utente (concorrenza, lock)
- **Flush automatico inaspettato**: Hibernate fa flush prima di ogni query, causando modifiche premature
- **Modifiche perse**: non registrare correttamente gli oggetti modificati
- **Non gestire le eccezioni**: non fare rollback quando una operazione fallisce
- **Mischiare UoW**: usare piu istanze di EntityManager/HibernateSession nella stessa transazione
- **Dimenticare di flush**: modifiche non ancora sincronizzate quando servono
- **Caricare troppi oggetti nella stessa UoW**: consumare troppa memoria

## 9. Esempi

### Buona implementazione — Unit of Work manuale e con Hibernate

```java
// ========================================
// UNIT OF WORK — Implementazione manuale
// ========================================

public class UnitOfWork {

    private final Connection connection;
    private final Set<DomainObject> newObjects = new HashSet<>();
    private final Set<DomainObject> dirtyObjects = new HashSet<>();
    private final Set<DomainObject> removedObjects = new HashSet<>();

    public UnitOfWork(Connection connection) {
        this.connection = connection;
    }

    public void registerNew(DomainObject obj) {
        if (obj.getId() != null) {
            throw new IllegalArgumentException("Object already has an ID: " + obj);
        }
        newObjects.add(obj);
    }

    public void registerDirty(DomainObject obj) {
        if (!newObjects.contains(obj) && !removedObjects.contains(obj)) {
            dirtyObjects.add(obj);
        }
    }

    public void registerRemoved(DomainObject obj) {
        newObjects.remove(obj);
        dirtyObjects.remove(obj);
        removedObjects.add(obj);
    }

    public void commit() {
        try {
            connection.setAutoCommit(false);

            // 1. Inserisci nuovi oggetti
            for (DomainObject obj : newObjects) {
                insert(obj);
            }

            // 2. Aggiorna oggetti modificati
            for (DomainObject obj : dirtyObjects) {
                update(obj);
            }

            // 3. Cancella oggetti rimossi
            for (DomainObject obj : removedObjects) {
                delete(obj);
            }

            connection.commit();
            clear();

        } catch (SQLException e) {
            try {
                connection.rollback();
            } catch (SQLException ex) {
                throw new RuntimeException("Rollback failed", ex);
            }
            throw new RuntimeException("Commit failed", e);
        }
    }

    public void rollback() {
        try {
            connection.rollback();
        } catch (SQLException e) {
            throw new RuntimeException("Rollback failed", e);
        } finally {
            clear();
        }
    }

    private void clear() {
        newObjects.clear();
        dirtyObjects.clear();
        removedObjects.clear();
    }

    private void insert(DomainObject obj) { /* SQL insert */ }
    private void update(DomainObject obj) { /* SQL update */ }
    private void delete(DomainObject obj) { /* SQL delete */ }
}

// ========================================
// UNIT OF WORK — Con Hibernate (integrato in Session)
// ========================================

@Service
public class OrderProcessingService {

    @PersistenceContext
    private EntityManager em; // Hibernate Session = Unit of Work

    @Transactional
    public void processOrder(Long orderId, Long customerId, List<OrderItemRequest> items) {
        // L'EntityManager e' l'Unit of Work — traccia automaticamente le modifiche

        // 1. Carica entita (entrano nello stato "managed")
        OrderEntity order = em.find(OrderEntity.class, orderId);
        CustomerEntity customer = em.find(CustomerEntity.class, customerId);

        // 2. Modifica oggetti (Hibernate li segna come dirty automaticamente)
        order.setCustomer(customer);
        order.setStatus(OrderStatus.PROCESSING);
        order.setProcessedAt(LocalDateTime.now());

        // 3. Aggiunge nuovi oggetti (new → managed dopo persist)
        for (OrderItemRequest item : items) {
            ProductEntity product = em.find(ProductEntity.class, item.getProductId());
            OrderItemEntity orderItem = new OrderItemEntity();
            orderItem.setOrder(order);
            orderItem.setProduct(product);
            orderItem.setQuantity(item.getQuantity());
            em.persist(orderItem); // Registrato come NEW nell'UoW
            order.getItems().add(orderItem);
        }

        // 4. Rimuovi oggetti esistenti
        OrderItemEntity oldItem = em.find(OrderItemEntity.class, items.get(0).getOldItemId());
        if (oldItem != null) {
            em.remove(oldItem); // Registrato come REMOVED nell'UoW
        }

        // 5. Al @Transactional, Spring fa em.flush() + commit automaticamente
        // Se qualcosa fallisce, tutto viene rollbackato
    }

    // Esempio di flush esplicito
    @Transactional
    public void processWithExplicitFlush(Long orderId) {
        OrderEntity order = em.find(OrderEntity.class, orderId);

        order.setStatus(OrderStatus.VERIFIED);

        // Flush esplicito: sincronizza subito con DB senza chiudere la transazione
        em.flush();

        // Dopo il flush, le modifiche sono state scritte ma la transazione e' ancora aperta
        // Utile per ottenere ID generati o per query che devono vedere le modifiche

        // Altre operazioni...
        AuditLog log = new AuditLog("Order verified: " + orderId);
        em.persist(log);

        // Commit automatico al termine del @Transactional
    }
}
```

### Cattiva implementazione — Unit of Work mal gestito

```java
// ERRORE: Gestione impropria dell'Unit of Work
@Service
public class OrderService {

    @PersistenceContext
    private EntityManager em;

    // ERRORE: Transazione troppo lunga
    public void processOrderWithUserInteraction(Long orderId) {
        OrderEntity order = em.find(OrderEntity.class, orderId);

        // ERRORE: la transazione rimane aperta mentre si aspetta l'utente
        // Questo blocca righe del database e causa problemi di concorrenza
        boolean approved = awaitUserApproval(order); // LUNGA ATTESA!

        if (approved) {
            order.setStatus(OrderStatus.APPROVED);
        }
        // Commit dopo minuti di attesa — lock tenuti per tutto il tempo
    }

    // ERRORE: Non gestire eccezioni — modifiche parziali senza rollback
    @Transactional
    public void processPartialFailure(Long orderId) {
        OrderEntity order = em.find(OrderEntity.class, orderId);
        order.setStatus(OrderStatus.PROCESSING);
        // Altre modifiche...
        em.persist(new AuditLog("Processing"));

        // Se qui solleva eccezione, tutto e' rollbackato (OK con @Transactional)
        // Ma se non c'e' @Transactional, le modifiche rimangono pending
    }

    // ERRORE: Session in View — UoW aperto nel layer di presentazione
    public List<OrderDTO> getOrdersWithDetails() {
        List<OrderEntity> orders = em.createQuery("SELECT o FROM OrderEntity o", OrderEntity.class)
                .getResultList();

        // ERRORE: la sessione e' ancora aperta nella vista?
        // Le viste JSP/Thymeleaf accedono a relazioni lazy
        // causando LazyInitializationException se la sessione e' chiusa

        return orders.stream()
                .map(this::toDTO)
                .toList();
    }

    // ERRORE: Flush automatico che causa problemi
    @Transactional
    public void problematicFlush(Long orderId) {
        OrderEntity order = em.find(OrderEntity.class, orderId);
        order.setStatus(OrderStatus.PENDING);

        // ERRORE: Flush automatico inaspettato
        // Hibernate fa flush prima di ogni query per avere dati consistenti
        // Questo salva lo status PENDING prima che l'utente confermi

        // Una query che fa flush:
        List<OrderEntity> pending = em.createQuery(
            "SELECT o FROM OrderEntity o WHERE o.status = 'PENDING'", OrderEntity.class)
            .getResultList();
        // L'ordine sopra ora appare come PENDING!

        // Questo causa problemi perche' lo status non doveva ancora essere persistito
    }

    private boolean awaitUserApproval(OrderEntity order) {
        // Simula attesa utente
        return true;
    }
}
```

## 10. Checklist

- [ ] L'Unit of Work e creato all'inizio della richiesta e chiuso alla fine
- [ ] Le modifiche sono tutte committate o rollbackate atomicamente
- [ ] Il flush e controllato esplicitamente (non ci sono flush automatici inaspettati)
- [ ] Non ci sono transazioni aperte durante attesa utente o operazioni I/O lente
- [ ] Le eccezioni causano rollback completo delle modifiche
- [ ] L'Unit of Work non e condiviso tra richieste o thread diversi
- [ ] Il rilevamento delle modifiche funziona correttamente (new, dirty, removed)
- [ ] Le entita caricate nell'UoW sono gestite correttamente (managed/detached)
- [ ] L'optimistic locking e implementato per gestire conflitti di concorrenza
- [ ] I test verificano scenari di commit e rollback
- [ ] Non ci sono LazyInitializationException (accesso a relazioni lazy fuori contesto)
- [ ] Il numero di oggetti caricati nell'UoW e monitorato per evitare problemi di memoria

## 11. Collegamenti

- **Data Mapper**: spesso integrato con l'Unit of Work (Hibernate Session) — [data-mapper.md](data-mapper.md)
- **Domain Model**: gli oggetti tracciati dall'Unit of Work — [domain-model.md](domain-model.md)
- **Service Layer**: gestisce i confini transazionali che delimitano l'UoW — [service-layer.md](service-layer.md)
- **Active Record**: alcuni framework Active Record includono UoW implicito — [active-record.md](active-record.md)
- **Transaction Script**: gestione manuale delle transazioni alternativa all'UoW — [transaction-script.md](transaction-script.md)
- **Lazy Load**: il caricamento differito delle relazioni e gestito dall'UoW — [lazy-load.md](lazy-load.md)
- **Identity Map**: pattern correlato che garantisce una sola istanza per riga nell'UoW — [lazy-load.md](lazy-load.md)
- **Row Data Gateway / Table Data Gateway**: alternativi per gestione manuale di transazioni — [row-data-gateway.md](row-data-gateway.md), [table-data-gateway.md](table-data-gateway.md)

## 12. Fonti

- Fowler, Martin. *Patterns of Enterprise Application Architecture*. Addison-Wesley, 2002. Chapter 11: Object-Relational Behavioral Patterns (pp. 184-191). ISBN: 978-0321127426.
- Bauer, Christian & King, Gavin. *Java Persistence with Hibernate*. Manning, 2015. (Capitolo sull'EntityManager e Session come Unit of Work.)
- Gamma, Erich et al. *Design Patterns: Elements of Reusable Object-Oriented Software*. Addison-Wesley, 1994.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[dependency-inversion-principle|Dependency Inversion Principle]] | IMPLEMENTS | unit-of-work inietta dipendenze come astrazioni, invertendo il flusso di controllo |
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | unit-of-work separa la configurazione delle dipendenze / logica applicativa / coordinamento transazionale |
| [[repository|Repository (DDD)]] | RELATED_TO | Unit of Work coordina le operazioni su più Repository |

