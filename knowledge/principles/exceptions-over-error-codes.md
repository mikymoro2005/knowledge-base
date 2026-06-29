---
dg-publish: true
graph-id: "exceptions-over-error-codes"
category: "principle"
tags: [principle, clean-code]
created: 2026-06-29
---

# Exceptions Over Error Codes

> **Categoria**: principle
> **Priorità**: CRITICAL
> **ID Grafo**: `exceptions-over-error-codes`

---

## Descrizione

Preferire le eccezioni alla restituzione di codici di errore dalle funzioni. I codici di errore creano strutture if/else profondamente annidate e obbligano il chiamante a gestire l'errore immediatamente. Le eccezioni separano il percorso felice dal percorso di errore, migliorando la leggibilità e la manutenibilità del codice.

## Quando usarlo

- In tutti i nuovi sviluppi Java, C#, Python e linguaggi con supporto nativo alle eccezioni
- Quando si scrivono API pubbliche che devono comunicare condizioni di errore
- In operazioni che possono fallire per ragioni al di fuori del controllo (I/O, rete, database)
- Per separare la logica di business dalla gestione degli errori
- Nei confini del sistema (boundary) dove gli errori esterni devono essere tradotti in eccezioni del dominio

## Quando NON usarlo

- In sistemi embedded o real-time dove il costo delle eccezioni è problematico
- In linguaggi che non supportano eccezioni (C, linguaggi a basso livello)
- Per condizioni che fanno parte del flusso normale del programma (es. `NoSuchElementException` ricercabile dovrebbe essere opzionale)
- Per micro-ottimizzazioni in loop interni critici per le performance
- Quando si lavora con codice legacy che usa codici di errore e non può essere rifattorizzato immediatamente

## Vantaggi

- Separa il percorso felice dal percorso di errore
- Elimina strutture if/else profondamente annidate
- Propagazione automatica dell'errore lungo la call stack
- Il chiamante può scegliere a che livello gestire l'errore
- Migliore leggibilità e manutenibilità del codice
- Riduzione dell'accoppiamento tra chiamante e chiamato

## Svantaggi

- Le eccezioni hanno un costo in termini di performance (stack trace, unwinding)
- Possono nascondere errori se usate in modo improprio (eccezioni silenziose)
- Rischio di abusare delle eccezioni per controllo di flusso
- Possono rendere difficile ragionare sullo stato del programma
- Stack trace può esporre dettagli implementativi interni
- Le eccezioni controllate (checked) in Java possono portare a codice verbose

## Regole

1. Preferire eccezioni a codici di errore per condizioni anomale
2. Non usare eccezioni per controllo di flusso — è un anti-pattern
3. Estrarre i blocchi try/catch in funzioni dedicate — una funzione con try non dovrebbe avere altro dopo catch/finally
4. La gestione degli errori è una cosa sola: una funzione fa O gestione errori O logica di business, non entrambe
5. L'enum di errore è un magnete di dipendenze — ogni modulo deve conoscerlo
6. Scrivere eccezioni significative con messaggi che spieghino il contesto dell'errore
7. Non ingoiare eccezioni (catch vuoto o log + continua senza gestione reale)

## Best Practices

- Creare eccezioni personalizzate per il dominio (es. `OrderNotFoundException` invece di generiche `Exception`)
- Catturare eccezioni al livello appropriato — non catturare troppo presto né troppo tardi
- Usare il pattern `try-do-close` per risorse che necessitano cleanup (try-with-resources in Java)
- Documentare le eccezioni lanciate da ogni metodo pubblico (Javadoc `@throws`)
- Mantenere i blocchi try piccoli — idealmente una singola operazione
- Convertire eccezioni di basso livello in eccezioni del dominio ai confini del sistema
- Preferire eccezioni unchecked (RuntimeException) per errori del programma, checked per errori recuperabili

## Errori comuni

- Catturare `Exception` o `Throwable` genericamente (troppo ampio)
- Catturare un'eccezione e non fare nulla (catch silenzioso)
- Lanciare eccezioni generiche come `Exception` o `RuntimeException`
- Usare eccezioni per condizioni perfettamente normali (es. fine di un iteratore)
- Avere funzioni che mescolano logica di business e gestione errori
- Annidare profondamente try/catch l'uno dentro l'altro
- Usare codici di errore in API moderne

## Esempi

### ✅ Buon esempio — Eccezioni invece di codici di errore

