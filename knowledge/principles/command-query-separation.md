---
dg-publish: true
graph-id: "command-query-separation"
category: "principle"
tags: [principle, clean-code]
created: 2026-06-29
---

# Command Query Separation

> **Categoria**: principle
> **Priorità**: HIGH
> **ID Grafo**: `command-query-separation`

---

## Descrizione

Le funzioni devono fare qualcosa (comando) o rispondere a qualcosa (query), ma non entrambe. Un comando cambia lo stato del sistema. Una query restituisce dati senza effetti collaterali. Mescolare i due ruoli crea confusione, come nel caso emblematico di `if (set("username", "unclebob"))` dove non si capisce se `set` modifica lo stato o verifica un valore.

## Quando usarlo

- In ogni progettazione di API e interfacce pubbliche
- Quando si progettano metodi di dominio e service layer
- In codebase dove la prevedibilità del comportamento è critica
- In contesti di programmazione funzionale dove le funzioni pure sono il pattern dominante
- Durante il refactoring di metodi che restituiscono un valore E modificano lo stato

## Quando NON usarlo

- In implementazioni di stack o collezioni dove pop() è intrinsecamente un comando che restituisce un valore (eccezione consolidata)
- In linguaggi e framework dove il pattern è accettato e documentato (es. Iterator.next() in Java)
- In operazioni atomiche di database dove INSERT ... RETURNING è necessario per performance
- In contesti dove la convenzione del linguaggio prevede esplicitamente il comportamento ibrido

## Vantaggi

- Chiarezza semantica: il nome del metodo dice esattamente cosa fa
- Prevedibilità: chiamare una query non modifica lo stato del sistema
- Testabilità: le query sono pure e facili da testare in isolamento
- Manutenibilità: modificare un comando non influisce sulle query
- Composizionalità: le query possono essere combinate senza timore di side effect
- Leggibilità: `if (isValid(user))` è chiaro, `if (validate(user))` è ambiguo

## Svantaggi

- Può portare a race condition in contesti concorrenti (tell-dont-ask è spesso preferibile in DDD)
- Richiede più metodi per operazioni che potrebbero essere combinate
- Può sembrare artificioso in operazioni semplici dove comando e query sono strettamente accoppiate
- Aumenta il numero di metodi nelle interfacce

## Regole

1. Un metodo non deve mai restituire un valore E modificare lo stato allo stesso tempo
2. Un comando cambia lo stato e non restituisce valore (void)
3. Una query restituisce un valore e non modifica lo stato (nessun side effect)
4. Se un metodo deve fare entrambe le cose, separarlo in due metodi distinti
5. I nomi dei comandi dovrebbero essere verbi imperativi (`save`, `delete`, `update`)
6. I nomi delle query dovrebbero essere domande o descrizioni (`isValid`, `getTotal`, `findById`)

## Best Practices

- Preferire nomi di query che iniziano con `is`, `has`, `can`, `get`, `find`, `exists`
- Preferire nomi di comandi che sono verbi imperativi: `save`, `delete`, `update`, `send`
- Quando una query è costosa, documentare la complessità ma non mescolarla con un comando
- Se un comando ha bisogno di restituire un valore di conferma, usare eccezioni o tipi risultato (es. `Result<T>`)
- Applicare CQS anche a metodi privati per coerenza interna

## Errori comuni

- Metodi che modificano lo stato e restituiscono un booleano di successo/fallimento
- Metodi di validazione che modificano l'oggetto validato (es. `validate()` che normalizza i dati)
- `if (delete(id))` — `delete` è un comando, non dovrebbe restituire nulla
- Usare parametri di output (es. `void findUser(int id, User out)` ) per eludere CQS
- Metodi `save()` che restituiscono l'entità salvata con ID generato — separare in `save()` e `getId()`

## Esempi

### ✅ Buon esempio

```java
// Query: non modifica lo stato, restituisce un valore
public boolean isEligibleForDiscount(Customer customer) {
    return customer.getTotalOrders() > 10
            && customer.getAccountAge().toDays() > 365;
}

// Command: modifica lo stato, non restituisce valore
public void applyDiscount(Customer customer, BigDecimal amount) {
    customer.setDiscount(amount);
    customerRepository.save(customer);
}

// Query: non modifica lo stato
public Customer findById(Long id) {
    return customerRepository.findById(id)
            .orElseThrow(() -> new CustomerNotFoundException(id));
}

// Utilizzo: query e comandi separati
public void processOrder(Order order) {
    Customer customer = findById(order.getCustomerId());  // query
    if (isEligibleForDiscount(customer)) {                // query
        applyDiscount(customer, new BigDecimal("0.1"));   // command
    }
}
```

Le query (`isEligibleForDiscount`, `findById`) non modificano lo stato. I comandi (`applyDiscount`) non restituiscono valori. Il codice è prevedibile e facile da leggere.

### ❌ Cattivo esempio

```java
// Command e Query mescolati: modifica lo stato E restituisce un valore
public boolean validateAndSave(Customer customer) {
    if (customer.getEmail() == null) {
        return false; // fallimento validazione
    }
    customer.setLastValidated(LocalDate.now()); // side effect nascosto
    customerRepository.save(customer);           // side effect
    return true;                                 // "successo" — ma è query o comando?
}

// Utilizzo ambiguo
if (validateAndSave(customer)) { // Non si capisce: valida? salva? entrambi?
    sendConfirmation(customer);
}
```

`validateAndSave` modifica lo stato (`setLastValidated`, `save`) e restituisce un valore (`boolean`). Chi chiama non capisce se `true` significa "validazione passata", "salvataggio riuscito" o entrambi. Il nome stesso (`validateAndSave`) ammette che fa due cose.

## Checklist

- [ ] Ogni metodo è classificabile come comando (void) o query (nessun side effect)
- [ ] Nessun comando restituisce un valore diverso da void
- [ ] Nessuna query modifica lo stato del sistema
- [ ] I nomi dei comandi sono verbi imperativi
- [ ] I nomi delle query iniziano con `is`/`has`/`can`/`get`/`find`
- [ ] Non ci sono parametri di output che aggirano il principio

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[do-one-thing|Do One Thing]] | prerequisite | CQS è un'applicazione specifica del Do One Thing |
| [[no-side-effects|No Side Effects]] | complementary | Le query non devono avere side effect |
| [[small-functions|Small Functions]] | related | CQS aiuta a mantenere le funzioni piccole e focalizzate |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | Ch. 3 | p. 43-74 | Functions — Command Query Separation |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
