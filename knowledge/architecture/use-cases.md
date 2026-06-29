---
dg-publish: true
graph-id: "use-cases"
category: "architecture"
tags: [architecture, clean-architecture]
created: 2026-06-29
---

# Use Cases

> **Categoria**: architecture
> **Priorità**: CRITICAL
> **ID Grafo**: `use-cases`

---

## Descrizione

Use Cases are application-specific business rules that orchestrate the flow of data to and from Entities, directing Entities to use their Critical Business Rules to accomplish a business goal. They depend on Entities (not vice versa), use simple request/response data structures with no framework dependencies, and describe application-specific rules governing interaction between users and Entities — not UI flow.

## Quando usarlo

- When defining application-specific business operations (e.g., "Create Order", "Cancel Subscription", "Verify Contact Info")
- When orchestrating multiple entities to accomplish a single business goal
- When the interaction between user and system needs a clear, formal, and testable specification
- When the team needs a shared understanding of what the application does at a behavioral level
- When business rules change based on application context more frequently than enterprise-level entity rules

## Quando NON usarlo

- For simple CRUD operations with no business logic (direct data access suffices)
- When the use case would be a direct pass-through to a database with no orchestration or validation
- When the application is too small to justify the abstraction layer (one or two operations)
- When use cases would simply duplicate entity methods without adding orchestration value
- For pure data transformations that belong in repository or infrastructure layers

## Vantaggi

- Encapsulate application-specific rules in a single, focused location
- Make the intent of the application explicit, readable, and discoverable
- Independent of frameworks, UI, and database — purely business logic
- Easy to test in isolation by mocking boundaries (repositories, presenters)
- Each use case is a complete vertical slice of the application behavior
- Changes to UI or delivery mechanism do not affect use case code

## Svantaggi

- Adds more classes and files to the project (one interactor per use case plus DTOs and boundaries)
- Can feel verbose or redundant for simple create/read/update/delete operations
- Requires discipline to keep free of framework dependencies
- May require coordination between use cases for complex, multi-step workflows
- Request/response objects proliferation can become unwieldy in large applications

## Regole

1. Use Cases depend on Entities, not the other way around
2. Use Cases use simple request/response data structures — no framework types like HttpRequest, HttpServletResponse
3. Use Cases do NOT describe UI — they describe application rules governing interaction between users and Entities
4. Each use case should be focused on a single business goal (Single Responsibility Principle)
5. Use Case Interactors implement InputBoundary interfaces defined by the inner circle
6. Use Cases must be testable without any UI, database, or framework infrastructure

## Best Practices

- Name use cases with verb-noun pairs from the business domain (CreateOrder, CancelSubscription, VerifyContactInfo)
- Keep request/response objects as dedicated DTOs per use case — do not reuse across different use cases
- Return data through an output boundary (Presenter interface), not as a direct return value
- Keep use cases focused — if a use case has more than one reason to change, split it
- Use meaningful business language in use case methods, not technical terms like "execute" without domain context
- Handle errors and validation through the output boundary (onSuccess/onFailure callbacks), not exceptions
- Keep use case interactor constructor dependencies limited to repositories and output boundaries

## Errori comuni

- Passing HttpServletRequest, HttpServletResponse, or framework-specific request objects to a use case
- Returning database entities (JPA entities, Hibernate proxies) from use case methods
- Making use cases depend on framework annotations (@Service, @Transactional, @Autowired)
- Mixing UI presentation logic (what to show, how to format) inside use cases
- Creating fat use cases that handle multiple unrelated business operations
- Having request/response objects with complex behavior instead of being simple data carriers
- Reusing the same request/response DTO across different use cases (coupling them together)

## Esempi

### ✅ Buon esempio

```java
// ============ Input Boundary (defined in inner circle) ============
public interface CreateOrderInputBoundary {
    void execute(CreateOrderRequest request, CreateOrderOutputBoundary presenter);
}

// ============ Request DTO — simple data structure ============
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

public class OrderItemDto {
    private final String productId;
    private final int quantity;
    private final Money price;

    public OrderItemDto(String productId, int quantity, Money price) {
        this.productId = productId;
        this.quantity = quantity;
        this.price = price;
    }

    public String getProductId() { return productId; }
    public int getQuantity() { return quantity; }
    public Money getPrice() { return price; }
}

// ============ Output Boundary (presenter interface) ============
public interface CreateOrderOutputBoundary {
    void onOrderCreated(CreateOrderResponse response);
    void onValidationError(String message);
}

// ============ Response DTO ============
public class CreateOrderResponse {
    private final String orderId;

    public CreateOrderResponse(String orderId) {
        this.orderId = orderId;
    }

    public String getOrderId() { return orderId; }
}

// ============ Use Case Interactor ============
public class CreateOrderInteractor implements CreateOrderInputBoundary {
    private final CustomerRepository customerRepository;
    private final OrderRepository orderRepository;

    public CreateOrderInteractor(CustomerRepository customerRepository,
                                  OrderRepository orderRepository) {
        this.customerRepository = customerRepository;
        this.orderRepository = orderRepository;
    }

    @Override
    public void execute(CreateOrderRequest request, CreateOrderOutputBoundary presenter) {
        // Application-specific business rules
        Customer customer = customerRepository.findById(request.getCustomerId());

        if (!customer.isContactInfoVerified()) {
            presenter.onValidationError(
                "The system will not proceed to checkout until contact info is verified"
            );
            return;
        }

        if (customer.getCreditScore() <= 500) {
            presenter.onValidationError(
                "The system will not proceed to checkout when credit score is 500 or below"
            );
            return;
        }

        // Orchestrate Entities to perform the business goal
        Order order = customer.createOrder(request.getItems());
        orderRepository.save(order);

        presenter.onOrderCreated(new CreateOrderResponse(order.getOrderId()));
    }
}
```

