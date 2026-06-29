---
dg-publish: true
graph-id: "hide-delegate"
category: "refactoring"
tags: [refactoring, refactoring]
created: 2026-06-29
---

# Hide Delegate

> **Categoria**: refactoring
> **Priorita**: MEDIUM
> **ID Grafo**: `refactoring-hide-delegate`

---

## Descrizione

Il client chiama un metodo su un oggetto Delegato ottenuto tramite un oggetto Servente. Crea dei metodi sul Servente per nascondere il Delegato al client. Il principio e il Legge di Demeter: un oggetto dovrebbe interagire solo con i suoi immediati collaboratori, non con i collaboratori dei collaboratori.

## Quando usarlo

- Il client naviga una catena di oggetti per chiamare un metodo: `a.getB().getC().doSomething()`.
- Un cambiamento nella struttura interna del Servente richiederebbe di aggiornare molti client.
- Si vuole incapsulare la struttura interna di un oggetto.
- Il client dipende da troppi oggetti intermedi per completare un'operazione.
- Si identifica una "catena di messaggi" (Message Chain smell) nel codice.

## Quando NON usarlo

- Il Delegato e un oggetto valore (immutabile, senza comportamenti) e la navigazione e naturale.
- Il Servente deve rimanere "stupido" (senza logica di routing) per ragioni architetturali.
- L'aggiunta di metodi di delega moltiplicherebbe i metodi senza reale valore.
- L'uso eccessivo di Hide Delegate puo creare classi "God Object" piene di metodi di sola delega.
- Se il Delegato e gia pubblico e ampiamente utilizzato dai client direttamente.

## Vantaggi

- Riduce l'accoppiamento tra client e oggetti interni del Servente.
- Incapsula la struttura interna: il client non deve conoscere la gerarchia di oggetti.
- Rende il codice conforme al Legge di Demeter.
- Riduce l'impatto dei cambiamenti: se la struttura interna cambia, solo il Servente va modificato.
- Migliora la leggibilita: il codice client chiama un'operazione di alto livello invece di navigare una struttura.

## Svantaggi

- Puo moltiplicare i metodi di pura delega (wrapper), aumentando la superficie della classe.
- Rischio di creare un'interfaccia "grassa" nel Servente con troppi metodi di comodo.
- Puo nascondere relazioni che dovrebbero essere esplicite (es. se il client ha un diritto legittimo di interagire col Delegato).
- Aumenta il numero di classi coinvolte in una chiamata (percorso di esecuzione piu lungo).

## Regole

1. Il Servente DEVE fornire un metodo che incapsula l'interazione col Delegato.
2. Il metodo sul Servente DEVE avere un nome che descrive l'operazione di alto livello, non la navigazione.
3. Il client NON DEVE mai navigare oltre il Servente per ottenere il Delegato.
4. Se il Delegato e necessario in piu contesti con logiche diverse, valutare se Hide Delegate e la soluzione giusta.
5. Dopo aver nascosto il delegato, verificare che la modifica non abbia rotto altri client che usavano il Delegato direttamente.

## Best Practices

- Utilizzare Hide Delegate per ogni "getter seguito da chiamata" che appare in piu punti.
- Preferire nomi di metodo che descrivono cosa fa l'operazione, non come naviga.
- Non nascondere delegati di oggetti valore (DTO, record, value object).
- Combinare Hide Delegate con Extract Method per creare metodi significativi sul Servente.
- Dopo l'implementazione, rimuovere i getter pubblici che non sono piu necessari al client.

## Errori comuni

- Creare troppi metodi di delega, trasformando il Servente in un contenitore di passacarte.
- Nascondere un delegato che dovrebbe essere esposto per legittime ragioni di dominio.
- Dare nomi ai metodi di delega che rivelano la navigazione interna (es. `getDepartment().getManager()` vs. `getDepartmentManager()`).
- Dimenticare di aggiornare i client che accedevano direttamente al Delegato.
- Applicare Hide Delegate a un valore immutabile (es. `order.getCustomer().getName()`), rendendo il codice meno flessibile.

## Esempi

### ✅ Buon esempio

```java
// PRIMA: il client naviga la struttura interna (Message Chain)
public class Client {
    private Person person;

    public void printManager() {
        // Violazione del Legge di Demeter
        String managerName = person.getDepartment().getManager().getName();
        System.out.println(managerName);
    }
}

// DOPO: il Servente nasconde il Delegato
public class Person {
    private Department department;

    public Person(String name, Department department) {
        this.department = department;
    }

    // Metodo di delega che nasconde la navigazione
    public String getManagerName() {
        return department.getManagerName();
    }
}

public class Department {
    private Person manager;

    public Department(Person manager) {
        this.manager = manager;
    }

    public String getManagerName() {
        return manager.getName();
    }
}

public class Client {
    private Person person;

    public void printManager() {
        // Ora il client non conosce la struttura interna
        String managerName = person.getManagerName();
        System.out.println(managerName);
    }
}
```

Il client originale violava il Legge di Demeter navigando `person -> department -> manager -> name`. Dopo Hide Delegate, `Person.getManagerName()` incapsula l'intera catena. Se la struttura interna cambia, solo `Person` e `Department` vengono modificate, non il client.

### ❌ Cattivo esempio

```java
// ERRATO: nascondere un oggetto valore eccessivamente
public class Address {
    private String city;
    private String street;
    private String zipCode;

    public String getCity() { return city; }
    public String getStreet() { return street; }
    public String getZipCode() { return zipCode; }
}

public class Customer {
    private Address address;

    // Troppi metodi di delega per un oggetto valore
    public String getCity() { return address.getCity(); }
    public String getStreet() { return address.getStreet(); }
    public String getZipCode() { return address.getZipCode(); }
}

// Il client perde la flessibilita di lavorare direttamente con Address
public class Client {
    private Customer customer;

    public void printShippingLabel() {
        // Ok ma verboso: cosa succede se voglio usare Address in altro modo?
        System.out.println(customer.getStreet());
        System.out.println(customer.getCity());
        System.out.println(customer.getZipCode());
    }
}
```

`Address` e un oggetto valore che dovrebbe essere esposto direttamente. Nasconderlo dietro `Customer` moltiplica i metodi di delega senza reale beneficio. Se il client deve formattare l'indirizzo in modi diversi, e costretto a chiamare tre metodi separati invece di lavorare con l'oggetto `Address` completo. In questo caso, `customer.getAddress()` e la soluzione migliore.

## Checklist

- [ ] Il client navigava una catena di oggetti prima del refactoring.
- [ ] Il Servente ora espone un metodo che incapsula l'operazione.
- [ ] Il nome del metodo descrive l'operazione, non la navigazione.
- [ ] Tutti i client sono stati aggiornati per usare il nuovo metodo.
- [ ] I getter intermedi possono essere rimossi o resi privati.
- [ ] I test passano dopo il refactoring.
- [ ] Non sono stati creati troppi metodi di pura delega.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[extract-method|Extract Method]] | complementare | Spesso combinato con Hide Delegate per creare metodi significativi |
| [[move-method|Move Method]] | complementare | Dopo Hide Delegate, il metodo di delega potrebbe essere spostato |
| [[extract-class|Extract Class]] | alternativo | Se il Servente accumula troppe deleghe, potrebbe essere il momento di estrarre una classe |
| [[inline-class|Inline Class]] | opposto | Se il Delegato e diventato un semplice contenitore di dati, inlinearlo |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler, 2nd ed.) | 7 | p.181 | Moving Features -- Hide Delegate |
| Clean Code (Martin) | 6 | p.97-100 | Legge di Demeter e Train Wreck |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
