---
dg-publish: true
graph-id: "component-principles"
category: "architecture"
tags: [architecture, clean-architecture]
created: 2026-06-29
---

# Component Principles

> **Categoria**: architecture
> **Priorita**: CRITICAL
> **ID Grafo**: `component-principles`

---

## Descrizione

I Component Principles definiscono le regole per organizzare le classi in componenti e gestire le dipendenze tra componenti. Si dividono in principi di coesione (REP — Reuse/Release Equivalence Principle: le classi riusate insieme devono stare insieme; CCP — Common Closure Principle: le classi che cambiano per le stesse ragioni devono stare insieme; CRP — Common Reuse Principle: le classi usate insieme devono stare insieme, non forzare i client a dipendere da cose che non usano) e principi di accoppiamento (ADP — Acyclic Dependencies Principle: nessun ciclo nel grafo delle dipendenze; SDP — Stable Dependencies Principle: dipendere nella direzione della stabilita; SAP — Stable Abstractions Principle: l'astrattezza aumenta con la stabilita, I = A/(A+C) metric). Il diagramma di tensione bilancia REP/CCP contro CRP.

## Quando usarlo

- Quando si progetta l'architettura di sistemi medi e grandi
- Quando si organizzano moduli e package in un'applicazione
- Quando si vogliono evitare dipendenze cicliche tra componenti
- Quando si vuole bilanciare stabilita e astrattezza nei componenti
- Quando si decide come raggruppare le classi in moduli deployabili

## Quando NON usarlo

- In progetti molto piccoli (poche migliaia di righe) dove la struttura e semplice
- Quando la separazione in componenti introduce overhead ingiustificato
- In fasi prototipali dove la priorita e l'esplorazione rapida

## Vantaggi

- Elimina le dipendenze cicliche che causano build fragili e difficolta di deploy
- Guida le decisioni su cosa deve stare insieme (coesione)
- Fornisce metriche oggettive per valutare l'architettura (stabilita, astrattezza)
- Rende il sistema piu manutenibile e indipendente nei rilasci
- Bilancia riusabilita e facilita di modifica

## Svantaggi

- Richiede disciplina architetturale e governance costante
- Le metriche (I = Abstract/(Abstract+Concrete)) sono stimate, non assolute
- Il bilanciamento tra REP/CCP e CRP e spesso conflittuale e richiede compromessi
- Puo essere difficile applicare rigorosamente in contesti legacy

## Regole

1. **REP**: Le classi raggruppate in un componente devono essere riusabili insieme
2. **CCP**: Le classi che cambiano per le stesse ragioni e negli stessi tempi devono stare nello stesso componente
3. **CRP**: Non forzare i client a dipendere da classi che non usano all'interno di un componente
4. **ADP**: Il grafo delle dipendenze tra componenti non deve contenere cicli
5. **SDP**: Le dipendenze devono andare nella direzione della stabilita
6. **SAP**: Un componente stabile deve essere anche astratto per poter essere esteso

## Best Practices

- Usare il diagramma di tensione REP/CCP vs CRP per trovare il bilanciamento giusto
- Applicare il principio di inversione delle dipendenze per rompere cicli nel grafo
- Misurare regolarmente la metrica di astrattezza (I = Abstract/Total) per monitorare l'architettura
- Mantenere i componenti di alto livello (policy) piu astratti di quelli di basso livello (dettagli)
- Versionare i componenti e rilasciarli indipendentemente seguendo REP
- Identificare la "zona di dolore" (componenti stabili e concreti) e la "zona di pericolo" (componenti instabili e astratti)

## Errori comuni

- Creare dipendenze cicliche tra componenti (A dipende da B che dipende da A)
- Avere un componente "dumper" dove tutte le classi finiscono senza criterio
- Componenti instabili che hanno molte dipendenze entranti (zona di pericolo)
- Componenti concreti ma stabili che non possono essere estesi (zona di dolore)
- Ignorare CRP e forzare i client a dipendere da classi che non usano

## Esempi

### ✅ Buon esempio: Dipendenze acicliche con DIP

```java
// Componente di dominio (astratto, stabile)
// package: com.myapp.domain
public interface OrderRepository {
    Order findById(Long id);
    void save(Order order);
}

public class Order {
    private final Long id;
    private final List<OrderLine> lines = new ArrayList<>();
    // regole di dominio pure, nessuna dipendenza infrastrutturale
}

// Componente infrastrutturale (concreto, instabile)
// package: com.myapp.infrastructure
public class JdbcOrderRepository implements OrderRepository {
    private final JdbcTemplate jdbc;

    public JdbcOrderRepository(JdbcTemplate jdbc) {
        this.jdbc = jdbc;
    }

    @Override
    public Order findById(Long id) {
        // implementazione JDBC
        return new Order();
    }

    @Override
    public void save(Order order) {
        // implementazione JDBC
    }
}
```

Il componente di dominio (astratto, stabile) non dipende dall'infrastruttura. L'infrastruttura dipende dal dominio. Il grafo e aciclico e la direzione va verso la stabilita.

### ❌ Cattivo esempio: Dipendenza ciclica tra componenti

```java
// Componente A: com.myapp.orders
package com.myapp.orders;

import com.myapp.customers.Customer;

public class Order {
    private Customer customer; // dipende da componente B

    public void setCustomer(Customer customer) {
        this.customer = customer;
    }
}

// Componente B: com.myapp.customers
package com.myapp.customers;

import com.myapp.orders.Order; // dipende da componente A — CICLO!

public class Customer {
    private List<Order> orders = new ArrayList<>();

    public void addOrder(Order order) {
        this.orders.add(order);
    }
}
```

Il componente `orders` dipende da `customers` che dipende da `orders`, creando un ciclo. Un cambiamento in uno richiede ricompilazione e ridistribuzione dell'altro. Soluzione: introdurre un'interfaccia o un terzo componente con le dipendenze condivise.

## Checklist

- [ ] Il grafo delle dipendenze tra componenti e aciclico (ADP)
- [ ] Le dipendenze vanno sempre verso componenti piu stabili (SDP)
- [ ] I componenti stabili sono anche astratti (SAP)
- [ ] Le classi in uno stesso componente sono riusabili insieme (REP)
- [ ] Le classi che cambiano per le stesse ragioni sono nello stesso componente (CCP)
- [ ] I client non dipendono da classi che non usano all'interno di un componente (CRP)
- [ ] La metrica di astrattezza e bilanciata (nessun componente in zona di dolore o pericolo)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[packaging-principles|Packaging Principles]] | complementare | Come organizzare i componenti in package |
| [[interface-segregation-principle|Interface Segregation Principle]] | correlato | CRP e la versione a livello di componenti di ISP |
| [[single-responsibility-principle|Single Responsibility Principle]] | correlato | CCP e la versione a livello di componenti di SRP |
| [[dependency-inversion-principle|Dependency Inversion Principle]] | correlato | Usato per rompere dipendenze cicliche tra componenti |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 12 | — | REP — Reuse/Release Equivalence Principle |
| Clean Architecture | 13 | — | CCP — Common Closure Principle e CRP — Common Reuse Principle |
| Clean Architecture | 14 | — | ADP — Acyclic Dependencies Principle, SDP — Stable Dependencies Principle, SAP — Stable Abstractions Principle |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
