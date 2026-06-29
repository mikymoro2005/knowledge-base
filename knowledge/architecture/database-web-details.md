---
---

# Database and Web Are Details

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `database-web-details`

---

## Descrizione

The database is merely a mechanism for storing data — business rules should not know about it, and data models that reflect database schemas are an architectural error. Similarly, the Web is just an I/O device — a delivery mechanism, not an architecture. Both the database and the web are details that must be kept behind architectural boundaries, decoupled from business rules. Marketing geniuses change UIs frequently; the business rules must be protected from that volatility.

## Quando usarlo

- When designing any application with business logic that should outlast UI and storage decisions
- When the same business logic needs to support multiple UIs (web, mobile, desktop, CLI)
- When the database technology might change over the life of the application
- When the UI design is expected to change frequently (which it always is)
- When separating concerns between business logic, presentation, and data storage

## Quando NON usarlo

- For applications where the database IS the business (e.g., reporting tools, data warehouses)
- For simple database-backed websites where the UI is trivially coupled to the data
- When the application has no meaningful business logic beyond CRUD
- When the team has explicitly decided that the framework's tight coupling is acceptable for the project's scope
- For prototypes that will be discarded

## Vantaggi

- Business logic is completely independent of storage technology — swap Oracle for MongoDB without touching business code
- Business logic is completely independent of delivery mechanism — add a mobile API or CLI without changing use cases
- Testing business rules does not require a database or web server
- UI and database schema can evolve independently of business rules
- Different teams can work on UI, business logic, and persistence independently
- The architecture survives major technology changes (MySQL to PostgreSQL to cloud DB)

## Svantaggi

- Requires explicit mapping between domain objects and database/presentation objects (more code)
- ORM lazy loading and proxy magic is lost when domain entities are separated from persistence entities
- Some framework conveniences (e.g., Spring Data REST exposing repositories automatically) are sacrificed
- The team must maintain separate domain models, persistence models, and presentation models
- Can feel like extra work if the database schema and domain model happen to be very similar

## Regole

1. The database is just a mechanism for storing data — business rules must not know about it
2. The Web is an I/O device — a delivery mechanism, not an architecture
3. Business rules must not know about database schema, queries, or storage technology
4. Business rules must not know about HTTP, HTML, REST, or any web technology
5. Data models that look like database schemas (normalized, foreign keys, cascade rules) used in business logic are an architectural error
6. The UI can change (and WILL change) — business rules must be protected from that

## Best Practices

- Design domain models based on business behavior, not database schema
- Keep database schema design separate from domain model design — they serve different purposes
- Use repository interfaces in the core, implementations in the infrastructure layer
- Use presenter interfaces in the core, implementations (web, CLI, desktop) in delivery mechanism layer
- Map between domain objects and persistence objects explicitly (manual mapping or dedicated mapper layer)
- Map between domain objects and presentation objects explicitly (DTOs for the view)
- Treat web controllers as adapters that translate HTTP requests to domain calls and domain results to HTTP responses

## Errori comuni

- Using the database schema as the design for the domain model (anemic domain model driven by tables)
- Passing JPA entities directly to the view layer and serializing them as JSON
- Applying database normalization rules to domain object design
- Starting the project by designing the database schema instead of the domain model
- Annotating domain objects with JPA or serialization annotations
- Using ActiveRecord pattern (objects that are both domain objects and database rows)
- Letting lazy loading or N+1 query concerns drive domain model design

## Esempi

### ✅ Buon esempio

```java
// ============ CORE: Domain model designed for business behavior ============
// No database or web concerns here

public class Customer {
    private final String customerId;
    private final String name;
    private final EmailAddress email;
    private final CreditProfile creditProfile;
    private final List<Order> orders;

    public Customer(String customerId, String name, EmailAddress email) {
        this.customerId = customerId;
        this.name = name;
        this.email = email;
        this.creditProfile = new CreditProfile();
        this.orders = new ArrayList<>();
    }

    public boolean isVerifiedForCheckout() {
        return creditProfile.isContactInfoVerified() && creditProfile.getCreditScore() > 500;
    }

    public Order createOrder(List<OrderItem> items) {
        if (!isVerifiedForCheckout()) {
            throw new CheckoutNotAllowedException(
                "Contact info must be verified and credit score must exceed 500"
            );
        }
        Order order = new Order(UUID.randomUUID().toString(), this.customerId, items);
        orders.add(order);
        return order;
    }

    // Getters for business-relevant data only
    public String getCustomerId() { return customerId; }
    public String getName() { return name; }
    public EmailAddress getEmail() { return email; }
}

// ============ CORE: Repository interface (pure abstraction) ============
public interface CustomerRepository {
    Customer findById(String customerId);
    void save(Customer customer);
}

// ============ PERSISTENCE ADAPTER: Database is a detail ============
// This is the ONLY place that knows about database technology
public class PostgresCustomerRepository implements CustomerRepository {
    private final DataSource dataSource;

    public PostgresCustomerRepository(DataSource dataSource) {
        this.dataSource = dataSource;
    }

    @Override
    public Customer findById(String customerId) {
        // JDBC or JPA code to fetch data and map to domain Customer
        // The domain model is independent of how data is stored
        try (Connection conn = dataSource.getConnection()) {
            PreparedStatement stmt = conn.prepareStatement(
                "SELECT id, name, email FROM customers WHERE id = ?"
            );
            stmt.setString(1, customerId);
            ResultSet rs = stmt.executeQuery();
            if (rs.next()) {
                return new Customer(
                    rs.getString("id"),
                    rs.getString("name"),
                    new EmailAddress(rs.getString("email"))
                );
            }
            throw new CustomerNotFoundException(customerId);
        } catch (SQLException e) {
            throw new PersistenceException("Failed to load customer", e);
        }
    }

    @Override
    public void save(Customer customer) {
        // ... persist domain Customer to database tables
    }
}

// ============ WEB ADAPTER: Web is a detail ============
// This is the ONLY place that knows about HTTP
public class CustomerController {
    private final CustomerRepository customerRepository;
    private final CreateOrderInputBoundary createOrderUseCase;

    public CustomerController(CustomerRepository customerRepository,
                               CreateOrderInputBoundary createOrderUseCase) {
        this.customerRepository = customerRepository;
        this.createOrderUseCase = createOrderUseCase;
    }

    // Web adapter converts HTTP request -> domain call -> HTTP response
    public HttpResponse handleCreateOrder(HttpRequest request) {
        String customerId = request.getParam("customerId");
        // Call use case through boundary interface
        return HttpResponse.ok("Order created");

        // If we ever switch from HTTP to gRPC, CLI, or message queue,
        // only this adapter changes — the use case stays the same
    }
}
```

