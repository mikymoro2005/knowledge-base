---
dg-publish: true
graph-id: "framework-details"
category: "architecture"
tags: [architecture, clean-architecture]
created: 2026-06-29
---

# Frameworks Are Details

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `frameworks-are-details`

---

## Descrizione

Frameworks are tools to be used, not architectures to be conformed to. Keep frameworks at arm's length behind architectural boundaries. Framework authors don't know your specific problems — they write frameworks to solve their own problems. The relationship is fundamentally asymmetric: you make a huge commitment to the framework, while the framework author makes none to you. The solution is to derive proxies instead of inheriting from framework base classes, and to use frameworks only in the outermost (Main) component of the architecture.

## Quando usarlo

- When adopting any framework (web, persistence, dependency injection, testing)
- When starting a new project and choosing which frameworks to adopt
- When refactoring an existing codebase that is tightly coupled to a framework
- When evaluating whether a framework is adding value or creating lock-in
- When the system needs to outlast the popularity or maintenance of any single framework

## Quando NON usarlo

- For tiny projects where the cost of abstraction exceeds the risk of framework lock-in
- When the framework IS the application and there is no meaningful business logic to protect
- When using a framework in a purely infrastructural capacity with no business logic dependencies
- When the team has explicitly decided to accept framework coupling for pragmatic speed
- For prototypes that will be discarded

## Vantaggi

- Protects business logic from framework changes, deprecation, and version migrations
- Enables framework replacement without rewriting business rules
- Prevents framework assumptions from leaking into the core design
- Business logic is testable independently of framework infrastructure
- Reduces risk when frameworks go out of maintenance or are replaced by better alternatives
- Encourages looser coupling and cleaner boundaries throughout the system

## Svantaggi

- Requires additional abstraction layers (proxies, adapters) around framework APIs
- May lose some framework benefits that come from tight integration (lazy loading, auto-magic features)
- Framework upgrades may require updating adapter code
- Some frameworks are hard to keep at a distance (e.g., JPA entities require annotations)
- Can feel like fighting the framework if it is opinionated about how code should be structured

## Regole

1. Do not marry the framework — keep it at arm's length behind architectural boundaries
2. Derive proxies instead of inheriting from framework base classes
3. Use frameworks only in the Main component (the dirtiest, lowest-level component)
4. The framework must not touch the Entity or Use Case circles
5. Framework authors solve their own problems, not yours — treat them as tools, not masters
6. The relationship with a framework is asymmetric: you commit, they don't

## Best Practices

