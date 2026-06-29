---
dg-publish: true
graph-id: "law-of-demeter"
category: "architecture"
tags: [architecture, clean-code]
created: 2026-06-29
---

# Law of Demeter

> **Categoria**: architecture
> **Priorita**: HIGH
> **ID Grafo**: `law-of-demeter`

---

## Descrizione

La Legge di Demeter stabilisce che un metodo non dovrebbe parlare con amici di amici (friends of friends). Un metodo puo chiamare solo metodi di: l'oggetto stesso, oggetti passati come parametri, oggetti creati all'interno del metodo, e i componenti diretti dell'oggetto. Una violazione comune e il "train wreck" (`a.getB().getC().doSomething()`), che crea un forte accoppiamento tra il chiamante e oggetti lontani nella gerarchia.

## Quando usarlo

- Sempre, durante la scrittura di nuovo codice orientato agli oggetti
- Durante il refactoring di codice con concatenazioni profonde di chiamate
- Quando si progetta l'interfaccia pubblica delle classi
- In code review per identificare accoppiamenti eccessivi
- Quando si cerca di ridurre l'impatto dei cambiamenti nella struttura interna degli oggetti

## Quando NON usarlo

- In Data Transfer Object (DTO) o strutture dati pure dove l'accesso ai dati e lecito
- In codice procedurale che lavora con strutture dati (non oggetti)
- In stream API e lambda espressioni operano su collezioni
- Quando si lavora con framework ORM che restituiscono proxy e richiedono navigazione
- In builder pattern dove la concatenazione e intenzionale e controllata
- In linguaggi funzionali dove la composizione di funzioni e la norma

## Vantaggi

- Riduce l'accoppiamento tra classi
- Migliora l'incapsulamento nascondendo dettagli implementativi
- Rende il codice piu facile da testare (meno dipendenze transitive)
- Semplifica il refactoring: cambiamenti interni non si propagano
- Migliora la leggibilita eliminando chiamate incatenate
- Favorisce la progettazione di interfacce ricche e significative

## Svantaggi

- Puo portare a un eccesso di metodi deleganti (wrapper methods)
- Rischio di creare classi "grassa" con molti metodi che delegano ai componenti
- Puo ridurre la granularita del controllo per il chiamante
- A volte richiede di anticipare le esigenze dei chiamanti nell'interfaccia pubblica
- Puo essere frustrante in linguaggi che non supportano proprieta

## Regole

1. Un metodo M di un oggetto O puo chiamare solo metodi di:
   - O stesso (this)
   - Oggetti passati come parametri a M
   - Oggetti creati all'interno di M
   - Componenti diretti di O (campi di O)
2. Non chiamare metodi su oggetti restituiti da altre chiamate (niente catene)
3. Non accedere a oggetti globali o singleton transitivamente
4. Un oggetto non dovrebbe conoscere la struttura interna di un altro oggetto
5. Non parlare con estranei (strangers) — oggetti che non sono amici diretti

## Best Practices

- Identificare i "train wreck" come candidati per refactoring: `a.getB().getC().doSomething()`
- Chiedersi "perche il chiamante ha bisogno di questo dato?" — spostare la responsabilita nell'oggetto che possiede i dati
- Introdurre metodi deleganti nella classe che possiede le relazioni
- Preferire "Tell, Don't Ask": dire a un oggetto cosa fare, non chiedere i suoi dati per fare cose
- Usare il pattern Facade per semplificare sottosistemi complessi
- Esaminare se una catena di chiamate indica che un comportamento e nel posto sbagliato

## Errori comuni

- Concatenare chiamate getter: `getSomething().getSomethingElse().doSomething()`
- Esporre oggetti interni tramite getter che restituiscono riferimenti mutabili
- Creare getter che restituiscono collezioni non protette (non immutabili o non copiate)
- Ignorare la legge per "comodita" durante lo sviluppo
- Non riconoscere che DTO sono esenti dalla legge per loro natura
- Confondere oggetti con strutture dati

## Esempi

### ✅ Buon esempio — Rispetto della Law of Demeter

```java
public class PaperBoy {
    public void collectPayment(Customer customer, int paymentAmount) {
        Wallet wallet = customer.getWallet(); // componente diretto di Customer
        wallet.debit(paymentAmount);
    }
}
```

