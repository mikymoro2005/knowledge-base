---
---

# Packaging and Code Organization

> **Categoria**: architecture
> **Priorita**: HIGH
> **ID Grafo**: `packaging-principles`

---

## Descrizione

I principi di Packaging e Organizzazione del Codice (Clean Architecture, Capitolo 34) definiscono come strutturare il codice in package e moduli per massimizzare la manutenibilita e far emergere il dominio. Le strategie principali sono: Package by Layer (orizzontale: web, business, data — non esprime il dominio, interfacce pubbliche espongono interni), Package by Feature (verticale: ordini, clienti — esprime il dominio, migliore), Ports and Adapters (inside/outside, dominio vs infrastruttura) e Package by Component (OrdersComponent incapsula tutto dietro una singola interfaccia, confini enforceati dal compilatore tramite modificatori di accesso). L'insight chiave: rendere pubblici tutti i tipi distrugge l'incapsulamento indipendentemente dall'organizzazione. Usare il compilatore per far rispettare l'architettura.

## Quando usarlo

- Quando si progetta la struttura iniziale di un'applicazione
- Quando si vuole che la struttura dei package rifletta il dominio e non il framework
- Quando si vuole sfruttare la visibilita dei package come boundary architetturale
- Quando si adotta un'architettura a componenti o hexagonal architecture
- Quando si vuole evitare che dettagli di infrastruttura contaminino il codice di dominio

## Quando NON usarlo

- In progetti prototipali o proof-of-concept dove la struttura e fluida
- In applicazioni estremamente semplici con pochi tipi
- Quando framework fortemente opinati impongono una struttura a layer (es. primo approccio con framework)

## Vantaggi

- Il codice esprime chiaramente il dominio (screams domain)
- L'incapsulamento e enforce dal compilatore, non solo per convenzione
- La struttura dei package guida gli sviluppatori verso il posto giusto per ogni tipo
- Le dipendenze seguono la direzione del dominio, non dell'infrastruttura
- Facilita di test isolati per componente

## Svantaggi

- Richiede disciplina e know-how architetturale
- Package by Feature puo portare a duplicazione di codice trasversale
- Ports and Adapters ha una curva di apprendimento iniziale
- Puo entrare in conflitto con framework che impongono package by layer

## Regole

1. Package by Feature e superiore a Package by Layer per esprimere il dominio
2. Tutti i tipi pubblici in un package sono un'interfaccia pubblica che non puo essere ritirata facilmente
3. Usare la visibilita di package (default/package-private in Java) per nascondere dettagli implementativi
4. Il dominio non deve dipendere dall'infrastruttura; l'infrastruttura dipende dal dominio
5. I confini architetturali dovrebbero corrispondere a confini di package o modulo

## Best Practices

- Rendere package-private tutto cio che non serve all'esterno del package
- Esportare solo interfacce da un componente, nascondere le implementazioni
- In un monolite, usare moduli Maven/Gradle per enforced boundaries
- Mettere le interfacce dei repository nel dominio, le implementazioni nell'infrastruttura
- Organizzare i test allo stesso livello della struttura dei package
- Preferire componenti a moduli funzionali cross-cutting

## Errori comuni

- Package by Layer classico (controller → service → repository) che non esprime il dominio
- Rendere public tutte le classi, distruggendo l'incapsulamento
- Mischiare logica di dominio e dettagli infrastrutturali nello stesso package
- Avere un package "utils" o "common" che diventa un dumping ground
- Framework che impone annotazioni infrastrutturali nelle classi di dominio

## Esempi

### ✅ Buon esempio: Package by Feature/Component

```java
// Struttura: il dominio emerge dai package

// com.myapp.orders
package com.myapp.orders;

// Pubblica interfaccia: tutto cio che serve all'esterno
public interface OrdersService {
    Order createOrder(CreateOrderRequest request);
    Order findById(Long id);
    List<Order> findByCustomer(Long customerId);
}

// Package-private: dettagli interni, nessuno fuori dal package li vede
class JdbcOrderRepository implements OrderRepository { /* ... */ }
class OrderValidator { /* ... */ }
class OrderMapper { /* ... */ }

// Il modello e package-private se non serve all'esterno
class Order {
    Long id;
    List<OrderLine> lines;
    OrderStatus status;
}

// com.myapp.customers
package com.myapp.customers;

public interface CustomersService {
    Customer findById(Long id);
    Customer createCustomer(CreateCustomerRequest request);
}

class JdbcCustomerRepository implements CustomerRepository { /* ... */ }
class CustomerValidator { /* ... */ }
```

Ogni feature e un componente autonomo con interfacce pubbliche minime e implementazioni nascoste. Il dominio e evidente dalla struttura dei package.

### ❌ Cattivo esempio: Package by Layer orizzontale

```java
// Package by Layer — NON esprime il dominio

// com.myapp.web
package com.myapp.web;

public class OrderController { /* ... */ }       // pubblico
public class CustomerController { /* ... */ }    // pubblico
public class ProductController { /* ... */ }     // pubblico

// com.myapp.service
package com.myapp.service;

public class OrderService { /* ... */ }          // pubblico
public class CustomerService { /* ... */ }       // pubblico

// com.myapp.repository
package com.myapp.repository;

public class JdbcOrderRepository { /* ... */ }   // pubblico
public class JdbcCustomerRepository { /* ... */ } // pubblico

// Client: puo dipendere da qualsiasi layer, nessun enforcement
public class SomeClient {
    private JdbcOrderRepository repo; // dipende direttamente dal repository!
}
```

Tutto e pubblico, il dominio non emerge dalla struttura, e non c'e protezione contro dipendenze errate (es. controller che usa direttamente il repository saltando il service).

## Checklist

- [ ] La struttura dei package riflette il dominio (Package by Feature), non il framework
- [ ] Solo interfacce pubbliche sono esposte; implementazioni sono package-private
- [ ] Il dominio non ha dipendenze verso l'infrastruttura
- [ ] Non ci sono package "utils" o "common" generici
- [ ] I test sono organizzati coerentemente con la struttura dei package
- [ ] I confini di package coincidono con confini architetturali significativi
- [ ] Framework annotations non contaminano le classi di dominio

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[component-principles|Component Principles]] | complementare | Principi di coesione e accoppiamento per organizzare i componenti |
| [[single-responsibility-principle|Single Responsibility Principle]] | correlato | SRP guida la separazione delle responsabilita nei package |
| [[dependency-inversion-principle|Dependency Inversion Principle]] | correlato | DIP realizzato con interfacce nel dominio e implementazioni nell'infrastruttura |
| [[polymorphism-dependency-inversion|Polymorphism and Dependency Inversion]] | fondamento | Il polimorfismo abilita l'inversione delle dipendenze tra package |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 34 | — | Packaging and Code Organization: Package by Layer, Package by Feature, Ports and Adapters, Package by Component |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
