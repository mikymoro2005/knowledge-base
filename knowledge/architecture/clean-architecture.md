---
dg-publish: true
graph-id: "clean-architecture"
category: "principle"
tags: [principle, clean-architecture]
created: 2026-06-29
---

# Clean Architecture

> **Categoria**: architecture
> **Priorità**: CRITICAL
> **ID Grafo**: `clean-architecture`

---

## Descrizione

The Clean Architecture is an architectural pattern that organizes code into concentric circles (Entities, Use Cases, Interface Adapters, Frameworks & Drivers) with the Dependency Rule stating that source code dependencies must point only inward toward higher-level policies. This makes the system independent of frameworks, testable, independent of UI, independent of databases, and independent of external agencies.

## Quando usarlo

- When building enterprise applications with complex business rules that must outlast framework trends
- When the system needs to be independently testable without UI, database, or external services
- When the application has a long expected lifespan requiring maintainability and adaptability
- When multiple delivery mechanisms (web, desktop, mobile API) need to share the same business logic
- When different teams need to work on different architectural layers independently

## Quando NON usarlo

- For simple CRUD applications where a layered architecture would suffice without over-engineering
- For prototypes or throwaway code where speed of delivery is paramount
- For very small applications where the overhead of multiple layers and interfaces outweighs the benefits
- When the team is not familiar with dependency inversion and interface abstractions
- When the business logic is trivial and tightly coupled to a single framework is acceptable

## Vantaggi

- **Independent of frameworks** — frameworks can be swapped without affecting business rules
- **Testable** — business rules can be tested without UI, database, or external dependencies
- **Independent of UI** — UI can change (web to desktop to mobile) without changing business logic
- **Independent of database** — databases can be swapped (Oracle to SQL Server to MongoDB) behind boundaries
- **Independent of external agencies** — external libraries and services are isolated behind interfaces

## Svantaggi

- Increased complexity with more layers, interfaces, and indirection than simpler architectures
- Significant boilerplate code for boundary crossing (DTOs, interfaces, dependency injection wiring)
- Learning curve for teams unfamiliar with the pattern and dependency inversion
- May feel like over-engineering for small projects with simple requirements
- Can lead to premature abstraction if applied without clear business justification

## Regole

1. **The Dependency Rule**: source code dependencies must point only inward, toward higher-level policies. Nothing in an inner circle can know anything about an outer circle.
2. **Boundary crossing uses DIP**: interfaces are defined by the inner circle and implemented by the outer circle.
3. **Data crossing boundaries uses DTOs**: simple data structures with no business logic cross architectural boundaries.
4. **The four circles are schematic**: Entities, Use Cases, Interface Adapters, Frameworks & Drivers — you can have more circles between them as needed.
5. **Nothing in an inner circle can know about an outer circle**: no imports, no references, no mentions.
6. **Concrete outer circles depend on abstract inner circles**: outer circles implement interfaces defined by inner circles.

## Best Practices

- Define interfaces (boundaries) in the inner circle, implement them in the outer circle
- Use simple data structures (DTOs) without business logic for data crossing architectural boundaries
- Keep entities free of any framework annotations or imports (no JPA, no Spring, no Jackson)
- Use dependency injection at the composition root (Main component) to wire up dependencies
- Structure packages/modules to enforce dependency direction at build time (e.g., ArchUnit tests)
- Prefer constructor injection over field injection for explicit dependencies

## Errori comuni

