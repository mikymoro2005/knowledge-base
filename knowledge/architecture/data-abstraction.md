---
dg-publish: true
graph-id: "data-abstraction"
category: "architecture"
tags: [architecture, clean-code]
created: 2026-06-29
---

# Data Abstraction

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `data-abstraction`

---

## Descrizione

L'astrazione dei dati significa nascondere l'implementazione, non semplicemente mettere getter e setter su campi privati. Esporre dati tramite getter concreti (es. `getFuelTankCapacityInGallons()`) non e vera astrazione. Una vera astrazione espone interfacce astratte che manipolano l'essenza dei dati (es. `getPercentFuelRemaining()`). Non aggiungere getter e setter ciecamente a ogni campo privato — questo non e incapsulamento, e solo una formattazione di campi pubblici.

## Quando usarlo

- Sempre, quando si progettano classi che rappresentano entita del dominio
- Quando si definiscono interfacce pubbliche di moduli e componenti
- In refactoring di classi che espongono troppi dettagli implementativi via getter
- Per proteggere invarianti e regole di business
- Quando si vuole ridurre l'accoppiamento tra consumatori e implementazione
- In API design per fornire contratti stabili indipendentemente dall'implementazione

## Quando NON usarlo

- In DTO (Data Transfer Object) che sono strutture dati e non oggetti
- In classi di configurazione dove i valori devono essere accessibili direttamente
- In contesti di serializzazione/deserializzazione dove serve accesso diretto ai campi
- In classi interne ottimizzate per performance dove l'accesso diretto e necessario
- In linguaggi o framework che richiedono getter/setter per reflection (JavaBeans, ORM)
- Quando la semplificazione eccessiva dell'interfaccia nasconde informazioni utili

## Vantaggi

- Vero incapsulamento: l'implementazione puo cambiare senza impatto sui consumatori
- Interfacce piu ricche e significative basate sul "cosa" non sul "come"
- Protezione degli invarianti: i consumatori non possono mettere l'oggetto in stato invalido
- Riduzione dell'accoppiamento tra classi
- Piu facile da testare e rifattorizzare
- Il codice cliente diventa piu espressivo e dichiarativo

## Svantaggi

- Richiede piu sforzo progettuale iniziale per identificare le giuste astrazioni
- Puo portare a un eccesso di metodi di convenienza
- A volte nasconde dettagli che il consumatore legittimamente necessita
- Puo rendere l'API meno ovvia se l'astrazione e troppo vaga
- Rischio di introdurre leaky abstraction (astrazioni che perdono dettagli)

## Regole

1. Nascondere l'implementazione, non solo i campi — non basta mettere private e creare getter
2. Esporre interfacce astratte che manipolano l'essenza dei dati, non la loro forma
3. Non aggiungere getter e setter ciecamente per ogni campo privato
4. Preferire metodi che rivelano l'intenzione (es. `getPercentFuelRemaining()`)
5. Evitare getter che restituiscono dettagli implementativi (es. unita di misura interna)
6. Getter che espongono collezioni devono restituire copie immutabili o viste non modificabili

## Best Practices

- Chiedersi: "cosa significa questo dato per il dominio?" e creare metodi che riflettano quel significato
- Preferire metodi che restituiscono valori derivati/logici piuttosto che raw data
- Usare enum e classi value per tipizzare fortemente i dati esposti
- Per collezioni interne, restituire copie immutabili o `Collections.unmodifiableList()`
- Non esporre mai riferimenti diretti a oggetti interni mutabili
- Validare sempre i dati in ingresso nei metodi pubblici, non nei setter
- Progettare l'interfaccia pubblica pensando ai casi d'uso del consumatore, non alla struttura interna

## Errori comuni

- Credere che getter/setter privati = incapsulamento (e solo "nascondere ma esporre")
- Esporre dettagli implementativi come unita di misura (galloni invece di percentuale)
- Aggiungere getter a ogni campo "per ogni evenienza"
- Restituire collezioni mutabili direttamente dai getter
- Avere setter che permettono di violare gli invarianti dell'oggetto
- Creare metodi "get" che fanno cose (side effects) — confusione tra query e command
- Esporre oggetti interni tramite getter che ne permettono la modifica

## Esempi

### ✅ Buon esempio — Astrazione astratta vs concreta

```java
// CATTIVA astrazione: espone dettagli implementativi
public interface VehicleBad {
    double getFuelTankCapacityInGallons();
    double getGallonsOfGasoline();
}

// BUONA astrazione: nasconde implementazione, espone concetto
public interface VehicleGood {
    double getPercentFuelRemaining();
}
```

La buona astrazione non rivela se il carburante e benzina, diesel o elettrico, ne l'unita di misura (galloni, litri). Il consumatore chiede "quanto carburante rimane?" in termini astratti e ottiene una percentuale.

### ✅ Buon esempio — Oggetto con vera astrazione

