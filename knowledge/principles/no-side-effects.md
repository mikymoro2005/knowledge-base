---
dg-publish: true
graph-id: "no-side-effects"
category: "principle"
tags: [principle, clean-code]
created: 2026-06-29
---

# No Side Effects

> **Categoria**: principle
> **Priorità**: CRITICAL
> **ID Grafo**: `no-side-effects`

---

## Descrizione

Le funzioni non devono avere effetti collaterali nascosti. Un side effect è una modifica allo stato del sistema o ai parametri di input che non è dichiarata dal nome della funzione. Gli effetti collaterali creano accoppiamenti temporali — l'ordine delle chiamate diventa critico e il codice diventa fragile. Gli output arguments (parametri modificati dalla funzione) devono essere evitati: è meglio cambiare lo stato dell'oggetto proprietario.

## Quando usarlo

- In ogni funzione di dominio e service layer
- Quando si progettano API pubbliche
- In contesti dove la prevedibilità e l'affidabilità sono critiche
- Durante il refactoring di funzioni con effetti collaterali nascosti (es. caching, logging, mutazione parametri)
- In codebase con alta concorrenza dove i side effect causano race condition

## Quando NON usarlo

- In funzioni il cui scopo dichiarato è produrre un side effect (es. `log()`, `notify()`, `save()`)
- In framework che si basano su side effect dichiarati (es. ORM dove `save()` modifica l'entità)
- In contesti dove il side effect è parte del contratto (es. metodi di collezione come `add()`)
- In funzioni di callback o event handler dove il side effect è intrinseco al pattern

## Vantaggi

- Prevedibilità: una funzione senza side effect si comporta sempre allo stesso modo
- Testabilità: funzioni pure sono facili da testare senza mock o setup complesso
- Manutenibilità: modificare una funzione senza side effect non rompe altre parti del sistema
- Debugging: i bug sono più facili da tracciare quando lo stato muta in punti controllati
- Concorrenza: funzioni senza side effect sono intrinsicamente thread-safe
- Composizionalità: funzioni pure possono essere composte, cache-ate, parallelizzate

## Svantaggi

- Richiede di esplicitare le dipendenze invece di modificarle direttamente
- Può portare a più parametri nelle funzioni
- In alcuni paradigmi (OOP), la mutazione dello stato dell'oggetto è il comportamento atteso
- Può aumentare la complessità se applicato rigidamente in contesti intrinsecamente stateful

## Regole

1. Una funzione non deve modificare lo stato del sistema o dei parametri in modo non dichiarato
2. Non usare parametri come output — modificare lo stato dell'oggetto proprietario o restituire un nuovo valore
3. Non nascondere side effect in operazioni che sembrano innocue (es. `checkPassword()` che logga il tentativo)
4. Separare le funzioni con side effect (comandi) da quelle senza (query) — vedi Command Query Separation
5. Se una funzione DEVE avere side effect, dichiararlo esplicitamente nel nome (es. `save()`, `send()`, `notify()`)

## Best Practices

- Preferire immutabilità dove possibile: restituire nuovi oggetti invece di modificare quelli esistenti
- Usare strutture dati immutabili per i parametri di input
- Spostare i side effect ai confini del sistema (I/O, rete, filesystem)
- Documentare i side effect se non possono essere eliminati
- Applicare il pattern "Function Core, Imperative Shell": logica pura al centro, side effect ai bordi

## Errori comuni

- Modificare una lista o mappa passata come parametro senza documentarlo
- Avere funzioni di "validazione" che modificano l'oggetto validato (normalizzando dati)
- Funzioni `get` o `find` che creano log di accesso o aggiornano statistiche
- Caching lazy nascosto in una query (es. `getUser()` che popola la cache)
- Parametri di output: `void fillUserData(UserDto dto, Order order)` che modifica `dto`

## Esempi

### ✅ Buon esempio

```java
// Nessun side effect: restituisce un nuovo oggetto senza modificare l'input
public Order applyDiscount(Order order, BigDecimal discountRate) {
    BigDecimal newTotal = order.getTotal().multiply(
            BigDecimal.ONE.subtract(discountRate)
    );
    return order.withTotal(newTotal);
}

// Side effect dichiarato: il nome dice cosa fa
public void sendEmailNotification(Order order) {
    emailService.send(
            order.getCustomerEmail(),
            "Order Confirmation",
            "Your order total is: " + order.getTotal()
    );
}

// Utilizzo: side effects espliciti e separati
public void processOrder(Order order) {
    Order discounted = applyDiscount(order, new BigDecimal("0.1")); // no side effect
    orderRepository.save(discounted);  // side effect dichiarato
    sendEmailNotification(discounted); // side effect dichiarato
}
```

`applyDiscount` non modifica l'ordine originale ma restituisce un nuovo oggetto. `sendEmailNotification` e `save()` hanno side effect, ma i loro nomi lo dichiarano. Non ci sono sorprese.

### ❌ Cattivo esempio

```java
// Side effect nascosto: modifica l'input senza dichiararlo
public boolean isValidCustomer(Customer customer) {
    if (customer.getEmail() != null) {
        customer.setLastValidated(LocalDate.now()); // side effect nascosto!
        return true;
    }
    return false;
}

// Side effect nascosto in una query
public User getUser(Long id) {
    User user = userRepository.findById(id).orElse(null);
    if (user != null) {
        accessLogger.logAccess(id); // side effect nascosto in una getter!
    }
    return user;
}

// Utilizzo: chi chiama si aspetta una query, invece...
if (isValidCustomer(customer)) {
    // customer è stato modificato! Impossibile saperlo senza leggere l'implementazione
}
```

`isValidCustomer` fa sembrare di essere una query (restituisce boolean), ma modifica il customer. `getUser` si presenta come una semplice query ma scrive log. Entrambi violano il principio e rendono il debugging difficile.

## Checklist

- [ ] La funzione non modifica parametri di input
- [ ] Se la funzione modifica lo stato, il nome lo dichiara esplicitamente
- [ ] Non ci sono output arguments
- [ ] Le query non producono side effect
- [ ] I side effect sono concentrati ai confini del sistema
- [ ] Se la funzione ha side effect, è chiaramente un comando

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[command-query-separation|Command Query Separation]] | complementary | CQS aiuta a prevenire side effect nelle query |
| [[do-one-thing|Do One Thing]] | prerequisite | Side effect indicano che una funzione fa più di una cosa |
| [[small-functions|Small Functions]] | related | Funzioni piccole rendono i side effect più facili da individuare |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | Ch. 3 | p. 43-74 | Functions — Side Effects e Output Arguments |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
