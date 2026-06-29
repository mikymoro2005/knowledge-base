---
dg-publish: true
graph-id: "data-object-anti-symmetry"
category: "architecture"
tags: [architecture, clean-code]
created: 2026-06-29
---

# Data Object Anti-Symmetry

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `data-object-anti-symmetry`

---

## Descrizione

Esiste un'anti-simmetria fondamentale tra oggetti e strutture dati. Gli oggetti nascondono i dati dietro astrazioni e espongono comportamenti. Le strutture dati espongono i dati e non hanno comportamenti rilevanti. Il codice procedurale rende facile aggiungere nuove funzioni ma difficile aggiungere nuovi tipi. Il codice orientato agli oggetti rende facile aggiungere nuovi tipi ma difficile aggiungere nuove funzioni. La scelta tra i due approcci dipende da cosa cambia più frequentemente nel sistema.

## Quando usarlo

- Quando si progetta l'architettura di un nuovo sistema e si devono decidere i confini tra moduli
- Quando si analizza cosa cambia più frequentemente: tipi o funzioni
- Per modellare entità del dominio con comportamenti come oggetti (classi con metodi)
- Per modellare pure strutture dati (DTO, messaggi, record) con dati esposti
- Nei confini del sistema dove i dati attraversano layer (boundary)

## Quando NON usarlo

- In linguaggi puramente funzionali dove il concetto di oggetto non esiste
- In sistemi dove entrambe le dimensioni cambiano con la stessa frequenza
- Quando si cerca di mischiare oggetti e strutture dati nella stessa entità
- In contesti dove la performance richiede accesso diretto ai dati (es. calcolo scientifico)
- Quando si usano librerie che richiedono specificamente un approccio (es. JSON serialization)

## Vantaggi

- Guida la scelta architetturale in base a cio che cambia
- Gli oggetti proteggono l'integrita dei dati tramite comportamenti
- Le strutture dati sono facili da serializzare, validare e trasformare
- Il codice procedurale su strutture dati e semplice e prevedibile
- Il codice OO con oggetti e estensibile per nuove varianti
- Riduce l'impatto dei cambiamenti: chi cambia spesso determina la scelta

## Svantaggi

- Non sempre e ovvio classificare un'entita come oggetto o struttura dati
- Ibridi (oggetti con getter/setter pubblici) soffrono di entrambi i mondi
- Richiede disciplina per non introdurre comportamenti in strutture dati
- Il codice procedurale puo diventare dispersivo senza incapsulamento
- Il codice OO puo diventare complesso con troppa indirezione

## Regole

1. Oggetti nascondono dati dietro astrazioni e espongono comportamenti
2. Strutture dati espongono dati e non hanno comportamenti significativi
3. Non creare ibridi: oggetti con getter/setter pubblici che espongono dati nudi
4. Scegliere l'approccio in base a cosa cambia piu spesso:
   - Se cambiano spesso le funzioni: preferire procedure code su data structures
   - Se cambiano spesso i tipi: preferire object-oriented code con polimorfismo
5. Nei confini del sistema, usare strutture dati per i messaggi che attraversano i layer

## Best Practices

- Usare DTO (Data Transfer Object) come pure strutture dati per la serializzazione
- Usare classi del dominio come veri oggetti con comportamenti e invarianti
- Nei boundary del sistema, tradurre oggetti del dominio in DTO e viceversa
- Non aggiungere metodi "utility" a strutture dati — usare classi separati (Visitor pattern)
- Quando sia funzioni che tipi cambiano, considerare il Visitor pattern
- Preferire Record/POJO per strutture dati, classi con metodi per oggetti
- Documentare esplicitamente quando una classe e una struttura dati (es. suffisso DTO, Request, Response)

## Errori comuni

- Creare ibridi: oggetti con getter/setter che espongono dati ma hanno anche metodi di business
- Mettere logica di business in DTO (trasformare strutture dati in pseudo-oggetti)
- Aggiungere getter/setter a oggetti solo per "rispettare JavaBean conventions"
- Non tradurre oggetti in DTO ai confini del sistema, esponendo dettagli interni
- Usare getter che restituiscono riferimenti mutabili a dati interni
- Credere che incapsulamento significhi solo mettere getter/setter sui campi privati

## Esempi

### ✅ Buon esempio — Oggetto puro (nasconde dati, espone comportamento)