- Leaking framework annotations (JPA @Entity, Spring @Component, Jackson @JsonProperty) into entity classes
- Passing rich ORM objects (JPA entities, Hibernate proxies) across architectural boundaries instead of simple DTOs
- Making entities inherit from framework base classes (Spring's WebMvcConfigurer, HttpServlet)
- Breaking the Dependency Rule by importing outer-layer classes in inner-layer code
- Using HttpRequest/Response objects in use case input/output or passing them to entities
- Making DTOs contain business logic — DTOs are for data transport only

## Esempi

### ✅ Buon esempio

```java
// ============ Inner Circle: Entity ============
public class Order {
    private final String orderId;
    private final String customerId;
    private final List<OrderItem> items;
    private OrderStatus status;

    public Order(String orderId, String customerId, List<OrderItem> items) {
        this.orderId = orderId;
        this.customerId = customerId;
        this.items = Collections.unmodifiableList(items);
        this.status = OrderStatus.PENDING;
    }

    public Money calculateTotal() {
        return items.stream()
                .map(OrderItem::getSubtotal)
                .reduce(Money.ZERO, Money::add);
    }

    public void confirm() {
        if (status != OrderStatus.PENDING) {
            throw new IllegalStateException("Only pending orders can be confirmed");
        }
        this.status = OrderStatus.CONFIRMED;
    }

    // Getters only — no setters, no framework annotations
    public String getOrderId() { return orderId; }
    public OrderStatus getStatus() { return status; }
}

// ============ Inner Circle: Boundary Interface ============
public interface OrderRepository {
    void save(Order order);
    Order findById(String orderId);
}

// ============ Inner Circle: Use Case Output Boundary ============
public interface CreateOrderOutputBoundary {
    void onOrderCreated(String orderId);
    void onValidationError(String message);
}

// ============ Inner Circle: Use Case Input Boundary ============
public interface CreateOrderInputBoundary {
    void execute(CreateOrderRequest request, CreateOrderOutputBoundary presenter);
}

// ============ Inner Circle: Request DTO (simple data structure) ============
public class CreateOrderRequest {
    private final String customerId;
    private final List<OrderItemDto> items;

    public CreateOrderRequest(String customerId, List<OrderItemDto> items) {
        this.customerId = customerId;
        this.items = items;
    }

    public String getCustomerId() { return customerId; }
    public List<OrderItemDto> getItems() { return items; }
}

// ============ Use Case Circle: Interactor ============
public class CreateOrderInteractor implements CreateOrderInputBoundary {
    private final OrderRepository orderRepository;

    public CreateOrderInteractor(OrderRepository orderRepository) {
        this.orderRepository = orderRepository;
    }

    @Override
    public void execute(CreateOrderRequest request, CreateOrderOutputBoundary presenter) {
        List<OrderItem> domainItems = request.getItems().stream()
                .map(dto -> new OrderItem(dto.getProductId(), dto.getQuantity(), dto.getPrice()))
                .toList();
        Order order = new Order(UUID.randomUUID().toString(), request.getCustomerId(), domainItems);
        orderRepository.save(order);
        presenter.onOrderCreated(order.getOrderId());
    }
}

// ============ Outer Circle: Framework Adapter ============
// This could be a Spring @RestController — note it only depends on the inner boundary
public class OrderController {
    private final CreateOrderInputBoundary createOrderUseCase;

    public OrderController(CreateOrderInputBoundary createOrderUseCase) {
        this.createOrderUseCase = createOrderUseCase;
    }

    // In Spring this would be @PostMapping
    public void handleCreateOrder(HttpServletRequest servletRequest) {
        CreateOrderRequest request = parseRequestBody(servletRequest);
        createOrderUseCase.execute(request, new CreateOrderOutputBoundary() {
            @Override
            public void onOrderCreated(String orderId) {
                servletRequest.setAttribute("orderId", orderId);
            }

            @Override
            public void onValidationError(String message) {
                servletRequest.setAttribute("error", message);
            }
        });
    }
}
```

Spiegazione: Ogni cerchio dipende solo da cerchi interni. Le Entities non hanno annotazioni di framework. Il Use Case Interactor implementa un'interfaccia definita nel cerchio interno. Il Controller (cerchio esterno) dipende solo dall'interfaccia InputBoundary. I dati attraversano i confini come semplici DTO (CreateOrderRequest, OrderItemDto).

### ❌ Cattivo esempio

```java
// ERRORE: Use case che viola la Dependency Rule dipendendo da framework esterni
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;

@Service
public class CreateOrderService {
    @Autowired
    private HttpServletRequest request;  // Framework leak!

    public void execute() {
        String customerId = request.getParameter("customerId");
        // Logica di business mischiata con accesso diretto al database
        try (Connection conn = DriverManager.getConnection("jdbc:mysql://localhost:3306/mydb")) {
            PreparedStatement stmt = conn.prepareStatement(
                "INSERT INTO orders (customer_id, total) VALUES (?, ?)");
            stmt.setString(1, customerId);
            stmt.setDouble(2, calculateTotal());
            stmt.executeUpdate();
        } catch (Exception e) {
            throw new RuntimeException(e);
        }
    }

    private double calculateTotal() {
        return 100.0;  // Hardcoded — business logic è un ripensamento
    }
}
```

Spiegazione: Il servizio dipende direttamente da HttpServletRequest (framework web) e da JDBC (database), violando la Dependency Rule. La logica di business è mescolata con dettagli di trasporto e persistenza. Non è possibile testare la logica di creazione ordine senza un server HTTP e un database MySQL configurati.

## Checklist

- [ ] Entities have zero framework imports (no JPA, no Spring, no Jackson annotations)
- [ ] All architectural boundaries are defined by interfaces in the inner circle
- [ ] Data crossing boundaries uses simple DTOs/structs without business logic
- [ ] No outer-circle class is imported or referenced in inner-circle code
- [ ] Dependency injection is used to satisfy boundary interfaces from the outside in
- [ ] The system can be tested without deploying a web server or database
- [ ] Each circle is independently compilable (separate modules or packages with enforced dependencies)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[entities|Entities]] | componente | Entities sono il cerchio più interno della Clean Architecture |
| [[use-cases|Use Cases]] | componente | Use Cases sono il secondo cerchio, orchestrano le Entities |
| [[plugin-architecture|Plugin Architecture]] | implementa | Plugin Architecture è la realizzazione pratica della Dependency Rule tramite polimorfismo |
| [[frameworks-are-details|Frameworks Are Details]] | estende | I framework appartengono al cerchio più esterno (Frameworks & Drivers) |
| [[database-web-details|Database and Web Are Details]] | estende | Database e Web sono dettagli nel cerchio più esterno |
| [[policy-level|Policy and Level]] | correlato | Le policy determinano la gerarchia dei cerchi in base alla distanza da input/output |
| [[screaming-architecture|Screaming Architecture]] | correlato | L'architettura dovrebbe esprimere i use case, non i framework |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 22 | p. 195-199 | Definizione dei cerchi concentrici e regola della dipendenza |
| Clean Architecture | 22 | p. 197 | Data crossing boundaries: DTOs semplici |
| Clean Architecture | 22 | p. 199 | Schema tipico: Controller → InputBoundary → UseCaseInteractor → DataAccessInterface → Presenter |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