Spiegazione: Il dominio (Customer) è progettato per il comportamento business, non per la struttura del database. Il repository è un'interfaccia nel core, implementata in un adapter di persistenza (PostgresCustomerRepository). Il controller web è un adapter che traduce HTTP in chiamate di dominio. Se il database passa da PostgreSQL a MongoDB, solo PostgresCustomerRepository cambia. Se l'UI passa da web a CLI o mobile, solo CustomerController cambia.

### ❌ Cattivo esempio

```java
// ERRORE: Il database e il web dominano il design del dominio

// Il modello dati è progettato come copia della struttura del database
// Customer segue la normalizzazione del database, non il comportamento business

@Entity
@Table(name = "customers")
public class CustomerEntity {
    @Id
    private String id;
    private String name;
    private String email;
    private String contactVerified;    // Flag dal database
    private int creditScore;           // Colonna dal database

    // Costruttore vuoto JPA, getter/setter
    // Anemia totale — nessun metodo business
}

// La logica di checkout è sparsa nel controller web
@RestController
public class CheckoutController {
    @Autowired
    private CustomerEntityRepository repository;  // Dipende da JPA!

    @PostMapping("/checkout")
    public ResponseEntity<String> checkout(@RequestBody CheckoutRequest request) {
        // Logica business nel controller web! Mescolata con HTTP e JPA
        CustomerEntity customer = repository.findById(request.getCustomerId()).orElse(null);
        if (customer == null) {
            return ResponseEntity.badRequest().body("Customer not found");
        }
        if (!"Y".equals(customer.getContactVerified())) {
            return ResponseEntity.badRequest().body("Please verify contact info");
        }
        if (customer.getCreditScore() <= 500) {
            return ResponseEntity.badRequest().body("Credit score too low");
        }
        // ... creazione ordine mischiata con JPA
        return ResponseEntity.ok("Order created");
    }
}
```

Spiegazione: Il modello CustomerEntity è una copia della tabella del database, non un modello di dominio. La logica di business di checkout è nel controller web, mescolata con HTTP (@PostMapping, ResponseEntity) e JPA (CustomerEntityRepository). Se il database cambia, il controller deve cambiare. Se l'UI passa da web REST a un'interfaccia a riga di comando, la logica di checkout deve essere riscritta. Il test richiede un database e un server HTTP.

## Checklist

- [ ] Core domain model contains no database annotations (JPA, Hibernate) or web framework types
- [ ] Core domain model is designed for business behavior, not database schema
- [ ] Repository interfaces are defined in core, implemented in infrastructure
- [ ] Presenter/controller interfaces are defined in core, implemented in delivery mechanism
- [ ] No JPA entities or HTTP request/response objects are passed to core business logic
- [ ] Business rules can be tested without a database or web server
- [ ] Changing database technology requires changes only in the persistence adapter
- [ ] Changing delivery mechanism (web to CLI to desktop) requires changes only in the delivery adapter

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[clean-architecture|Clean Architecture]] | implementa | Database e Web sono dettagli nel cerchio più esterno |
| [[entities|Entities]] | protetto | Le Entities non devono sapere nulla di database o web |
| [[use-cases|Use Cases]] | protetto | I Use Cases non devono sapere nulla di database o web |
| [[plugin-architecture|Plugin Architecture]] | implementa | Database e Web come plugin ai business rules |
| [[frameworks-are-details|Frameworks Are Details]] | parallelo | Framework come dettaglio al pari di database e web |
| [[screaming-architecture|Screaming Architecture]] | correlato | L'architettura non deve urlare "Spring Boot" o "PostgreSQL" |
| [[policy-level|Policy and Level]] | correlato | Database e Web sono il livello più basso di policy |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 30 | p. 265 | Il database è solo un meccanismo di storage |
| Clean Architecture | 30 | p. 267 | Data models che sembrano schemi DB sono un errore architetturale |
| Clean Architecture | 31 | p. 271 | Il Web è un dispositivo I/O |
| Clean Architecture | 31 | p. 273 | Il Web è un meccanismo di delivery, non un'architettura |
| Clean Architecture | 31 | p. 275 | Proteggere le business rules dai cambiamenti UI voluti dal marketing |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