```java
public class Account {
    private BigDecimal balance;

    public Account(BigDecimal initialBalance) {
        if (initialBalance.compareTo(BigDecimal.ZERO) < 0) {
            throw new IllegalArgumentException("Initial balance cannot be negative");
        }
        this.balance = initialBalance;
    }

    public void deposit(BigDecimal amount) {
        if (amount.compareTo(BigDecimal.ZERO) <= 0) {
            throw new IllegalArgumentException("Deposit amount must be positive");
        }
        balance = balance.add(amount);
    }

    public void withdraw(BigDecimal amount) {
        if (amount.compareTo(BigDecimal.ZERO) <= 0) {
            throw new IllegalArgumentException("Withdrawal amount must be positive");
        }
        if (amount.compareTo(balance) > 0) {
            throw new InsufficientFundsException("Insufficient funds");
        }
        balance = balance.subtract(amount);
    }

    public BigDecimal getBalance() {
        return balance;
    }
}
```

`Account` nasconde completamente il dato `balance` dietro i comportamenti `deposit` e `withdraw`. Il chiamante non puo modificare il saldo direttamente — deve passare attraverso i metodi che preservano gli invarianti.

### ✅ Buon esempio — Struttura dati pura

```java
public class AccountDto {
    public final String id;
    public final BigDecimal balance;
    public final String customerName;
    public final LocalDateTime lastUpdated;

    public AccountDto(String id, BigDecimal balance, String customerName, LocalDateTime lastUpdated) {
        this.id = id;
        this.balance = balance;
        this.customerName = customerName;
        this.lastUpdated = lastUpdated;
    }
}

// Codice procedurale che opera sulla struttura dati
public class AccountReportGenerator {

    public String generateSummary(AccountDto account) {
        return String.format(
            "Account %s: $%.2f (Customer: %s)",
            account.id, account.balance, account.customerName
        );
    }
}
```

`AccountDto` e una pura struttura dati: campi pubblici, costruttore, nessun comportamento. La logica di reportistica e separata in una classe procedurale. Facile da serializzare/deserializzare.

### ❌ Cattivo esempio — Ibrido (oggetto che espone dati nudi)

```java
public class Account {
    private BigDecimal balance;

    // Getter che espone il dato senza protezione
    public BigDecimal getBalance() {
        return balance;
    }

    public void setBalance(BigDecimal balance) {
        this.balance = balance;  // chiunque puo settare qualsiasi valore!
    }

    public void deposit(BigDecimal amount) {
        balance = balance.add(amount);
    }

    public void withdraw(BigDecimal amount) {
        balance = balance.subtract(amount);
    }
}
```

Questo e un ibrido: ha metodi di business (`deposit`, `withdraw`) ma anche setter pubblico che bypassa tutti gli invarianti. Un chiamante puo fare `account.setBalance(new BigDecimal("-1000"))` senza violazioni.

### ❌ Cattivo esempio — Procedurale su oggetti (violazione anti-symmetry)

```java
public class PayrollCalculator {

    public double calculatePay(Employee employee) {
        switch (employee.getType()) {
            case "HOURLY":
                return employee.getHoursWorked() * employee.getHourlyRate();
            case "SALARIED":
                return employee.getAnnualSalary() / 12;
            default:
                throw new IllegalArgumentException("Unknown type");
        }
    }
}
```

Qui si tratta un oggetto (`Employee`) come una struttura dati (accedendo a `getType()`, `getHoursWorked()`, ecc.) e si applica codice procedurale con switch. Se il tipo di Employee e destinato a cambiare, sarebbe meglio polimorfismo; se le funzioni cambiano di piu, allora forse Employee dovrebbe essere una struttura dati.

## Checklist

- [ ] La classe e chiaramente un oggetto (comportamento) o una struttura dati (dati)?
- [ ] Non ci sono ibridi che espongono dati e hanno anche comportamento?
- [ ] Si e scelto l'approccio in base a cosa cambia piu frequentemente?
- [ ] Gli oggetti proteggono i propri invarianti?
- [ ] Le strutture dati sono facili da serializzare?
- [ ] Nei boundary, gli oggetti vengono mappati in DTO e viceversa?
- [ ] I getter non espongono riferimenti mutabili a dati interni?
- [ ] Le funzioni che operano su strutture dati sono in classi separate?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[data-abstraction|Data Abstraction]] | correlato | Oggetti espongono astrazioni, non dati |
| [[law-of-demeter|Law of Demeter]] | correlato | Train wreck: trattare oggetti come strutture dati |
| [[single-responsibility-principle|SRP]] | correlato | Oggetti rispettano SRP con comportamento |
| [[switch-polymorphism|Switch/Polymorphism]] | correlato | Polimorfismo per oggetti, switch per strutture dati |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 6 | 93-96 | Data/Object anti-symmetry |
| Clean Code | 6 | 94 | Procedural vs Object-oriented code |
| Clean Code | 6 | 95-96 | Choosing based on what changes most |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
