---
dg-publish: true
graph-id: "entities"
category: "architecture"
tags: [architecture, clean-architecture, domain-driven-design-(evans)]
created: 2026-06-29
---

# Entities

> **Categoria**: architecture
> **Priorità**: CRITICAL
> **ID Grafo**: `entities`

---

## Descrizione

Entities encapsulate enterprise-wide Critical Business Rules and Critical Business Data. They are pure business objects — an Entity can be an object with methods or a set of data structures and functions — with no dependencies on frameworks, databases, or UIs. Entities are the least likely to change when external things change.

## Quando usarlo

- When representing core business concepts that exist across the entire enterprise
- When the business rules are complex, valuable, and must be protected from external changes
- When the data and behavior naturally belong together (high cohesion)
- When the same business concept appears in multiple applications within the enterprise
- When business invariants must be enforced at the most fundamental level

## Quando NON usarlo

- For simple data carriers that only need value object or DTO patterns
- When there is no clear business logic to encapsulate — pure data with no rules
- When the project is a simple CRUD with no complex business rules worth protecting
- When entities would introduce unnecessary complexity for trivial data manipulation
- When using an anemic domain model and procedural services is an intentional design choice

## Vantaggi

- Highest level of policy — least likely to change when external things change
- Completely independent of frameworks, databases, and UI concerns
- Can be tested in isolation without any infrastructure
- Enforce business invariants at the core of the application
- Reusable across different applications within the enterprise
- Express the business domain in pure, ubiquitous language

## Svantaggi

- Require discipline to keep free of framework dependencies (no annotations, no base classes)
- May overlap with ORM entity models, requiring mapping layers to translate between them
- Can be under-designed if treated only as data holders without behavior (anemic entities)
- May require additional DTOs for persistence or presentation concerns, increasing code surface
- Need careful design to avoid becoming God Objects that accumulate too much responsibility

## Regole

1. Entities must contain no framework imports or annotations of any kind (no JPA, no Spring, no Jackson)
2. Entities encapsulate both Critical Business Data AND Critical Business Rules
3. Entities must not depend on Use Cases — Use Cases depend on Entities, not vice versa
4. An Entity can be an object with methods or a set of data structures and functions
5. If there is no enterprise scope, Entities are the business objects of a single application
6. Entities are the least likely to change when external things (UI, database, framework) change

## Best Practices

- Keep entities focused on business behavior, not data storage or serialization
- Use plain Java objects (POJOs) with no annotations whatsoever
- Protect business invariants through constructors and methods, not setters
- Name entities using ubiquitous language from the business domain (Customer, Loan, Policy)
- Provide meaningful business methods rather than just getters and setters
- Make entities immutable where possible; when state changes are needed, expose explicit business methods
- Use value objects (Money, Email, Address) within entities for type safety and encapsulated validation

## Errori comuni

- Annotating entities with JPA/Hibernate annotations (@Entity, @Table, @Column, @Id) — contaminating the core
- Using Jackson or Gson serialization annotations directly on entities
- Exposing public setters for every field, allowing inconsistent/invalid state
- Making entities anemic (only data with getters/setters, zero behavior) and placing business logic elsewhere
- Leaking database concerns (primary keys, foreign keys, table relationships, cascade rules) into entity design
- Making entities inherit from framework base classes (e.g., extending a Spring or ORM base class)

## Esempi

### ✅ Buon esempio

```java
import java.util.Objects;

// Pure business entity — zero framework dependencies, zero annotations
public class Loan {
    private final String loanId;
    private final Money principal;
    private final double annualInterestRate;  // e.g., 5.5 for 5.5%
    private final PaymentSchedule schedule;
    private LoanStatus status;

    public Loan(String loanId, Money principal, double annualInterestRate,
                PaymentSchedule schedule) {
        this.loanId = Objects.requireNonNull(loanId, "loanId must not be null");
        this.principal = Objects.requireNonNull(principal, "principal must not be null");
        if (annualInterestRate <= 0 || annualInterestRate > 100) {
            throw new IllegalArgumentException("Interest rate must be between 0 and 100");
        }
        this.annualInterestRate = annualInterestRate;
        this.schedule = Objects.requireNonNull(schedule, "schedule must not be null");
        this.status = LoanStatus.PENDING;
    }

    public Money calculateMonthlyPayment() {
        double monthlyRate = annualInterestRate / 12.0 / 100.0;
        int numberOfPayments = schedule.getTermInMonths();
        if (monthlyRate == 0) {
            return new Money(principal.getAmount() / numberOfPayments, principal.getCurrency());
        }
        double factor = Math.pow(1 + monthlyRate, numberOfPayments);
        double payment = principal.getAmount() * (monthlyRate * factor) / (factor - 1);
        return new Money(payment, principal.getCurrency());
    }

    public void applyPayment(Money amount) {
        if (status == LoanStatus.PAID_OFF) {
            throw new IllegalStateException("Loan " + loanId + " is already paid off");
        }
        Money monthlyPayment = calculateMonthlyPayment();
        if (amount.compareTo(monthlyPayment) < 0) {
            throw new IllegalArgumentException("Payment amount is less than the monthly due");
        }
        schedule.recordPayment(amount);
        if (schedule.getRemainingBalance().isZero()) {
            status = LoanStatus.PAID_OFF;
        }
    }

    public boolean isDelinquent() {
        return schedule.getMissedPayments() > 0;
    }

    public Money getOutstandingBalance() {
        return schedule.getRemainingBalance();
    }

    // Getters only — state changes only through business methods
    public String getLoanId() { return loanId; }
    public Money getPrincipal() { return principal; }
    public double getAnnualInterestRate() { return annualInterestRate; }
    public LoanStatus getStatus() { return status; }
}
```

