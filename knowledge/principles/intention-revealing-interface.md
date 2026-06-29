---
dg-publish: true
graph-id: "intention-revealing-interface"
category: "principle"
tags: [principle, domain-driven-design]
created: 2026-06-29
---

# Intention-Revealing Interface

> **Categoria**: principle
> **Priorità**: CRITICAL
> **ID Grafo**: `principle/intention-revealing-interface`

---

## Descrizione

Principio di design per cui classi, metodi e operazioni vengono nominati in modo da comunicare chiaramente il loro effetto e scopo, senza richiedere la lettura dell'implementazione. Il nome deve esprimere l'intenzione, non il meccanismo. Utilizza la nomenclatura dell'Ubiquitous Language del dominio, rendendo il codice auto-documentante e accessibile ai client developer. Si contrappone alle interfacce opache o generiche che obbligano a indagare l'implementazione per capire cosa fanno.

## Quando usarlo

- In ogni classe, metodo o operazione pubblica in cui un client deve interagire con il codice
- Quando si definiscono API, interfacce di servizio, repository o factory
- In combinazione con l'Ubiquitous Language per mantenere coerenza tra modello e codice
- Durante il refactoring quando i nomi esistenti non comunicano più l'intenzione
- Per ogni operazione che ha un effetto visibile o un risultato significativo per il dominio

## Quando NON usarlo

- In metodi privati o di utilità interna dove il contesto è già auto-evidente
- Quando il nome diventerebbe eccessivamente lungo o verboso a scapito della leggibilità
- In contesti puramente infrastrutturali dove il meccanismo è l'intenzione (es. serializzazione)
- Quando il termine del dominio è ambiguo e non ancora stabilizzato nell'Ubiquitous Language

## Vantaggi

- Riduce drasticamente il tempo di comprensione del codice per nuovi sviluppatori
- Elimina la necessità di commenti esplicativi nella maggior parte dei casi
- Rende il debugging e la manutenzione più rapidi perché il codice si auto-documenta
- Rafforza la connessione tra modello di dominio e implementazione
- Riduce gli errori dovuti a fraintendimenti sul comportamento delle operazioni

## Svantaggi

- Richiede disciplina e attenzione nella scelta dei nomi durante la scrittura iniziale
- Può portare a nomi lunghi se non bilanciato con la chiarezza
- Richiede che l'Ubiquitous Language sia ben definito e stabile
- I refactoring di naming possono diventare frequenti finché il linguaggio del dominio non matura

## Regole

1. Un metodo deve essere nominato in base a COSA fa nel dominio, non COME lo implementa
2. Il nome deve essere sufficiente per indovinare il comportamento senza leggere l'implementazione
3. Ogni termine usato nel nome deve appartenere all'Ubiquitous Language del dominio
4. La firma del metodo deve rendere le pre-condizioni e i parametri auto-esplicativi

## Best Practices

- Utilizzare verbi del dominio (find, submit, approve, cancel) invece di verbi tecnici (execute, process, handle)
- Preferire nomi di metodi che includono l'oggetto dell'azione: `findOverdueOrders()` non `search()`
- Per i predicati, usare nomi che iniziano con `is-`, `has-`, `should-` quando il contesto lo richiede
- Per le operazioni di creazione, usare nomi del dominio come `issueRebate()` invece di `createRebate()`
- Mantenere la coerenza con i termini usati nel modello concettuale e nei documenti di analisi

## Errori comuni

- Utilizzare nomi generici come `process()`, `execute()`, `handle()`, `doSomething()` che non rivelano l'intenzione
- Mischiare linguaggio tecnico e linguaggio di dominio nella stessa interfaccia
- Nominare metodi in base all'implementazione corrente, che può cambiare nel tempo
- Aggiungere commenti per spiegare ciò che il nome del metodo avrebbe dovuto comunicare

## Esempi

### ✅ Buon esempio

```java
// Repository con nomi che esprimono l'intenzione nel linguaggio del dominio
public interface OrderRepository {
    List<Order> findOverdueOrders();
    List<Order> findOrdersByCustomer(CustomerId customerId);
    void cancelOrder(OrderId orderId);
    Money calculateTotalOutstanding(CustomerId customerId);
}

// Cliente del repository - l'intenzione è chiara senza leggere l'implementazione
public class BillingService {
    private final OrderRepository orderRepository;

    public void processMonthlyOverdueBilling() {
        List<Order> overdueOrders = orderRepository.findOverdueOrders();
        for (Order order : overdueOrders) {
            order.applyLateFee();
        }
    }
}
```

Spiegazione: ogni metodo del repository comunica esattamente cosa fa nel linguaggio del dominio. Un client developer capisce `findOverdueOrders()` senza dover esaminare la query SQL o l'implementazione.

### ❌ Cattivo esempio

```java
// Interfaccia opaca che nasconde l'intenzione
public interface OrderRepository {
    List<Order> exec(Query query);       // Cosa cerca? Quale query?
    void doSomething(OrderId id);        // Cosa fa? Cancella? Modifica?
    void process(OrderId id);            // Processa cosa? In che modo?
    Object get(String key);              // Get cosa? Quale tipo restituisce?
}

// Cliente costretto a leggere l'implementazione per capire
public class BillingService {
    private final OrderRepository orderRepo;

    public void processMonthlyOverdueBilling() {
        // Costretto a conoscere i dettagli interni
        List<Order> overdue = orderRepo.exec(Query.OVERDUE_ORDERS);
        for (Order order : overdue) {
            // Non sa se applyLateFee esiste o se deve chiamare altro
            order.applyLateFee();  // Spera che questo sia il metodo giusto
        }
    }
}
```

Spiegazione: `exec(Query)` non rivela cosa viene eseguito. `process()` è ambiguo. Il client è costretto a leggere l'implementazione, violando il principio di incapsulamento e aumentando l'accoppiamento.

## Checklist

- [ ] Ogni metodo pubblico ha un nome che esprime l'intenzione nel linguaggio del dominio
- [ ] Un nuovo sviluppatore può capire cosa fa il metodo senza leggerne l'implementazione
- [ ] I nomi utilizzano termini dell'Ubiquitous Language
- [ ] Non esistono metodi con nomi generici (execute, process, handle) senza una chiara intenzione di dominio
- [ ] La firma completa del metodo (parametri, tipo di ritorno) è coerente con il nome

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[side-effect-free-function|Side-Effect-Free Function]] | complementare | Le funzioni pure devono avere nomi che rivelano l'assenza di side effect |
| [[ubiquitous-language|Ubiquitous Language]] | prerequisite | L'Intention-Revealing Interface si basa sull'Ubiquitous Language per i nomi |
| [[assertion-ddd|Assertion (DDD)]] | correlato | Le assertion dichiarano esplicitamente i post-conditions che l'interfaccia rivela |
| [[conceptual-contours|Conceptual Contours]] | correlato | I contorni naturali del dominio guidano la definizione delle interfacce |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans, 2003) | 10 | 245-250 | Sezione "Intention-Revealing Interfaces" - principio fondamentale del Supple Design |
| Domain-Driven Design (Evans, 2003) | 10 | 248 | Esempi di naming e confronto tra interfacce rivelatrici e opache |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
