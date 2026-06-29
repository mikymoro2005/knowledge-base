---
dg-publish: true
graph-id: "database-gateway"
category: "pattern"
tags: [pattern, clean-architecture, domain-driven-design-(evans)]
created: 2026-06-29
---

# Database Gateway

> **Categoria**: pattern
> **Priorità**: HIGH
> **ID Grafo**: `database-gateway`

---

## Descrizione

Il Database Gateway è un'interfaccia polimorfa per tutte le operazioni CRUD, dove i metodi sono nominati per l'intento di business (es. `getLastNamesOfUsersWhoLoggedInAfter(Date)`) anziché per meccanismi di database. L'implementazione risiede nello strato di database ed è *humble* — si limita a eseguire SQL o chiamare l'ORM. Gli interactor (use case) dipendono dall'interfaccia del gateway, non dall'implementazione. Questo consente di testare i use case senza un database reale, utilizzando stub o mock. Il Database Gateway fa parte dello strato Interface Adapters nella Clean Architecture.

## Quando usarlo

- Quando si vuole isolare i use case dai dettagli del database
- Per abilitare test unitari dei use case senza database reale
- In sistemi che potrebbero cambiare tecnologia di persistenza
- Quando più implementazioni dello stesso accesso dati sono necessarie (test, caching, sharding)
- Per rendere il codice SQL/ORM facilmente sostituibile

## Quando NON usarlo

- In applicazioni con un solo use case e un solo database stabile
- Quando la semplicità del progetto non giustifica l'astrazione (CRUD banali)
- In script di migrazione dati monouso
- Quando l'ORM utilizzato fornisce già un'astrazione sufficiente e testabile

## Vantaggi

- I use case rimangono puri e testabili senza infrastruttura
- Le query sono documentate dall'intento di business nei nomi dei metodi
- Cambiare database richiede solo una nuova implementazione del gateway
- Le implementazioni possono essere scambiate (produzione, test, cache)
- Tutto l'SQL è concentrato in un unico strato, facilitando review e ottimizzazione

## Svantaggi

- Aumenta il numero di interfacce nel sistema
- Mappatura tra oggetti di dominio e record di database (spostamento dati)
- Può portare a metodi di query molto specifici e numerosi
- L'overhead di astrazione può essere eccessivo per query semplici

## Regole

1. I metodi del gateway devono avere nomi che esprimano intento di business, non meccanismi SQL
2. L'interfaccia del gateway deve risiedere nello strato dei use case (non in quello del database)
3. I parametri e i valori di ritorno devono essere oggetti di dominio, non record di database
4. L'implementazione del gateway non deve contenere logica di business
5. L'implementazione del gateway è *humble*: solo traduzione da/verso SQL/ORM

## Best Practices

- Progettare l'interfaccia del gateway attorno ai use case, non alle tabelle
- Utilizzare nomi di metodo ricchi di significato: `findActiveSubscribers()` non `selectUsersByStatus(1)`
- Mantenere i metodi del gateway a granularità use-case: un metodo = un'operazione di business
- Iniettare il gateway nel costruttore del use case
- Utilizzare stub per testare i use case senza database

## Errori comuni

- Chiamare i metodi del gateway come operazioni CRUD generiche (`save()`, `findAll()`)
- Far dipendere l'interfaccia del gateway da dettagli del database (SQLException, Connection)
- Esporre oggetti di database (Entity JPA, ResultSet) al di fuori del gateway
- Mettere logica di business nell'implementazione del gateway (JOIN condizionali, filtri)
- Creare un unico gateway gigantesco invece di gateway specializzati per aggregato

## Esempi

### ✅ Buon esempio: Gateway con interfaccia orientata al business

