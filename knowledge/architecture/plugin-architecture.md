---
dg-publish: true
graph-id: "plugin-architecture"
category: "architecture"
tags: [architecture, clean-architecture]
created: 2026-06-29
---

# Plugin Architecture

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `plugin-architecture`

---

## Descrizione

Plugin Architecture is the principle that low-level components (details) should be plugins to higher-level components (business rules). Historically, UNIX IO devices became plugins via polymorphism through 5 standard functions (open, close, read, write, seek). Object-oriented programming allows plugin architecture to be applied anywhere through safe polymorphism — the UI, database, and frameworks become plugins to the business rules, enabling independent deployability and developability.

## Quando usarlo

- When the business rules need to be completely independent of UI, database, and external services
- When different implementations of the same interface need to be swappable at deployment time
- When multiple teams need to develop different components independently
- When the system needs to support multiple delivery mechanisms (web, mobile API, CLI) from the same business logic
- When the organization requires independent deployability of components

## Quando NON usarlo

- When the system is so small that the overhead of plugin interfaces exceeds the benefit
- When there is only ever one implementation of each interface that will never change
- When premature abstraction leads to unnecessary indirection without concrete plugin scenarios
- When the team lacks experience with dependency inversion and interface-based design
- For simple scripts or batch jobs where direct coupling is acceptable

## Vantaggi

- **Independent deployability** — components can be developed, tested, and deployed independently
- **Independent developability** — teams can work on different plugins concurrently without coordination
- **Swappability** — implementations can be replaced without affecting higher-level policies
- **Testability** — business rules can be tested by mocking plugin interfaces
- **Flexibility** — new functionality can be added as new plugins without modifying existing code
- **Safe polymorphism** through OO — interfaces define the contract, plugins provide implementations

## Svantaggi

- Extra interfaces and abstraction layers increase complexity
- Requires disciplined dependency management to prevent plugin-to-plugin dependencies
- Plugin configuration and composition (dependency injection wiring) add infrastructure complexity
- May lead to over-abstraction if plugin interfaces are designed before concrete needs emerge
- Versioning and contract evolution between plugins requires careful management

## Regole

1. Low-level components (details) must be plugins to higher-level components (business rules)
2. The dependency relationship must be from the plugin to the interface it implements, never the reverse
3. Interfaces are defined by and owned by the higher-level (consumer) component
4. Plugin implementations can be developed, tested, and deployed independently of the core
5. The core business logic must compile, test, and run without any plugins present
6. Communication between plugins should go through the core, not directly between plugins

## Best Practices

- Define plugin interfaces (SPIs) in the core business module, not in the plugin module
- Use dependency injection at the composition root (Main component) to wire plugin implementations to interfaces
- Make the core module completely unaware of plugin implementation classes — only knows interfaces
- Use service loader patterns (Java ServiceLoader, Spring @ComponentScan) for plugin discovery when appropriate
- Keep plugin interfaces stable and versioned — plugins are a contract
- Test the core with mock plugin implementations; test plugins with integration tests

## Errori comuni

- Defining interfaces in the plugin module instead of the core (inverting the dependency direction)
- Making the core import and instantiate concrete plugin classes directly
- Allowing plugins to depend on other plugins directly (should go through core abstractions)
- Creating plugin interfaces that leak implementation details (e.g., database-specific types in a repository interface)
- Over-engineering with too many plugin points for things that will never vary
- Using plugin interfaces that are too coarse (one giant interface) or too fine (micro-interfaces everywhere)

## Esempi

### ✅ Buon esempio

