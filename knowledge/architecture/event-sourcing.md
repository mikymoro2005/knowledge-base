---
dg-publish: true
graph-id: "event-sourcing"
category: "pattern"
tags: [pattern, clean-architecture]
created: 2026-06-29
---

# Event Sourcing

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `event-sourcing`

---

## Descrizione

L'Event Sourcing è un pattern architetturale che memorizza le transazioni (eventi), non lo stato corrente. Lo stato viene calcolato riproducendo tutte le transazioni dall'inizio del tempo. Questo permette la completa immutabilità — non c'è stato da mutare, solo eventi da appendere. Elimina i problemi di aggiornamento concorrente. Utilizza snapshot per motivi di performance (ricalcolo dello stato ogni mezzanotte). Le applicazioni diventano CR (Create, Retrieve) invece di CRUD (Create, Read, Update, Delete). Lo stesso principio dei sistemi di controllo versione del codice sorgente. Richiede molto storage, ma lo storage moderno è economico.

## Quando usarlo

- Quando si necessita di un audit trail completo di tutte le modifiche al sistema
- In domini dove la conformità normativa richiede tracciabilità di ogni cambiamento
- Quando si vogliono eliminare i problemi di concorrenza (nessun aggiornamento concorrente)
- Per sistemi che beneficiano della riproduzione dello stato passato (analytics, debug)
- In architetture event-driven che già producono eventi di dominio

## Quando NON usarlo

- Quando il volume di eventi è enorme e la proiezione dello stato è costosa (miliardi di eventi/giorno)
- In sistemi CRUD semplici senza requisiti di audit (blog CMS, landing page)
- Quando i requisiti di storage sono critici e non c'è budget per storage addizionale
- In sistemi dove lo stato deve essere fortemente consistente in tempo reale (senza tolleranza al ritardo di replay)
- Quando il team non ha familiarità con il pattern e non c'è tempo per l'apprendimento

## Vantaggi

- Audit trail completo e immutabile: ogni cambiamento è tracciato
- Nessun problema di aggiornamento concorrente: solo append di eventi
- Possibilità di ricostruire lo stato a qualsiasi punto nel tempo
- Time travel debugging: riprodurre bug ri-eseguendo gli eventi
- I dati di analytics e reportistica sono naturalmente disponibili
- Allineamento con architetture event-driven e CQRS

## Svantaggi

- Complessità concettuale e implementativa maggiore del CRUD tradizionale
- Gestione degli snapshot e del replay degli eventi
- Storage richiesto significativamente maggiore (ogni evento è permanente)
- Evoluzione dello schema degli eventi nel tempo (versioning)
- Query complesse richiedono proiezioni dedicate (spesso CQRS)
- Consistenza eventuale nella maggior parte delle implementazioni

## Regole

1. Gli eventi sono immutabili: una volta scritti, non possono essere modificati
2. Lo stato corrente è sempre derivato dal replay degli eventi
3. Gli eventi devono avere un nome che rappresenti un'azione passata (es. `OrderPlaced`, `PaymentReceived`)
4. Gli snapshot esistono solo per ottimizzazione delle performance, non sostituiscono gli eventi
5. L'evoluzione degli eventi deve essere gestita con versioning (upcast o migration)
6. Le applicazioni diventano CR (Create, Retrieve), non CRUD

## Best Practices

- Utilizzare un event store dedicato (EventStoreDB, o implementazione su database relazionale con log)
- Versionare ogni tipo di evento (es. `OrderPlacedV1`, `OrderPlacedV2`)
- Scattare snapshot periodicamente (es. ogni 1000 eventi o ogni 24 ore)
- Separare il modello di scrittura (eventi) dal modello di lettura (proiezioni)
- Testare il replay degli eventi per garantire che lo stato sia sempre ricostruibile
- Utilizzare UUID per ID evento per evitare conflitti

## Errori comuni

