---
dg-publish: true
graph-id: "screaming-architecture"
category: "architecture"
tags: [architecture, clean-architecture]
created: 2026-06-29
---

# Screaming Architecture

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `screaming-architecture`

---

## Descrizione

Screaming Architecture is the principle that a software architecture should scream the use cases of the system it implements — looking at the top-level directory structure and package names should immediately convey that it is a healthcare system, or an accounting system, NOT that it is built with Rails, Spring, or ASP.NET. Architectures are not about frameworks; frameworks are tools to be used, not architectures to be conformed to.

## Quando usarlo

- When designing the high-level structure of a new application from scratch
- When the application has meaningful, non-trivial domain logic
- When the system will be maintained by developers unfamiliar with the codebase
- When the architecture should communicate intent and domain before implementation details
- When the organization values long-term maintainability over framework conventions

## Quando NON usarlo

- For prototypes or experimental projects where framework conventions speed initial development
- When the domain logic is trivial and the framework conventions ARE the application (simple CMS, blog)
- When the team deliberately prioritizes framework-idiomatic patterns over domain clarity
- When the application is a simple integration or proxy between existing systems with no own domain logic
- When the organization has a standardized framework-first architecture across all projects

## Vantaggi

- Communicates the intent and domain of the system at a glance — even to non-technical stakeholders
- Keeps frameworks in their proper place as tools to be used, not architectures to be conformed to
- Makes the system immediately recognizable and navigable for new team members
- Aligns with business stakeholders by using domain language in the code structure
- Prevents framework lock-in from the very beginning of the project
- Deferring framework decisions keeps options open for as long as possible

## Svantaggi

- Requires upfront architectural thinking and discipline during initial project setup
- May feel counter to framework conventions that encourage framework-first project layouts
- Can be unfamiliar to developers accustomed to framework-centric project structures
- May require additional configuration to make frameworks work with non-standard layouts
- Framework generators (Rails generators, Spring Initializr, ASP.NET scaffolding) create framework-centric structures by default — extra work to reorganize

## Regole

1. Architectures are not about frameworks — frameworks are tools, not architectures
2. Top-level directory structure must reflect the use cases and business domain, not the framework
3. Good architecture defers decisions about frameworks, databases, web servers, and other details
4. Frameworks are options to be left open, not commitments to be locked in early
5. The architecture must be recognizable to someone familiar with the business domain, not just the tech stack
6. An architecture that is not screaming the use cases is failing to communicate its purpose

## Best Practices

- Name top-level packages after business domains or use cases (scheduler, billing, patient), not technical layers
- Use package-by-feature over package-by-layer organization at the top level
- Keep framework-specific code in dedicated infrastructure or delivery mechanism modules
- Use architectural boundaries that would allow framework replacement without rewriting business logic
- Review the directory structure periodically to ensure it still screams the current domain understanding
- Let the use cases drive the structure, not the framework's default project layout

## Errori comuni

- Organizing top-level packages by framework layer (controllers, models, views, services, repositories)
- Naming the root namespace after the framework (e.g., com.spring.myapp)
- Letting framework generators dictate the entire project structure without reorganization
- Having a directory structure that looks identical for any application of the same framework
- Using framework names in package names (e.g., com.myapp.spring, com.myapp.struts)
- Pre-judging framework decisions during initial architecture design instead of deferring them

## Esempi

### ✅ Buon esempio

