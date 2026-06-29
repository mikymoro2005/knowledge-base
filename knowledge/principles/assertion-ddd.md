---
dg-publish: true
graph-id: "assertion-ddd"
category: "principle"
tags: [principle, domain-driven-design]
created: 2026-06-29
---

# Assertions (DDD)

> **Categoria**: principle
> **Priorita**: HIGH
> **ID Grafo**: `principle/assertion-ddd`

---

## Descrizione

Pratica di rendere espliciti gli effetti collaterali e le garanzie delle operazioni attraverso post-conditions, pre-conditions e invarianti dichiarate nel codice o nella documentazione. Una asserzione dichiara formalmente cosa un'operazione garantisce al termine della sua esecuzione, permettendo di ragionare sul comportamento del sistema senza dover leggere l'implementazione completa. Complementa il principio delle Side-Effect-Free Function: dove una funzione pura non ha side-effect, le assertion dichiarano esplicitamente i side-effect che le operazioni impure producono. Le pre-conditions stabiliscono cosa il chiamante deve garantire, le post-conditions cosa l'implementazione garantisce.

## Quando usarlo

- In operazioni che modificano lo stato delle Entity del dominio
- Per documentare e verificare contratti tra servizi e client
- In combinazione con Design by Contract (DbC) per specifiche formali
- Quando un metodo ha side-effect che devono essere compresi dal chiamante
- In operazioni dove l'invariante di classe deve essere preservata
- Per rendere espliciti i vincoli transazionali e di consistenza del dominio

## Quando NON usarlo

- In funzioni side-effect-free dove il contratto e' gia' implicito nel tipo di ritorno
- In contesti dove le assertion causerebbero overhead di performance inaccettabile in produzione
- Quando le pre/post-conditions sono gia' sufficientemente espresse dal sistema di tipi
- In operazioni banali dove il comportamento e' ovvio dal nome (Intention-Revealing Interface)

## Vantaggi

- Rende esplicito il contratto di ogni operazione, riducendo ambiguita'
- Facilita il debugging perche' le violazioni delle assertion vengono scoperte presto
- Documenta automaticamente i side-effect che altrimenti rimarrebbero impliciti
- Permette il refactoring sicuro perche' il contratto viene verificato automaticamente
- Migliora la qualita' del design costringendo a pensare a cosa l'operazione garantisce

## Svantaggi

- Puo' aggiungere complessita' e verbosita' al codice se usato eccessivamente
- Le assertion in produzione possono avere impatto sulle performance
- Non tutti i linguaggi supportano nativamente Design by Contract
- Richiede disciplina per mantenere le assertion aggiornate con il codice

## Regole

1. Ogni operazione con side-effect deve dichiarare esplicitamente la sua post-condition
2. Le pre-conditions devono essere verificate all'inizio del metodo (fail-fast)
3. Le invarianti di classe devono essere preservate da ogni operazione pubblica
4. Le assertion non devono mai alterare lo stato del sistema (devono essere side-effect-free)

## Best Practices

- Utilizzare il meccanismo di assertion del linguaggio (assert in Java, require/ensure in altri)
- Documentare pre/post-conditions con annotazioni Java Doc o framework come Bean Validation
- Separare le assertion di sviluppo (attive in test/QA) da quelle di produzione
- Utilizzare le assertion per documentare vincoli di dominio che non possono essere espressi dal sistema di tipi
- Combinare le assertion con test unitari per verificare i contratti
- Preferire eccezioni di dominio specifiche per violazioni di pre-conditions critiche

## Errori comuni

- Utilizzare le assertion solo per validazione tecnica (null check) trascurando le invarianti di dominio
- Scrivere assertion che non vengono mai testate o verificate
- Affidarsi alle assertion per controllare input utente invece di usare validazione esplicita
- Dimenticare di aggiornare le post-conditions quando l'implementazione cambia
- Mischiare assertion di debugging con logica di business

## Esempi

### Buon esempio