Spiegazione: Loan è una Entity puramente business. Incapsula dati (principal, annualInterestRate, schedule) e comportamenti (calculateMonthlyPayment, applyPayment, isDelinquent). Non ha annotazioni di framework, non importa nulla da librerie esterne, e protegge le invarianti di business tramite validazione nel costruttore e metodi business che prevengono stati illegali.

### ❌ Cattivo esempio

```java
// ERRORE: Entity contaminata da framework JPA e Jackson
import javax.persistence.*;
import com.fasterxml.jackson.annotation.JsonProperty;
import java.math.BigDecimal;

@Entity
@Table(name = "loans")
public class Loan {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "principal", nullable = false)
    @JsonProperty("principal_amount")
    private BigDecimal principal;

    @Column(name = "interest_rate")
    private BigDecimal interestRate;

    @Column(name = "status")
    private String status;

    // Costruttore vuoto richiesto da JPA — permette stato inconsistente
    public Loan() {}

    // Setter pubblici — rompono l'incapsulamento
    public void setId(Long id) { this.id = id; }
    public void setPrincipal(BigDecimal principal) { this.principal = principal; }
    public void setInterestRate(BigDecimal interestRate) { this.interestRate = interestRate; }
    public void setStatus(String status) { this.status = status; }

    // Anemia totale — nessun metodo business
    public Long getId() { return id; }
    public BigDecimal getPrincipal() { return principal; }
    public BigDecimal getInterestRate() { return interestRate; }
    public String getStatus() { return status; }
}
```

Spiegazione: Questa entità è contaminata da annotazioni JPA (@Entity, @Table, @Column, @Id, @GeneratedValue) e Jackson (@JsonProperty). Ha un costruttore vuoto che permette stati inconsistenti (un Loan senza principal, senza interestRate). I setter pubblici rompono completamente l'incapsulamento. È totalmente anemic — nessuna logica di business. Dipende dal framework JPA e dalla libreria di serializzazione, violando il principio che le Entities non devono sapere nulla di framework.

## Checklist

- [ ] Entity has zero imports from frameworks (no JPA, Spring, Jackson, Gson, etc.)
- [ ] Entity encapsulates both data AND behavior relevant to the business domain
- [ ] No public setters — state changes happen only through meaningful business methods
- [ ] Business invariants are enforced (validated in constructors and business methods)
- [ ] Entity name uses ubiquitous language from the business domain (not database table names)
- [ ] Entity depends only on other inner-circle concepts (value objects, other entities)
- [ ] If no enterprise scope, the entity still represents a cohesive business concept of the application

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[clean-architecture|Clean Architecture]] | contenitore | Entities sono il cerchio più interno della Clean Architecture |
| [[use-cases|Use Cases]] | utilizzato-da | I Use Cases orchestrano le Entities per eseguire regole di business applicative |
| [[plugin-architecture|Plugin Architecture]] | correlato | Le Entities sono il kernel che rimane indipendente dai plugin (UI, DB, framework) |
| [[database-web-details|Database and Web Are Details]] | correlato | Le Entities non devono sapere nulla di database — il DB è un dettaglio esterno |
| [[frameworks-are-details|Frameworks Are Details]] | correlato | Le Entities non devono avere dipendenze da framework |
| [[policy-level|Policy and Level]] | correlato | Le Entities hanno il policy level più alto (più lontano da input/output) |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 20 | p. 185 | Definizione di Entities come Critical Business Rules e Critical Business Data |
| Clean Architecture | 20 | p. 186 | Entities indipendenti da framework, database, UI |
| Clean Architecture | 22 | p. 196 | Entities come cerchio più interno |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