```java
// Package structure that SCREAMS "healthcare system"
com.healthcare.provider/
    ├── scheduler/              // Schedule patient appointments
    │   ├── ScheduleAppointmentUseCase.java
    │   ├── Appointment.java            // Entity
    │   ├── AppointmentController.java  // Web adapter
    │   └── AppointmentRepository.java // Boundary
    ├── billing/                // Handle insurance and patient billing
    │   ├── SubmitClaimUseCase.java
    │   ├── Claim.java                  // Entity
    │   ├── ClaimController.java        // Web adapter
    │   └── ClaimRepository.java        // Boundary
    ├── patient/                // Manage patient records
    │   ├── RegisterPatientUseCase.java
    │   ├── Patient.java                // Entity
    │   ├── PatientController.java      // Web adapter
    │   └── PatientRepository.java      // Boundary
    ├── prescription/           // Handle prescriptions
    │   ├── RefillPrescriptionUseCase.java
    │   ├── Prescription.java           // Entity
    │   └── PrescriptionRepository.java // Boundary
    ├── shared/                 // Shared domain concepts
    │   ├── Money.java
    │   ├── Address.java
    │   └── Email.java
    └── infrastructure/         // Framework and delivery mechanism details
        ├── persistence/        // JPA/Hibernate implementations
        ├── web/                // Spring Boot configuration, filters, etc.
        └── messaging/          // Kafka/RabbitMQ integration

// The use cases are immediately visible: scheduling, billing, patient management, prescriptions
```

Spiegazione: La struttura top-level usa termini del dominio healthcare (scheduler, billing, patient, prescription). I framework (Spring, JPA, Kafka) sono relegati in infrastructure/. Un nuovo sviluppatore capisce immediatamente che è un sistema sanitario e quali operazioni supporta. Un domain expert (medico, amministratore) riconoscerebbe i concetti.

### ❌ Cattivo esempio

```java
// Package structure that screams "Spring Boot" — NOT "healthcare"
com.myapp/
    ├── controller/
    │   ├── PatientController.java
    │   ├── AppointmentController.java
    │   └── BillingController.java
    ├── service/
    │   ├── PatientService.java
    │   ├── AppointmentService.java
    │   └── BillingService.java
    ├── repository/
    │   ├── PatientRepository.java
    │   ├── AppointmentRepository.java
    │   └── BillingRepository.java
    ├── model/
    │   ├── Patient.java
    │   ├── Appointment.java
    │   └── Billing.java
    ├── dto/
    │   ├── PatientDto.java
    │   ├── AppointmentDto.java
    │   └── BillingDto.java
    ├── config/
    │   ├── SecurityConfig.java
    │   ├── DatabaseConfig.java
    │   └── WebConfig.java
    └── exception/
        └── GlobalExceptionHandler.java

// This could be ANY Spring Boot application — healthcare, e-commerce, banking
```

Spiegazione: Questa struttura urla "Spring Boot", non "healthcare". Organizza tutto per layer tecnico (controller, service, repository, model, dto, config) invece che per dominio business. Qualsiasi applicazione Spring Boot avrebbe la stessa identica struttura — non c'è modo di capire dal layout se gestisce pazienti, ordini di e-commerce, o transazioni bancarie. La scelta di usare Spring è già avvenuta e domina completamente l'organizzazione del codice.

## Checklist

- [ ] Top-level packages are named after business domains or use cases (not technical layers)
- [ ] Framework names do not appear in any top-level package name
- [ ] A domain expert (non-technical) could recognize the purpose of the system from the directory structure
- [ ] Framework-specific code is isolated in dedicated infrastructure or adapter packages
- [ ] The architecture would survive replacing the web framework or database entirely
- [ ] The project does not use the default framework project structure without reorganization
- [ ] Framework decisions are deferrable — business logic does not depend on them

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[clean-architecture|Clean Architecture]] | implementa | Screaming Architecture è una manifestazione della Clean Architecture |
| [[frameworks-are-details|Frameworks Are Details]] | estende | I framework non devono dominare l'architettura |
| [[plugin-architecture|Plugin Architecture]] | correlato | Framework come plugin alla struttura business |
| [[use-cases|Use Cases]] | correlato | L'architettura urla i use case, non i framework |
| [[policy-level|Policy and Level]] | correlato | La struttura dovrebbe riflettere i livelli di policy |
| [[database-web-details|Database and Web Are Details]] | estende | Database e Web sono dettagli, non dominano l'architettura |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 21 | p. 189 | L'architettura deve urlare i use case del sistema |
| Clean Architecture | 21 | p. 191 | Framework sono strumenti, non architetture a cui conformarsi |
| Clean Architecture | 21 | p. 192 | Buona architettura rimanda decisioni su framework, database, web server |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