```java
// ============ Core Module: Defines the interface (plugin SPI) ============
// The core defines what it needs — plugins provide it
public interface CustomerRepository {
    Customer findById(String customerId);
    void save(Customer customer);
    boolean existsByEmail(String email);
}

public interface EmailSender {
    void sendWelcomeEmail(EmailAddress to, String customerName);
}

// ============ Core Module: Use case that depends on the interfaces ============
public class RegisterCustomerInteractor {
    private final CustomerRepository repository;
    private final EmailSender emailSender;

    public RegisterCustomerInteractor(CustomerRepository repository, EmailSender emailSender) {
        this.repository = repository;
        this.emailSender = emailSender;
    }

    public void execute(RegisterCustomerRequest request, RegisterCustomerOutputBoundary presenter) {
        if (repository.existsByEmail(request.getEmail())) {
            presenter.onValidationError("Email already registered");
            return;
        }
        Customer customer = new Customer(
            UUID.randomUUID().toString(),
            request.getName(),
            new EmailAddress(request.getEmail())
        );
        repository.save(customer);
        emailSender.sendWelcomeEmail(customer.getEmail(), customer.getName());
        presenter.onSuccess(new RegisterCustomerResponse(customer.getId()));
    }
}

// ============ Plugin Module 1: Hibernate implementation of CustomerRepository ============
// This is a plugin — it can be developed and deployed independently
public class HibernateCustomerRepository implements CustomerRepository {
    private final SessionFactory sessionFactory;

    public HibernateCustomerRepository(SessionFactory sessionFactory) {
        this.sessionFactory = sessionFactory;
    }

    @Override
    public Customer findById(String customerId) {
        Session session = sessionFactory.getCurrentSession();
        CustomerEntity entity = session.get(CustomerEntity.class, customerId);
        return CustomerMapper.toDomain(entity);
    }

    @Override
    public void save(Customer customer) {
        Session session = sessionFactory.getCurrentSession();
        CustomerEntity entity = CustomerMapper.toEntity(customer);
        session.save(entity);
    }

    @Override
    public boolean existsByEmail(String email) {
        Session session = sessionFactory.getCurrentSession();
        Long count = session.createQuery(
                "SELECT COUNT(c) FROM CustomerEntity c WHERE c.email = :email", Long.class)
            .setParameter("email", email)
            .getSingleResult();
        return count > 0;
    }
}

// ============ Plugin Module 2: SmtpEmailSender implementation ============
public class SmtpEmailSender implements EmailSender {
    private final SmtpConfiguration config;

    public SmtpEmailSender(SmtpConfiguration config) {
        this.config = config;
    }

    @Override
    public void sendWelcomeEmail(EmailAddress to, String customerName) {
        // Send email via SMTP using the configuration
        try (Session session = Session.getInstance(config.toProperties())) {
            MimeMessage message = new MimeMessage(session);
            message.setRecipient(Message.RecipientType.TO, new InternetAddress(to.getValue()));
            message.setSubject("Welcome " + customerName + "!");
            message.setText("Thank you for registering...");
            Transport.send(message);
        } catch (MessagingException e) {
            throw new EmailDeliveryException("Failed to send welcome email", e);
        }
    }
}

// ============ Plugin Module 3: Mock implementations for testing ============
public class InMemoryCustomerRepository implements CustomerRepository {
    private final Map<String, Customer> store = new HashMap<>();

    @Override
    public Customer findById(String customerId) {
        return store.get(customerId);
    }

    @Override
    public void save(Customer customer) {
        store.put(customer.getId(), customer);
    }

    @Override
    public boolean existsByEmail(String email) {
        return store.values().stream().anyMatch(c -> c.getEmail().getValue().equals(email));
    }
}

// ============ Composition Root (Main) ============
public class Application {
    public static void main(String[] args) {
        // Wire plugins to core interfaces
        CustomerRepository database = new HibernateCustomerRepository(buildSessionFactory());
        EmailSender emailSender = new SmtpEmailSender(new SmtpConfiguration());
        // Or for development:
        // CustomerRepository database = new InMemoryCustomerRepository();
        // EmailSender emailSender = new LoggingEmailSender();

        RegisterCustomerInteractor registerCustomer = new RegisterCustomerInteractor(database, emailSender);
        // ... start web server, register controllers, etc.
    }
}
```

Spiegazione: Il modulo core definisce le interfacce (CustomerRepository, EmailSender) e i plugin le implementano. I plugin (HibernateCustomerRepository, SmtpEmailSender) possono essere sviluppati, testati e distribuiti indipendentemente. Il core non sa nulla delle classi concrete dei plugin. Il Main component (Application.main) è l'unico posto dove le implementazioni concrete vengono collegate alle interfacce.

### ❌ Cattivo esempio

```java
// ERRORE: Il core dipende direttamente dal plugin (Hibernate)
public class RegisterCustomerInteractor {
    // Dipende direttamente da un plugin concreto — non è un plugin, è un accoppiamento
    private HibernateCustomerRepository repository;

    public RegisterCustomerInteractor() {
        // Crea direttamente l'implementazione concreta
        this.repository = new HibernateCustomerRepository(
            new Configuration().configure().buildSessionFactory()
        );
    }

    public void execute(...) {
        // ... use case logic
    }
}

// ERRORE: Il plugin definisce l'interfaccia — inversione di dipendenza sbagliata
// Questa interfaccia è definita nel plugin, non nel core
// Il core deve importare il plugin per conoscere l'interfaccia
package com.myapp.hibernate;  // plugin package!

public interface CustomerRepository {  // interfaccia nel plugin!
    Customer findById(String id);
    void save(Customer customer);
}
```

Spiegazione: Due errori gravi. (1) RegisterCustomerInteractor dipende direttamente da HibernateCustomerRepository (plugin concreto) invece che da un'interfaccia definita nel core — non c'è plugin architecture, c'è accoppiamento rigido. (2) L'interfaccia CustomerRepository è definita nel modulo plugin (hibernate) invece che nel core — il core dovrebbe importare il plugin per conoscere l'interfaccia, invertendo completamente la direzione della dipendenza.

## Checklist

- [ ] Core module has zero compile-time dependencies on plugin modules
- [ ] All plugin interfaces (SPIs) are defined in the core module, not in plugin modules
- [ ] Core compiles, tests, and runs without any plugins present (with mocks/stubs)
- [ ] Plugin implementations are wired at the composition root (Main), not scattered across code
- [ ] Plugins can be developed, tested, and deployed independently of the core
- [ ] No direct dependencies between plugins — all communication through core abstractions
- [ ] Plugin interfaces are stable and versioned

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[clean-architecture|Clean Architecture]] | implementa | Plugin Architecture realizza la Dependency Rule della Clean Architecture |
| [[frameworks-are-details|Frameworks Are Details]] | estende | Framework come plugin da mantenere a distanza di sicurezza |
| [[database-web-details|Database and Web Are Details]] | estende | Database e Web come plugin ai business rules |
| [[entities|Entities]] | kernel | Le Entities sono il kernel che i plugin non devono influenzare |
| [[use-cases|Use Cases]] | kernel | I Use Cases sono il kernel orchestrato dai plugin esterni |
| [[policy-level|Policy and Level]] | correlato | Plugin architecture realizza la separazione per policy level |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 5 | p. 41 | Esempio storico: plugin dei device UNIX tramite polimorfismo |
| Clean Architecture | 17 | p. 157 | Plugin Architecture e polimorfismo sicuro con OOP |
| Clean Architecture | 17 | p. 158 | Indipendenza di deployabilità e sviluppabilità |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