- Modificare eventi passati invece di crearne di nuovi (compensazione)
- Non versionare gli eventi e poi dover migrare tutto
- Trascurare la gestione degli snapshot fino a quando il replay diventa troppo lento
- Usare Event Sourcing senza CQRS e finire con query lente e complesse
- Dimenticare che gli eventi sono contratti pubblici: cambiarli rompe i consumer
- Non prevedere eventi di correzione/compensazione (`OrderCorrected` invece di modificare `OrderPlaced`)

## Esempi

### ✅ Buon esempio: Gestione ordini con Event Sourcing

```java
// === Eventi immutabili ===
public interface DomainEvent {
    Instant occurredAt();
    UUID eventId();
}

public record OrderPlaced(
    UUID eventId,
    UUID orderId,
    UUID customerId,
    List<OrderItem> items,
    Money total,
    Instant occurredAt
) implements DomainEvent {}

public record OrderShipped(
    UUID eventId,
    UUID orderId,
    String trackingNumber,
    Instant occurredAt
) implements DomainEvent {}

public record PaymentReceived(
    UUID eventId,
    UUID orderId,
    Money amount,
    String transactionId,
    Instant occurredAt
) implements DomainEvent {}

// === Aggregate che produce e consuma eventi ===
public class Order {
    private OrderState state;

    private Order() {}

    public static Order create(UUID customerId, List<OrderItem> items) {
        Order order = new Order();
        UUID orderId = UUID.randomUUID();
        order.apply(new OrderPlaced(
            UUID.randomUUID(), orderId, customerId, items,
            items.stream().map(OrderItem::price).reduce(Money::add).orElse(Money.zero()),
            Instant.now()
        ));
        return order;
    }

    public void ship(String trackingNumber) {
        if (state != OrderState.PLACED) {
            throw new IllegalStateException(
                "Ordine " + state + ": non si può spedire");
        }
        apply(new OrderShipped(
            UUID.randomUUID(), this.orderId, trackingNumber, Instant.now()
        ));
    }

    public void pay(Money amount, String transactionId) {
        apply(new PaymentReceived(
            UUID.randomUUID(), this.orderId, amount, transactionId, Instant.now()
        ));
    }

    // Ricostruzione dello stato dal replay degli eventi
    public void apply(DomainEvent event) {
        switch (event) {
            case OrderPlaced e -> {
                this.orderId = e.orderId();
                this.state = OrderState.PLACED;
                this.items = e.items();
                this.total = e.total();
            }
            case OrderShipped e -> {
                this.state = OrderState.SHIPPED;
                this.trackingNumber = e.trackingNumber();
            }
            case PaymentReceived e -> {
                this.paidAmount = this.paidAmount.add(e.amount());
                if (this.paidAmount.compareTo(this.total) >= 0) {
                    this.state = OrderState.PAID;
                }
            }
            default -> {}
        }
    }

    public static Order replay(List<DomainEvent> events) {
        Order order = new Order();
        events.forEach(order::apply);
        return order;
    }

    // === Proiezione per query (CQRS) ===
    public OrderSummary toSummary() {
        return new OrderSummary(
            orderId, customerId, state, total,
            trackingNumber, paidAmount
        );
    }
}

// === Event Store ===
public class EventStore {
    private final Map<UUID, List<DomainEvent>> store = new ConcurrentHashMap<>();
    private final Map<UUID, List<DomainEvent>> snapshotCache = new ConcurrentHashMap<>();

    public void append(UUID aggregateId, List<DomainEvent> events) {
        store.merge(aggregateId, events, (old, neu) -> {
            List<DomainEvent> merged = new ArrayList<>(old);
            merged.addAll(neu);
            return merged;
        });
    }

    public List<DomainEvent> readEvents(UUID aggregateId) {
        return store.getOrDefault(aggregateId, List.of());
    }

    public void saveSnapshot(UUID aggregateId) {
        List<DomainEvent> events = readEvents(aggregateId);
        snapshotCache.put(aggregateId, new ArrayList<>(events));
    }

    public Order loadOrder(UUID orderId) {
        List<DomainEvent> events = readEvents(orderId);
        return Order.replay(events);
    }
}

// === Use Case ===
public class PlaceOrderUseCase {
    private final EventStore eventStore;

    public PlaceOrderUseCase(EventStore eventStore) {
        this.eventStore = eventStore;
    }

    public UUID execute(UUID customerId, List<OrderItem> items) {
        Order order = Order.create(customerId, items);
        // Salva solo l'evento — nessun UPDATE
        eventStore.append(order.getOrderId(), order.getUncommittedEvents());
        order.clearUncommittedEvents();
        return order.getOrderId();
    }
}
```