No, questo e ANCORA una violazione! Il PaperBoy sta chiamando metodi sul wallet che ha ottenuto da customer. Meglio:

```java
public class PaperBoy {
    public void collectPayment(Customer customer, int paymentAmount) {
        customer.pay(paymentAmount);
    }
}

public class Customer {
    private Wallet wallet;

    public void pay(int amount) {
        if (wallet == null) {
            throw new PaymentException("No wallet available");
        }
        wallet.debit(amount);
    }
}
```

`PaperBoy` parla solo con `Customer` (suo amico diretto), non con `Wallet` (amico di amico). La responsabilita del pagamento e spostata in `Customer`.

### ✅ Buon esempio — Componenti diretti

```java
public class Car {
    private Engine engine;
    private List<Wheel> wheels;

    public void start() {
        engine.start(); // OK: engine e un componente diretto
    }

    public void inflateTires(int pressure) {
        for (Wheel wheel : wheels) {
            wheel.setPressure(pressure); // OK: wheels sono componenti diretti
        }
    }

    public double getFuelLevel() {
        return engine.getFuelLevel(); // OK: engine e componente diretto
    }
}
```

La classe `Car` chiama metodi sui suoi componenti diretti (`engine`, `wheels`). Questo e permesso dalla Legge di Demeter.

### ❌ Cattivo esempio — Train wreck (violazione della legge)

```java
public class GarageService {

    public void performMaintenance(Car car) {
        // Train wreck: naviga attraverso Engine -> FuelSystem -> FuelTank
        double fuelLevel = car.getEngine().getFuelSystem().getFuelTank().getFuelLevel();

        if (fuelLevel < 0.1) {
            // refuel...
        }

        // Altra violazione: naviga attraverso Wheel -> Tire -> Pressure
        int tirePressure = car.getWheels().get(0).getTire().getPressure();
    }
}
```

`GarageService` parla con `Engine`, `FuelSystem`, `FuelTank`, `Wheel`, e `Tire` — tutti estranei. Qualsiasi cambiamento in queste classi propaga modifiche a `GarageService`. Inoltre, `GarageService` conosce troppa struttura interna di `Car`.

### ❌ Cattivo esempio — Getter che espongono oggetti interni

```java
public class Order {
    private List<Item> items;

    public List<Item> getItems() {  // espone riferimenti mutabili!
        return items;
    }
}

public class OrderProcessor {
    public double calculateTotal(Order order) {
        double total = 0;
        for (Item item : order.getItems()) {  // violazione: naviga dentro Order
            total += item.getPrice() * item.getQuantity();
        }
        return total;
    }
}
```

`OrderProcessor` sta esplorando la struttura interna di `Order`. Invece, `Order` dovrebbe esporre un metodo `calculateTotal()`.

## Checklist

- [ ] Ogni metodo chiama solo metodi di oggetti "amici" diretti?
- [ ] Non ci sono "train wreck" (`a.getB().getC().doSomething()`) nel codice?
- [ ] I getter non espongono riferimenti mutabili a oggetti interni?
- [ ] I comportamenti sono spostati negli oggetti che possiedono i dati?
- [ ] Il principio "Tell, Don't Ask" e rispettato?
- [ ] DTO e strutture dati sono differenziate dagli oggetti veri?
- [ ] Le catene di builder/lambda sono intenzionali e non nascondono violazioni?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[data-abstraction|Data Abstraction]] | correlato | Oggetti nascondono dati, strutture dati espongono |
| [[data-object-anti-symmetry|Data Object Anti-Symmetry]] | correlato | Distinzione tra oggetti (comportamento) e strutture dati |
| [[function-arguments|Function Arguments]] | correlato | Train wreck e anche un problema di troppi argomenti impliciti |
| [[single-responsibility-principle|SRP]] | correlato | Law of Demeter aiuta a mantenere SRP |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 6 | 97-99 | The Law of Demeter and train wrecks |
| Clean Code | 6 | 97 | Definition: only talk to immediate friends |
| Clean Code | 6 | 98 | Train wreck example: `a.getB().getC().doSomething()` |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
