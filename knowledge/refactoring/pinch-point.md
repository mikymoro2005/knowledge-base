---
dg-publish: true
graph-id: "pinch-point"
category: "refactoring"
tags: [refactoring]
created: 2026-06-29
---

# Pinch Point

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `pinch-point`

---

## Descrizione

A narrow place in an effect graph where you can write tests to cover many code paths. Encapsulation boundaries are natural pinch points. Testing at pinch points gives high coverage with few tests.

## Quando usarlo

See .md

## Quando NON usarlo

See .md

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
// Pinch Point: metodo dove convergono molti flussi -> testarlo copre tanti casi
public class BankAccount {
    // Pinch Point: TUTTE le operazioni passano da applyTransaction()
    private synchronized void applyTransaction(Transaction tx) {
        balance += tx.getSignedAmount();
        transactionLog.add(tx);
        if (balance < 0 && !tx.isOverdraftAllowed())
            throw new InsufficientFundsException();
    }
    public void deposit(Money a)  { applyTransaction(new Deposit(a)); }
    public void withdraw(Money a) { applyTransaction(new Withdrawal(a)); }
    public void transfer(Money a, Account to) { applyTransaction(new Transfer(a, to)); }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: logica duplicata in 3 metodi -> 3 posti da testare e mantenere
public class BrokenBankAccount {
    public void deposit(Money a) {
        balance += a.value;  // logica 1
        if (balance < 0) throw new InsufficientFundsException();  // duplicata
    }
    public void withdraw(Money a) {
        balance -= a.value;  // stessa logica, altro posto
        if (balance < 0) throw new InsufficientFundsException();  // duplicata
    }
}
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Working Effectively with Legacy Code (Feathers) |  | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