Spiegazione: Ogni cambiamento allo stato dell'`Order` è rappresentato da un evento immutabile. L'`EventStore` memorizza solo eventi (append-only). Lo stato corrente dell'ordine è ricostruito riproducendo tutti gli eventi con `Order.replay()`. Le proiezioni (come `OrderSummary`) forniscono viste ottimizzate per le query.

### ❌ Cattivo esempio: CRUD tradizionale senza tracciabilità

```java
// === CRUD tradizionale — lo stato corrente sovrascrive il passato ===
@Entity
@Table(name = "orders")
public class OrderEntity {
    @Id
    private UUID id;
    private UUID customerId;
    private String status;          // "PLACED" -> "SHIPPED" -> "PAID"
    private BigDecimal total;
    private String trackingNumber;

    // Si aggiorna sovrascrivendo — si perde la storia
    public void setStatus(String status) {
        this.status = status;
    }
}

// === Service CRUD ===
@Service
public class OrderService {
    @Autowired
    private OrderRepository repository;

    @Transactional
    public void shipOrder(UUID orderId, String trackingNumber) {
        // Sovrascrive lo stato — non c'è audit trail
        OrderEntity entity = repository.findById(orderId)
            .orElseThrow(() -> new OrderNotFoundException(orderId));
        entity.setStatus("SHIPPED");
        entity.setTrackingNumber(trackingNumber);
        repository.save(entity);
        // Lo stato precedente ("PLACED") è perso per sempre
    }
}

// === Problemi ===
// 1) Sovrascrive lo stato: non si può sapere quando l'ordine è stato creato/spedito
// 2) Aggiornamento concorrente: due richieste simultanee possono sovrascriversi
// 3) Nessun audit trail: non si può ricostruire la cronologia
// 4) Non si può riprodurre uno stato passato per debugging
// 5) Violazione dei principi di immutabilità
```

Spiegazione: L'approccio CRUD tradizionale sovrascrive lo stato corrente. La storia dell'ordine (quando è stato creato, quando è cambiato stato) è persa. In caso di bug, non è possibile riprodurre lo stato al momento dell'errore. L'aggiornamento concorrente è possibile.

## Checklist

- [ ] Gli eventi sono immutabili e versionati
- [ ] Lo stato è sempre derivato dal replay degli eventi
- [ ] Esiste una strategia di snapshot per le performance
- [ ] L'evoluzione degli eventi è gestita con versioning
- [ ] Il modello di scrittura è separato dal modello di lettura
- [ ] Il replay degli eventi è testato
- [ ] Esistono eventi di compensazione per correzioni

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | event-sourcing separa nettamente read e write / eventi / transazioni distribuite |
| [[microservice-architecture|Microservice Architecture]] | RELATED_TO | event-sourcing è un pattern comune nelle architetture a microservizi |
| [[saga-pattern|Saga Pattern]] | RELATED_TO | Saga può usare eventi per coordinare transazioni distribuite |
| [[boundary-anatomy|Boundary Anatomy]] | correlazione | Confini architetturali in sistemi event-driven |
| [[test-boundary|Test Boundary]] | correlazione | Testare sistemi event-sourcing con replay di eventi |
| [[partial-boundaries|Partial Boundaries]] | correlazione | Confini parziali in architetture event-sourcing |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 6 | -- | Introduzione all'Event Sourcing e suoi benefici architetturali |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
