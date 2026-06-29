---
dg-publish: true
graph-id: "introduce-null-object"
category: "refactoring"
tags: [refactoring, refactoring]
created: 2026-06-29
---

# Introduce Null Object

> **Categoria**: refactoring
> **Priorita**: HIGH
> **ID Grafo**: `refactoring-introduce-null-object`

---

## Descrizione

Sostituisce i controlli espliciti per `null` con un oggetto Null che implementa la stessa interfaccia della classe reale, fornendo comportamento predefinito (do-nothing). L'oggetto Null Object elimina la necessita di verificare `if (x != null)` prima di ogni chiamata, poiche l'oggetto nullo risponde a tutti i messaggi con un comportamento innocuo.

## Quando usarlo

- Quando ci sono molteplici controlli `if (x != null)` sparsi nel codice
- Quando il comportamento predefinito per l'assenza di un oggetto e sempre lo stesso (valori zero, liste vuote, no-op)
- Quando i controlli null vengono ripetuti in piu punti e spesso dimenticati
- Quando si vuole applicare il principio di sostituzione di Liskov anche al caso "nessun oggetto"

## Quando NON usarlo

- Quando il valore null viene usato solo in 1-2 punti e non giustifica una nuova classe
- Quando il comportamento predefinito cambia a seconda del contesto (non e sempre lo stesso)
- Quando si ha bisogno di distinguere tra "nessun oggetto" e "oggetto vuoto/inesistente" in modo significativo
- Quando si usa gia `Optional<T>` (Java 8+) che copre molti casi di uso comune
- In API pubbliche dove null e il contratto atteso dal chiamante

## Vantaggi

- Elimina i controlli null espliciti, rendendo il codice piu pulito e leggibile
- Previene NullPointerException alla radice
- Rende il comportamento predefinito per l'assenza centralizzato in un unico punto
- Applica il principio Tell-Don't-Ask: non chiedere se e null, digli di fare qualcosa

## Svantaggi

- Aggiunge una nuova classe per ogni tipo che puo essere nullo
- Puo mascherare errori logici se usato in modo improprio (un null accidentale diventa silenzioso)
- Il comportamento do-nothing potrebbe non essere sempre appropriato
- Puo rendere il debugging piu difficile (nessun errore esplicito quando qualcosa e nullo inaspettatamente)

## Regole

1. Creare una classe Null (sottoclasse o implementazione dell'interfaccia) con comportamento do-nothing
2. Aggiungere un metodo `isNull()` a entrambe le classi: true per Null, false per la classe reale
3. Modificare i punti di creazione per restituire Null Object invece di null quando appropriato
4. Sostituire i controlli `if (x == null)` con chiamate dirette ai metodi di Null Object
5. Rimuovere gradualmente le chiamate a `isNull()` quando il codice e stato completamente migrato

## Best Practices

- Preferire `Optional<T>` per valori di ritorno singoli; usare Null Object per oggetti che partecipano a collaborazioni
- Rendere il Null Object Singleton (immutabile e condivisibile) per risparmiare memoria
- Tenere il comportamento del Null Object il piu semplice possibile: valori zero, collezioni vuote, operazioni no-op
- Non mettere logica complessa nel Null Object: se serve comportamento personalizzato, usare un altro pattern

## Errori comuni

- Implementare il Null Object come classe concreta che estende la classe reale invece di implementare l'interfaccia comune
- Mettere logica di business nel Null Object invece di comportamento predefinito innocuo
- Dimenticare di rendere immutabile il Null Object (puo causare side-effect imprevisti)
- Non coprire tutti i metodi dell'interfaccia nel Null Object (lascia spiacevoli sorprese)

## Esempi

### ✅ Buon esempio

```java
// Interfaccia comune
public interface Customer {
    String getName();
    List<Payment> getPayments();
    boolean isNull();
}

// Implementazione reale
public class RealCustomer implements Customer {
    private final String name;
    private final List<Payment> payments;

    public RealCustomer(String name, List<Payment> payments) {
        this.name = name;
        this.payments = payments;
    }

    public String getName() { return name; }
    public List<Payment> getPayments() { return payments; }
    public boolean isNull() { return false; }
}

// Null Object (Singleton)
public class NullCustomer implements Customer {
    public static final Customer INSTANCE = new NullCustomer();

    private NullCustomer() {}

    public String getName() { return "Unknown"; }
    public List<Payment> getPayments() { return Collections.emptyList(); }
    public boolean isNull() { return true; }
}

// Uso senza controlli null
public class OrderService {
    public void printOrderSummary(Order order) {
        Customer customer = findCustomer(order.getCustomerId());
        // Nessun controllo null necessario
        System.out.println("Customer: " + customer.getName());
        System.out.println("Payments: " + customer.getPayments().size());
    }

    private Customer findCustomer(String id) {
        Customer customer = database.lookup(id);
        return customer != null ? customer : NullCustomer.INSTANCE;
    }
}
```

Spiegazione: `NullCustomer` fornisce un nome predefinito e una lista vuota. `OrderService.printOrderSummary()` non ha bisogno di verificare null: chiama direttamente i metodi e il comportamento predefinito gestisce il caso "cliente non trovato".

### ❌ Cattivo esempio

```java
public class OrderService {
    public void printOrderSummary(Order order) {
        Customer customer = database.lookup(order.getCustomerId());
        if (customer != null) {
            System.out.println("Customer: " + customer.getName());
            List<Payment> payments = customer.getPayments();
            if (payments != null) {
                System.out.println("Payments: " + payments.size());
            } else {
                System.out.println("Payments: 0");
            }
        } else {
            System.out.println("Customer: Unknown");
            System.out.println("Payments: 0");
        }
    }
}
```

Spiegazione: Due controlli null annidati e duplicazione della logica di default. Se un altro metodo necessita degli stessi controlli, verranno duplicati. Inoltre, `database.lookup()` potrebbe restituire null per un cliente valido ma cancellato, complicando la distinzione.

## Checklist

- [ ] Identificati tutti i punti in cui si controlla `if (x == null)` per lo stesso tipo
- [ ] Creata interfaccia o classe astratta se non esisteva
- [ ] Creata classe Null Object con comportamento do-nothing
- [ ] Aggiunto metodo `isNull()` a entrambe le classi
- [ ] Modificati i factory/creator per restituire Null Object invece di null
- [ ] Sostituiti i controlli null con chiamate dirette ai metodi
- [ ] Null Object e immutabile e possibilmente Singleton
- [ ] Test coprono sia il caso reale che il caso null

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[optional-pattern|Optional Pattern]] | alternativa | Alternativa moderna (Java 8+) ai controlli null |
| [[replace-conditional-with-polymorphism|Replace Conditional with Polymorphism]] | parent | Null Object e un caso particolare di polimorfismo |
| [[strategy-pattern|Strategy Pattern]] | parent | Null Object e una Strategy con comportamento do-nothing |
| [[special-case-pattern|Special Case Pattern]] | parent | Null Object e un caso specifico del pattern Special Case |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler, 2nd ed.) | 9 | -- | Introduce Null Object |
| Refactoring (Fowler, 1st ed.) | 9 | -- | Introduce Null Object |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
