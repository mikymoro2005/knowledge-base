---
dg-publish: true
graph-id: "error-handling"
category: "security"
tags: [security, clean-code]
created: 2026-06-29
---

# Gestione degli Errori (Error Handling)

> **Categoria**: security
> **Priorità**: HIGH
> **ID Grafo**: `error-handling`

---

## Descrizione

La gestione degli errori è un aspetto fondamentale della qualità del codice. Usare eccezioni invece di codici di ritorno, scrivere prima il blocco try-catch-finally per definire il perimetro dell'operazione, usare eccezioni unchecked (quelle checked violano l'Open-Closed Principle), fornire contesto con ogni eccezione, definire classi di eccezione in base alle esigenze di chi le cattura. Non restituire mai null (restituire una lista vuota o lanciare un'eccezione). Non passare mai null come argomento. Usare il Special Case Pattern per gestire i casi default/null.

## Quando usarlo

- In ogni metodo che può fallire, per separare la logica di errore dalla logica principale
- Quando si scrivono API o librerie destinate ad altri sviluppatori
- In tutti i punti in cui si ricevono input esterni (richieste HTTP, file, database)
- Quando si gestiscono operazioni che possono fallire in modi prevedibili (file I/O, rete, validazione)
- Quando si vuole eliminare la proliferazione di controlli `if (result == null)` nel codice

## Quando NON usarlo

- In contesti con performance estremamente critiche dove il costo di creare uno stack trace è inaccettabile (es. sistemi embedded, real-time)
- In flussi di controllo normali e prevedibili (es. fine di una ricerca) — preferire Optional o Special Case Pattern
- Quando si lavora con codice legacy che usa codici di ritorno e non può essere rifattorizzato subito
- In hot path di loop stretti dove milioni di iterazioni potrebbero essere impattate

## Vantaggi

- Separa la logica di errore dalla logica principale, migliorando la leggibilità
- Elimina la necessità di controllare codici di ritorno a ogni chiamata
- Propaga automaticamente l'errore attraverso la call stack fino al gestore appropriato
- Permette di raggruppare la gestione degli errori in un unico punto
- Le eccezioni checked preservano le firme dei metodi e la tipizzazione
- Il Special Case Pattern elimina la necessità di controlli null a cascata

## Svantaggi

- Le eccezioni checked violano OCP: aggiungere una nuova eccezione checked forza la modifica di tutti i chiamanti
- L'overhead di creazione dello stack trace può essere significativo in loop stretti
- Un uso eccessivo può mascherare errori di design
- Le eccezioni non devono essere usate per il flusso di controllo normale
- Può portare a try-catch troppo grandi che inghiottono eccezioni

## Regole

1. Usare eccezioni invece di codici di ritorno — i codici di ritorno obbligano il chiamante a gestire l'errore immediatamente
2. Scrivere il blocco try-catch-finally per primo — definisce il perimetro dell'operazione e cosa costituisce successo/fallimento
3. Usare eccezioni unchecked (RuntimeException) — le eccezioni checked violano l'Open-Closed Principle
4. Fornire contesto con ogni eccezione — messaggio che descrive cosa è fallito e perché
5. Definire classi di eccezione in base a come il chiamante vuole catturarle, non in base a dove si verificano
6. Non restituire mai null — restituire una lista vuota, un oggetto Special Case, o lanciare un'eccezione
7. Non passare mai null come argomento — proibire esplicitamente i parametri null è meglio che difendersi da essi
8. Special Case Pattern: creare una classe che incapsula il comportamento default invece di restituire null

## Best Practices

- Scrivere prima il test che definisce il comportamento desiderato in caso di errore
- Usare messaggi di errore descrittivi che includano lo stato del sistema al momento del fallimento
- Catturare eccezioni specifiche, mai `Exception` generico
- Documentare le eccezioni unchecked con `@throws` nei commenti JavaDoc
- Preferire Optional per valori opzionali (Java 8+) o lo Special Case Pattern
- Creare una classe `Result` o `Either` per operazioni che possono fallire in modo prevedibile
- Mantenere i blocchi try-catch piccoli e focalizzati su una singola operazione

## Errori comuni

- Restituire `null` invece di una lista vuota, costringendo il chiamante a controlli difensivi
- Catturare eccezioni e non fare nulla (empty catch block) — il silenzio nasconde bug
- Usare eccezioni checked che forzano la modifica di tutti i chiamanti quando cambia il tipo di eccezione
- Mischiare logica di business con gestione degli errori nello stesso metodo
- Definire una singola classe di eccezione per tutto il sistema invece di classi specializzate
- Restituire codici di errore interi o stringhe invece di eccezioni
- Passare null come argomento e difendersi con `if (arg == null)` all'interno del metodo

## Esempi

### ✅ Buon esempio

```java
// Uso di eccezioni unchecked invece di codici di ritorno
// Definizione di classi di eccezione per come il chiamante vuole catturarle
public class OrderService {

    public void shipOrder(Order order) {
        try {
            validateOrder(order);
            Payment payment = processPayment(order);
            ShippingLabel label = generateShippingLabel(payment);
            dispatchOrder(label);
        } catch (OrderValidationException e) {
            logger.warn("Order validation failed: {}", e.getMessage());
            throw new ShipmentFailedException("Cannot ship invalid order", e);
        } catch (PaymentException e) {
            logger.error("Payment processing failed for order {}: {}", order.getId(), e.getMessage());
            throw new ShipmentFailedException("Payment failed, cannot ship", e);
        }
    }

    private void validateOrder(Order order) {
        if (order == null) {
            throw new IllegalArgumentException("Order must not be null");
        }
        if (!order.hasValidItems()) {
            throw new OrderValidationException("Order " + order.getId() + " has no valid items");
        }
    }

    private Payment processPayment(Order order) {
        // ...
    }

    private ShippingLabel generateShippingLabel(Payment payment) {
        // ...
    }

    private void dispatchOrder(ShippingLabel label) {
        // ...
    }

    // Special Case Pattern per utenti anonimi
    public Customer findCustomer(String id) {
        Customer customer = repository.findById(id);
        return customer != null ? customer : new AnonymousCustomer();
    }
}
```

Ogni eccezione fornisce contesto (order ID, motivo del fallimento). Le classi di eccezione sono definite per come il chiamante vuole catturarle (`OrderValidationException`, `PaymentException`). Try-catch-finally definisce il perimetro: inside try = operazione, catch = gestione errori specifici.

### ❌ Cattivo esempio

```java
// Uso di codici di ritorno, null, eccezioni checked, nessun contesto
public class BadOrderProcessor {

    // Codice di ritorno invece di eccezione
    public int processOrder(Order order) throws Exception {
        if (order == null) {
            return -1;  // codice di errore magico
        }
        if (!order.hasValidItems()) {
            return -2;  // altro codice magico
        }
        // ...
        return 0;  // successo
    }

    // Restituisce null
    public Customer findCustomer(String id) throws Exception {
        Customer customer = repository.findById(id);
        if (customer == null) {
            return null;  // il chiamante deve controllare!
        }
        return customer;
    }

    // Passa null come argomento
    public void sendEmail(Customer customer, String message) {
        if (customer == null) {  // difesa dal null
            // boh, non inviamo email? logghiamo?
        }
        // ...
    }
}

// Il cliente è costretto a controllare i codici di ritorno
public class Client {
    public void doWork() {
        BadOrderProcessor p = new BadOrderProcessor();
        int result = p.processOrder(null);
        if (result != 0) {
            // Cosa significa result? -1? -2? Serve documentazione!
        }

        Customer c = p.findCustomer("123");
        if (c == null) {  // controllo difensivo obbligato
            // Cosa fare? Creare un customer default?
        }
    }
}
```

I codici di ritorno obbligano il chiamante a controlli a cascata, mescolando la logica di errore con quella principale. I valori magici (-1, -2) non dicono nulla sul problema. Restituire null forza ogni chiamante a un controllo difensivo. Passare null e difendersi internamente nasconde il problema alla fonte.

## Checklist

- [ ] Il metodo usa eccezioni, non codici di ritorno
- [ ] Il blocco try-catch-finally è scritto per primo per definire il perimetro dell'operazione
- [ ] Le eccezioni sono unchecked (RuntimeException)
- [ ] Ogni eccezione fornisce contesto (messaggio descrittivo, stato del sistema)
- [ ] Le classi di eccezione sono definite per come il chiamante vuole catturarle
- [ ] Nessun metodo restituisce null (usa Optional, Special Case Pattern, o lista vuota)
- [ ] Nessun metodo accetta null come argomento (usa Objects.requireNonNull o annotation @NonNull)
- [ ] I blocchi catch non sono mai vuoti
- [ ] Il Special Case Pattern è usato per gestire casi default/null

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[small-functions|Small Functions]] | complementary | Funzioni piccole rendono la gestione degli errori più mirata |
| [[do-one-thing|Do One Thing]] | complementary | Un metodo deve fare una cosa sola, incluso gestire errori al livello giusto |
| [[clean-tests|Clean Tests]] | related | I test devono verificare anche i casi di errore |
| [[unit-tests|Unit Tests]] | related | Scrivere test che definiscono il comportamento in caso di errore |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | Ch. 7 | p. 101-116 | Error Handling — eccezioni, null, Special Case Pattern |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