Spiegazione: Il Use Case Interactor implementa l'InputBoundary definita nel cerchio interno. Utilizza DTO semplici per input/output. Orchestra le Entities (Customer, Order) per eseguire regole di business applicative ("non procedere al checkout senza verifica contatti e credit score > 500"). Comunica i risultati attraverso un'output boundary (Presenter). Non ha dipendenze da framework, HTTP, database, o UI.

### ❌ Cattivo esempio

```java
// ERRORE: Use case contaminato da framework HTTP e database
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.sql.*;

@Service
@Transactional
public class CreateOrderService {

    @Autowired
    private HttpServletRequest request;  // Framework leak #1

    public String execute() {
        // Framework leak #2: dipende da HttpServletRequest
        String customerId = request.getParameter("customerId");
        String[] productIds = request.getParameterValues("productId");

        // Framework leak #3: accesso diretto al database
        try (Connection conn = DriverManager.getConnection("jdbc:mysql://localhost:3306/db")) {
            PreparedStatement checkStmt = conn.prepareStatement(
                "SELECT credit_score, contact_verified FROM customers WHERE id = ?"
            );
            checkStmt.setString(1, customerId);
            ResultSet rs = checkStmt.executeQuery();

            if (rs.getInt("credit_score") <= 500) {
                // Framework leak #4: scrive direttamente sulla response HTTP
                request.setAttribute("error", "Credit score too low");
                return "error-page";
            }

            // Logica mischiata con SQL — impossibile testare senza database
            PreparedStatement insertStmt = conn.prepareStatement(
                "INSERT INTO orders (customer_id, total) VALUES (?, ?)",
                Statement.RETURN_GENERATED_KEYS
            );
            insertStmt.setString(1, customerId);
            insertStmt.setDouble(2, calculateTotal(productIds));
            insertStmt.executeUpdate();

            ResultSet keys = insertStmt.getGeneratedKeys();
            keys.next();
            return "order-confirmation?orderId=" + keys.getLong(1);

        } catch (SQLException e) {
            throw new RuntimeException("Database error", e);
        }
    }

    private double calculateTotal(String[] productIds) {
        return productIds.length * 10.0;  // Logica business fittizia
    }
}
```

Spiegazione: Il Use Case dipende da HttpServletRequest (framework web), @Service e @Transactional (Spring), e JDBC (database). La logica di business applicativa è mescolata con dettagli di trasporto HTTP e persistenza SQL. Non è possibile testare le regole di business (credit score check, contact verification) senza deployare un server HTTP e connettersi a un database MySQL. Il metodo execute ritorna un percorso di view ("error-page", "order-confirmation..."), mischiando UI con business logic.

## Checklist

- [ ] Use case imports no framework types (no javax.servlet, jakarta.servlet, Spring, JPA, etc.)
- [ ] Use case depends only on Entities and boundary interfaces (repositories, presenters)
- [ ] Request/response objects are plain DTOs with no behavior (no business methods)
- [ ] Use case describes application-specific rules, not UI flow or page navigation
- [ ] Use case is testable with mocks for all boundary dependencies — no infrastructure needed
- [ ] Each use case handles exactly one business goal
- [ ] Use case interactor produces output through a presenter/output boundary, not by returning data
- [ ] Error handling and validation results are communicated through the output boundary, not as exceptions

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[entities|Entities]] | dipende-da | Use Cases orchestrano Entities per eseguire regole di business |
| [[clean-architecture|Clean Architecture]] | contenitore | Use Cases sono il secondo cerchio della Clean Architecture |
| [[plugin-architecture|Plugin Architecture]] | correlato | I Use Cases sono parte del kernel che non deve essere influenzato dai plugin |
| [[screaming-architecture|Screaming Architecture]] | correlato | L'architettura dovrebbe urlare i use case che implementa |
| [[database-web-details|Database and Web Are Details]] | correlato | Use Cases non devono sapere nulla di database o meccanismi di delivery |
| [[frameworks-are-details|Frameworks Are Details]] | correlato | Use Cases non devono dipendere da framework |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 20 | p. 186 | Differenza tra Entities (business regole enterprise) e Use Cases (application-specific) |
| Clean Architecture | 22 | p. 196 | Use Cases come secondo cerchio della Clean Architecture |
| Clean Architecture | 22 | p. 199 | Schema tipico: Controller → InputBoundary → UseCaseInteractor → DataAccessInterface → Presenter |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