```java
public class TemperatureSensor {
    private double celsius;  // dettaglio implementativo nascosto

    // Astrazione: il consumatore non sa ne vuole sapere l'unita interna
    public double getTemperatureInCelsius() {
        return celsius;
    }

    public double getTemperatureInFahrenheit() {
        return celsius * 9.0 / 5.0 + 32.0;
    }

    public double getTemperatureInKelvin() {
        return celsius + 273.15;
    }

    public boolean isFreezing() {
        return celsius <= 0;
    }

    public boolean isBoiling() {
        return celsius >= 100;
    }
}
```

La classe `TemperatureSensor` nasconde l'unita di misura interna. Espone metodi per diverse scale e valutazioni semantiche (`isFreezing()`, `isBoiling()`). Il consumatore non sa e non ha bisogno di sapere che il dato interno e in Celsius.

### ✅ Buon esempio — Collezione protetta

```java
public class Team {
    private final List<Member> members = new ArrayList<>();

    // Il consumatore non puo modificare la lista interna
    public List<Member> getMembers() {
        return Collections.unmodifiableList(members);
    }

    // Il comportamento di aggiunta e controllato
    public void addMember(Member member) {
        if (member == null) {
            throw new IllegalArgumentException("Member cannot be null");
        }
        if (members.size() >= 10) {
            throw new TeamFullException("Team already has 10 members");
        }
        members.add(member);
    }

    public int getSize() {
        return members.size();
    }

    public boolean isEmpty() {
        return members.isEmpty();
    }
}
```

La collezione interna e protetta da modifiche esterne. Il getter restituisce una vista immutabile. L'aggiunta di membri e controllata da `addMember()` che preserva gli invarianti (max 10 membri).

### ❌ Cattivo esempio — Falso incapsulamento (getter/setter solo per formattazione)

```java
public class Point {
    private double x;
    private double y;

    // Questo non e incapsulamento — e solo fields pubblici con formattazione diversa
    public double getX() {
        return x;
    }

    public void setX(double x) {
        this.x = x;
    }

    public double getY() {
        return y;
    }

    public void setY(double y) {
        this.y = y;
    }
}
```

Questo e esattamente equivalente a campi pubblici. Chiunque puo leggere e modificare `x` e `y` senza alcun controllo. Non c'e astrazione — solo formattazione di campi pubblici.

### ❌ Cattivo esempio — Getter che espongono dettagli implementativi

```java
public class BankAccount {
    private BigDecimal balance;
    private Currency currency;

    // Espone 1:1 il dato interno — cattiva astrazione
    public BigDecimal getBalance() {
        return balance;
    }

    // Setter che permette di bypassare tutte le regole di business
    public void setBalance(BigDecimal balance) {
        this.balance = balance;
    }

    // Espone il tipo di valuta — dettaglio implementativo
    public Currency getCurrency() {
        return currency;
    }
}

// Il consumatore deve fare tutto il lavoro
public class AccountSummary {
    public String formatBalance(BankAccount account) {
        return account.getCurrency().getSymbol()
            + " "
            + account.getBalance().setScale(2, RoundingMode.HALF_UP);
    }
}
```

Il consumatore conosce troppi dettagli: sa che c'e un `BigDecimal`, che c'e una `Currency`, come formattare. Se l'implementazione cambia (es. si usa un database diverso, si cambia tipo numerico), TUTTI i consumatori devono essere modificati.

## Checklist

- [ ] I metodi pubblici espongono astrazioni (cosa) non implementazioni (come)?
- [ ] I getter rivelano dettagli implementativi o rappresentazioni concrete?
- [ ] Le unita di misura e formati sono nascosti dietro astrazioni semantiche?
- [ ] Le collezioni restituite dai getter sono immutabili o copie difensive?
- [ ] Ogni setter ha una giustificazione valida o e li "per ogni evenienza"?
- [ ] I consumatori possono violare invarianti dell'oggetto?
- [ ] L'interfaccia pubblica e stabile indipendentemente dall'implementazione?
- [ ] Ci sono metodi che rivelano intenzione del dominio anziche struttura interna?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[data-object-anti-symmetry|Data Object Anti-Symmetry]] | correlato | Oggetti nascondono dati, strutture dati espongono |
| [[law-of-demeter|Law of Demeter]] | correlato | Getter che espongono oggetti interni violano Demeter |
| [[function-arguments|Function Arguments]] | correlato | Buona astrazione riduce necessita di argomenti |
| [[single-responsibility-principle|SRP]] | correlato | Astrazione aiuta a mantenere singola responsabilita |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 6 | 89-92 | Data Abstraction |
| Clean Code | 6 | 90 | Concrete vs Abstract: `getFuelTankCapacityInGallons()` vs `getPercentFuelRemaining()` |
| Clean Code | 6 | 91 | Don't just add getters and setters blindly |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