```java
// === Interfaccia Gateway (nello strato use case) ===
public interface OrderGateway {
    List<Order> findPendingOrdersSince(Instant since);
    List<Order> findOrdersByCustomerId(CustomerId customerId);
    Optional<Order> findById(OrderId orderId);
    void save(Order order);
    void updateStatus(OrderId orderId, OrderStatus newStatus);
    long countOrdersShippedToday();
}

// === Use Case che usa il gateway ===
public class ShipPendingOrdersUseCase {
    private final OrderGateway orderGateway;
    private final ShippingService shippingService;

    public ShipPendingOrdersUseCase(OrderGateway orderGateway,
                                     ShippingService shippingService) {
        this.orderGateway = orderGateway;
        this.shippingService = shippingService;
    }

    public ShipmentResult execute() {
        List<Order> pending = orderGateway.findPendingOrdersSince(
            Instant.now().minus(24, ChronoUnit.HOURS)
        );
        int shipped = 0;
        List<String> errors = new ArrayList<>();

        for (Order order : pending) {
            try {
                ShippingLabel label = shippingService.ship(order);
                order.ship(label);
                orderGateway.updateStatus(order.getId(), OrderStatus.SHIPPED);
                shipped++;
            } catch (ShippingException e) {
                errors.add("Ordine " + order.getId() + ": " + e.getMessage());
            }
        }
        return new ShipmentResult(shipped, errors);
    }
}

// === Implementazione Humble (nello strato database) ===
public class JdbcOrderGateway implements OrderGateway {
    private final DataSource dataSource;
    private final OrderMapper orderMapper;

    public JdbcOrderGateway(DataSource dataSource, OrderMapper orderMapper) {
        this.dataSource = dataSource;
        this.orderMapper = orderMapper;
    }

    @Override
    public List<Order> findPendingOrdersSince(Instant since) {
        // Solo SQL — nessuna logica di business
        String sql = "SELECT * FROM orders WHERE status = 'PENDING' AND created_at >= ?";
        try (Connection conn = dataSource.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {
            stmt.setTimestamp(1, Timestamp.from(since));
            try (ResultSet rs = stmt.executeQuery()) {
                List<Order> orders = new ArrayList<>();
                while (rs.next()) {
                    orders.add(orderMapper.toDomain(rs));
                }
                return orders;
            }
        } catch (SQLException e) {
            throw new DatabaseException("Errore query ordini pendenti", e);
        }
    }

    @Override
    public void updateStatus(OrderId orderId, OrderStatus newStatus) {
        String sql = "UPDATE orders SET status = ?, updated_at = ? WHERE id = ?";
        try (Connection conn = dataSource.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {
            stmt.setString(1, newStatus.name());
            stmt.setTimestamp(2, Timestamp.from(Instant.now()));
            stmt.setObject(3, orderId.getValue());
            stmt.executeUpdate();
        } catch (SQLException e) {
            throw new DatabaseException(
                "Errore aggiornamento stato ordine " + orderId, e);
        }
    }

    // Altri metodi...
}

// === Stub per test ===
public class InMemoryOrderGateway implements OrderGateway {
    private final Map<OrderId, Order> store = new HashMap<>();

    @Override
    public List<Order> findPendingOrdersSince(Instant since) {
        return store.values().stream()
            .filter(o -> o.getStatus() == OrderStatus.PENDING)
            .filter(o -> o.getCreatedAt().isAfter(since))
            .toList();
    }

    @Override
    public void updateStatus(OrderId orderId, OrderStatus newStatus) {
        store.computeIfPresent(orderId, (id, order) -> {
            order.ship(new ShippingLabel("test"));
            return order;
        });
    }

    // Altri metodi...
}
```

Spiegazione: L'interfaccia `OrderGateway` esprime intento di business (`findPendingOrdersSince`, `countOrdersShippedToday`). Il use case dipende solo dall'interfaccia. L'implementazione JDBC è *humble* (solo SQL). Lo stub `InMemoryOrderGateway` permette test veloci senza database.

### ❌ Cattivo esempio: Gateway generico con nomi CRUD

```java
// Gateway generico — nomi che riflettono il database, non il business
public interface BadOrderRepository {
    // Nomi CRUD generici — non esprimono intento
    Order save(Order order);
    Optional<Order> findById(String id);
    List<Order> findAll();
    List<Order> findByCriteria(Map<String, Object> criteria);

    // Espone dettagli di implementazione
    void executeNativeQuery(String sql);
    long count(String whereClause);
}

// Uso nel use case — la logica di business si riversa nel chiamante
public class BadShipPendingOrdersService {
    private final BadOrderRepository repo;

    public ShipmentResult execute() {
        // La logica di business "pending orders" è nel chiamante, non nel gateway
        Map<String, Object> criteria = new HashMap<>();
        criteria.put("status", "PENDING");
        criteria.put("createdAt_greaterThan", Instant.now().minus(24, ChronoUnit.HOURS));
        List<Order> orders = repo.findByCriteria(criteria);

        // La responsabilità di filtrare è qui...
        orders = orders.stream()
            .filter(o -> o.getStatus() == OrderStatus.PENDING)
            .filter(o -> !o.isCancelled())
            .toList();

        int shipped = 0;
        for (Order order : orders) {
            repo.save(order); // save generico — nessun updateStatus mirato
        }
        return new ShipmentResult(shipped, List.of());
    }
}
```

Spiegazione: Il gateway generico con `findByCriteria` e `save` costringe il use case a contenere logica di query (filtri, condizioni) e a conoscere la struttura dei dati. I nomi dei metodi non comunicano l'intento di business. Il test richiede configurazioni complesse di criteri invece di un semplice stub.

## Checklist

- [ ] I metodi del gateway hanno nomi che esprimono intento di business
- [ ] L'interfaccia del gateway risiede nello strato dei use case
- [ ] L'implementazione del gateway non contiene logica di business
- [ ] Parametri e valori di ritorno sono oggetti di dominio
- [ ] Esiste un'implementazione in-memory o stub per i test
- [ ] I use case sono testabili senza database reale usando il gateway

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[dependency-inversion-principle|Dependency Inversion Principle]] | IMPLEMENTS | database-gateway separa comportamento testabile da dettagli infrastrutturali, applicando DIP |
| [[humble-object-pattern|Humble Object Pattern]] | RELATED_TO | Database Gateway applica l'Humble Object Pattern al data layer |
| [[humble-object-pattern|Humble Object Pattern]] | fondamento | Il Database Gateway è un'applicazione del pattern Humble Object |
| [[presenter-view|Presenter e View]] | correlazione | Stesso principio applicato al confine UI |
| [[boundary-anatomy|Boundary Anatomy]] | correlazione | I gateway come confini architetturali tra strati |
| [[test-boundary|Test Boundary]] | correlazione | Come testare i usease con mock dei gateway |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 23 | -- | Database Gateway come pattern architetturale |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