- Wrap framework-specific code in adapter classes that implement core-defined interfaces
- Keep all framework annotations and imports within the infrastructure layer
- Use framework-agnostic business objects that are mapped to/from framework types at boundaries
- For DI frameworks (Spring, Guice), limit annotations to the composition root and adapter layer
- For ORM frameworks, map between ORM entities and domain entities explicitly (don't use ORM entities as domain entities)
- Write ArchUnit or similar tests that verify framework code does not leak into core modules

## Errori comuni

- Annotating domain entities with JPA @Entity, Spring @Component, or Jackson @JsonProperty
- Having business logic classes extend framework base classes (e.g., extending Spring's WebMvcConfigurer)
- Using framework-specific request/response types in use case interfaces
- Letting framework annotations (@Transactional, @Cacheable, @Async) spread into business logic
- Treating framework documentation as architectural guidance rather than implementation reference
- Using the framework's default project structure as the application's architecture
- Putting framework annotations on core interfaces (e.g., @Repository on repository boundaries defined in the core)

## Esempi

### ✅ Buon esempio

```java
// ============ CORE: Pure business logic — zero framework dependencies ============
package com.company.payroll.core;

public class PayrollProcessor {
    private final EmployeeRepository employeeRepository;

    public PayrollProcessor(EmployeeRepository employeeRepository) {
        this.employeeRepository = employeeRepository;
    }

    public Paycheck processPayroll(String employeeId, TimePeriod period) {
        Employee employee = employeeRepository.findById(employeeId);
        return employee.calculatePaycheck(period);
    }
}

// Core interface — no framework annotations
public interface EmployeeRepository {
    Employee findById(String id);
}

// ============ FRAMEWORK ADAPTER: Framework lives here, not in core ============
package com.company.payroll.infrastructure.persistence;

import com.company.payroll.core.Employee;
import com.company.payroll.core.EmployeeRepository;

// JPA annotations are confined to the adapter — they never reach the core
@Component
public class JpaEmployeeRepository implements EmployeeRepository {
    private final JpaEmployeeEntityRepository jpaRepository;

    public JpaEmployeeRepository(JpaEmployeeEntityRepository jpaRepository) {
        this.jpaRepository = jpaRepository;
    }

    @Override
    public Employee findById(String id) {
        EmployeeEntity entity = jpaRepository.findById(id)
            .orElseThrow(() -> new EmployeeNotFoundException(id));
        return EmployeeMapper.toDomain(entity);
    }
}

// JPA entity — separate from domain entity, lives in infrastructure
@Entity
@Table(name = "employees")
public class EmployeeEntity {
    @Id
    private String id;
    @Column(name = "name")
    private String name;
    // ... JPA annotations only, no business logic
}

// ============ MAIN COMPOSITION ROOT ============
@SpringBootApplication
public class PayrollApplication {
    public static void main(String[] args) {
        SpringApplication.run(PayrollApplication.class, args);
    }

    @Bean
    public PayrollProcessor payrollProcessor(EmployeeRepository employeeRepository) {
        return new PayrollProcessor(employeeRepository);
    }
}
```

Spiegazione: Il core (PayrollProcessor, EmployeeRepository) non ha annotazioni o import di framework. Le annotazioni Spring (@Component, @SpringBootApplication) e JPA (@Entity, @Table, @Id, @Column) sono confinate nel package infrastructure e in Main. L'entity di dominio (Employee) è separata dall'entità JPA (EmployeeEntity) — un mapper converte tra le due ai confini.

### ❌ Cattivo esempio

```java
// ERRORE: Framework contaminato il core business

// Core module — ma totalmente dipendente da Spring e JPA
package com.company.payroll.core;

import org.springframework.stereotype.Service;     // Framework leak
import org.springframework.beans.factory.annotation.Autowired;  // Framework leak
import org.springframework.transaction.annotation.Transactional; // Framework leak
import javax.persistence.Entity;                 // Framework leak
import javax.persistence.Id;                     // Framework leak

@Entity                                          // JPA annotation su Entity di dominio!
@Service                                         // Spring annotation su use case!
@Transactional                                   // Transactional su logica business!
public class Employee {                          // Classe che dovrebbe essere Entity pura

    @Id
    private String id;
    private String name;

    @Autowired                                    // Spring DI annotation nella Entity!
    private TaxCalculator taxCalculator;

    public Employee() {}                          // Costruttore vuoto JPA

    // Business method — ma ha anche @Transactional
    @Transactional
    public Paycheck calculatePaycheck(TimePeriod period) {
        // ... business logic
    }
}

// Anche le interfacce core hanno annotazioni framework
import org.springframework.data.jpa.repository.JpaRepository;  // Framework nell'interfaccia core

public interface EmployeeRepository extends JpaRepository<Employee, String> {
    // L'interfaccia core dipende da Spring Data JPA!
}
```

Spiegazione: Ogni aspetto di questo codice è contaminato dal framework. Le annotazioni JPA (@Entity, @Id) contaminano l'Entity di dominio. Le annotazioni Spring (@Service, @Autowired, @Transactional) contaminano la logica di business. L'interfaccia EmployeeRepository estende JpaRepository, legando il core a Spring Data JPA. Se si volesse cambiare da Spring a Guice o da JPA a MyBatis, tutto il core dovrebbe essere riscritto.

## Checklist

- [ ] Core module has no imports from framework packages (no spring.*, javax.persistence.*, etc.)
- [ ] No framework annotations appear on core classes or interfaces
- [ ] No core class extends or implements a framework class or interface
- [ ] Framework-specific code is confined to an infrastructure or adapter module
- [ ] Core can compile, test, and run without the framework present (using stubs/mocks)
- [ ] Framework entities (JPA, ORM) are separate from domain entities with explicit mapping
- [ ] Framework upgrade does not require changes to core code — only adapter code

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[clean-architecture|Clean Architecture]] | implementa | Framework sono nel cerchio più esterno della Clean Architecture |
| [[plugin-architecture|Plugin Architecture]] | estende | Framework come plugin da mantenere a distanza |
| [[screaming-architecture|Screaming Architecture]] | correlato | L'architettura deve urlare i use case, non i framework |
| [[database-web-details|Database and Web Are Details]] | parallelo | Database e Web sono altri "dettagli" come i framework |
| [[entities|Entities]] | protetto | Le Entities non devono essere contaminate da framework |
| [[use-cases|Use Cases]] | protetto | I Use Cases non devono essere contaminati da framework |
| [[policy-level|Policy and Level]] | correlato | I framework sono bassa policy — usati solo nel Main |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 32 | p. 277 | Non sposare il framework — tienilo a distanza |
| Clean Architecture | 32 | p. 278 | Relazione asimmetrica: tu ti impegni, l'autore del framework no |
| Clean Architecture | 32 | p. 279 | Usa proxy invece di ereditare da classi base del framework |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