```java
public class Account {
    private Money balance;

    public Account(Money initialBalance) {
        this.balance = initialBalance;
    }

    /**
     * Preleva un importo dal conto.
     *
     * @pre amount.isGreaterThan(Money.ZERO)
     * @pre amount.isLessThanOrEqual(this.balance)
     *
     * @post this.balance.equals(old.balance.subtract(amount))
     */
    public void withdraw(Money amount) {
        // Pre-conditions: verifica esplicita fail-fast
        if (amount.isLessThanOrEqual(Money.ZERO)) {
            throw new IllegalArgumentException("Withdrawal amount must be positive");
        }
        if (amount.isGreaterThan(this.balance)) {
            throw new InsufficientFundsException(this.balance, amount);
        }

        Money oldBalance = this.balance;
        this.balance = this.balance.subtract(amount);

        // Post-condition: verifica che il contratto sia stato rispettato
        assert this.balance.equals(oldBalance.subtract(amount))
            : "Post-condition violated: balance should equal old.balance - amount";
    }

    // Invariante di classe: il bilancio non deve mai essere negativo
    private void checkInvariant() {
        assert this.balance.isGreaterThanOrEqual(Money.ZERO)
            : "Invariant violated: balance must never be negative";
    }
}
```

Spiegazione: il metodo `withdraw()` dichiara esplicitamente pre-conditions (l'importo deve essere positivo e non superiore al saldo) e post-condition (il nuovo saldo e' uguale al vecchio saldo meno l'importo). L'invariante di classe garantisce che il bilancio non scenda mai sotto zero. Il chiamante sa esattamente cosa aspettarsi.

### Cattivo esempio

```java
public class Account {
    private Money balance;

    public void withdraw(Money amount) {
        // Side-effect implicito: modifica balance senza dichiararlo
        this.balance = this.balance.subtract(amount);
        // Nessuna pre-condition, nessuna post-condition
        // Se amount e' negativo, il saldo aumenta -- comportamento non documentato
    }

    public Money getBalance() {
        return this.balance;
    }
}

// Cliente: costretto a indovinare il contratto
public class BankingService {
    private Account account;

    public void processWithdrawal() {
        // Non sa se withdraw() fallisce per saldo insufficiente
        // Non sa se amount negativo e' gestito
        // Deve leggere l'implementazione di withdraw() per capire
        account.withdraw(new Money(new BigDecimal("100.00"), Currency.getInstance("USD")));
    }
}
```

Spiegazione: `withdraw()` non dichiara ne' pre-conditions ne' post-conditions. Il side-effect (modifica di balance) e' implicito. Il chiamante non sa se ricevera' un'eccezione, se amount negativo e' consentito, o quale sia lo stato finale del conto. L'unico modo e' leggere l'implementazione.

## Checklist

- [ ] Ogni metodo pubblico con side-effect ha pre-conditions e post-conditions documentate
- [ ] Le pre-conditions sono verificate all'inizio del metodo (fail-fast)
- [ ] Le invarianti di classe sono preservate da ogni operazione pubblica
- [ ] Le assertion non modificano lo stato del sistema
- [ ] Eccezioni di dominio specifiche sono usate per violazioni di pre-conditions critiche
- [ ] Le post-conditions sono aggiornate quando l'implementazione cambia

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[side-effect-free-function|Side-Effect-Free Function]] | complementare | Le funzioni pure non richiedono assertion; le impure le richiedono |
| [[intention-revealing-interface|Intention-Revealing Interface]] | correlato | I nomi rivelano l'intenzione; le assertion confermano il contratto |
| [[conceptual-contours|Conceptual Contours]] | correlato | I contorni naturali del dominio delimitano dove applicare le assertion |
| [[standalone-classes|Standalone Classes]] | correlato | Classi con poche dipendenze hanno assertion piu' facili da verificare |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans, 2003) | 10 | 254-257 | Sezione "Assertions" - rendere espliciti i side-effect tramite contratti |
| Domain-Driven Design (Evans, 2003) | 10 | 256 | Esempio di pre/post-conditions applicate a operazioni di dominio |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