```java
public class AccountService {

    public void withdraw(String accountId, BigDecimal amount) {
        Account account = accountRepository.findById(accountId)
            .orElseThrow(() -> new AccountNotFoundException("Account not found: " + accountId));

        account.withdraw(amount);
        accountRepository.save(account);
    }
}

public class Account {
    private BigDecimal balance;

    public void withdraw(BigDecimal amount) {
        if (amount.compareTo(BigDecimal.ZERO) <= 0) {
            throw new IllegalArgumentException("Withdrawal amount must be positive");
        }
        if (amount.compareTo(balance) > 0) {
            throw new InsufficientFundsException(
                "Insufficient funds: required " + amount + ", available " + balance
            );
        }
        balance = balance.subtract(amount);
    }
}
```

Il percorso felice (`withdraw`) è lineare e leggibile. Le condizioni di errore sono gestite tramite eccezioni specifiche del dominio.

### ✅ Buon esempio — Blocco try/catch estratto in funzione dedicata

```java
public class FileProcessor {

    public void processFile(String path) {
        try {
            String content = readFile(path);
            processContent(content);
        } catch (IOException e) {
            throw new FileProcessingException("Failed to process file: " + path, e);
        }
    }

    private String readFile(String path) throws IOException {
        return Files.readString(Path.of(path));
    }
}
```

Il blocco try contiene solo la chiamata a `readFile`, la logica di processing è separata. La funzione `processFile` si occupa solo della gestione dell'errore e del coordinamento.

### ❌ Cattivo esempio — Codici di errore

```java
public class PaymentProcessor {

    public int processPayment(Order order, PaymentDetails details) {
        int validationResult = validateOrder(order);
        if (validationResult != 0) {
            return validationResult;
        }

        int authResult = authorizePayment(details);
        if (authResult != 0) {
            if (authResult == 1) {
                logError("Card declined");
                return 1;
            } else if (authResult == 2) {
                logError("Insufficient funds");
                return 2;
            } else {
                logError("Authorization failed: " + authResult);
                return 3;
            }
        }

        int chargeResult = chargeCustomer(details);
        if (chargeResult != 0) {
            // nested error handling...
            return 4;
        }

        return 0; // success
    }

    private int validateOrder(Order order) {
        if (order == null) return -1;
        if (order.getTotal().compareTo(BigDecimal.ZERO) <= 0) return -2;
        return 0;
    }
}
```

Codici di errore creano annidamenti profondi, il chiamante deve ricordare il significato di ogni codice, e la logica di business è mescolata con la gestione degli errori. L'enum di errori sarebbe un magnete di dipendenze.

### ❌ Cattivo esempio — Eccezioni per controllo di flusso

```java
public class UserFinder {

    public User findUser(String id) {
        try {
            return database.query("SELECT * FROM users WHERE id = ?", id);
        } catch (RecordNotFoundException e) {
            return null;
        }
    }
}

public class UserRegistration {
    public void register(String email) {
        try {
            findUserByEmail(email);
            throw new RuntimeException("User already exists");
        } catch (RecordNotFoundException e) {
            // user doesn't exist, proceed with registration
            createUser(email);
        }
    }
}
```

Le eccezioni sono usate per controllo di flusso invece che per condizioni anomale. Meglio usare `Optional<User>` e verificare con `ifPresent`.

## Checklist

- [ ] Le funzioni lanciano eccezioni invece di restituire codici di errore?
- [ ] I blocchi try/catch sono estratti in funzioni dedicate?
- [ ] Le eccezioni sono specifiche del dominio e significative?
- [ ] I messaggi di errore contengono contesto utile per il debugging?
- [ ] Le eccezioni non sono usate per controllo di flusso?
- [ ] Ogni catch gestisce effettivamente l'errore (nessun catch silenzioso)?
- [ ] Le risorse sono chiuse correttamente (try-with-resources)?
- [ ] Le eccezioni checked sono gestite o propagate esplicitamente?
- [ ] L'enum di errore è stato eliminato?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|SRP]] | correlato | Try/catch functions rispettano SRP separando error handling |
| [[function-arguments|Function Arguments]] | correlato | Funzioni compatte con pochi argomenti e eccezioni |
| [[law-of-demeter|Law of Demeter]] | correlato | Le eccezioni non violano Law of Demeter |
| [[switch-polymorphism|Switch/Polymorphism]] | correlato | Error code enum sostituito con eccezioni polimorfiche |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 3 | 46-50 | Prefer exceptions to returning error codes |
| Clean Code | 3 | 47 | Extract try/catch blocks into their own functions |
| Clean Code | 3 | 48 | Error handling is one thing |
| Clean Code | 3 | 49 | The Error enum is a dependency magnet |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
