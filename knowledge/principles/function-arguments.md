---
dg-publish: true
graph-id: "function-arguments"
category: "principle"
tags: [principle, clean-code]
created: 2026-06-29
---

# Function Arguments

> **Categoria**: principle
> **Priorità**: HIGH
> **ID Grafo**: `function-arguments`

---

## Descrizione

Il numero ideale di argomenti per una funzione è zero (niladic), seguito da uno (monadic) e poi due (dyadic). Tre argomenti (triadic) dovrebbero essere evitati quando possibile. Più di tre argomenti richiedono una giustificazione speciale. I flag booleani come argomenti sono un anti-pattern perché indicano che la funzione fa più di una cosa.

## Quando usarlo

- Quando si progetta una nuova API pubblica
- Durante il refactoring di funzioni esistenti con troppi parametri
- Quando si vuole migliorare la leggibilità e testabilità del codice
- In code review per identificare funzioni che fanno troppo
- Quando si notano gruppi di parametri che appaiono sempre insieme

## Quando NON usarlo

- In API di framework esterni dove la firma è imposta dal contesto
- Quando si lavora con algoritmi che richiedono intrinsecamente più ingressi (es. coordinate, trasformazioni matematiche)
- In costruttori di oggetti value o DTO dove molti campi sono necessari
- In metodi di libreria standard che seguono convenzioni consolidate
- Quando la chiarezza di avere parametri espliciti supera il beneficio di ridurli

## Vantaggi

- Funzioni più facili da leggere e comprendere
- Testabilità migliorata (meno combinazioni di parametri da testare)
- Riduzione dell'accoppiamento tra chiamante e chiamato
- Minore complessità cognitiva
- Refactoring più semplice
- Migliore incapsulamento

## Svantaggi

- Può portare a un'eccessiva frammentazione delle funzioni
- Rischio di introdurre oggetti paramodulo solo per raggruppare parametri
- A volte richiede di creare classi wrapper aggiuntive
- Può rendere meno esplicite le dipendenze di una funzione

## Regole

1. Il numero ideale di argomenti per una funzione è zero (niladic)
2. Se un argomento è necessario, preferire uno (monadic) o al massimo due (dyadic)
3. Tre argomenti (triadic) dovrebbero essere evitati. Valutare se raggrupparli in un oggetto
4. Più di tre argomenti richiedono una giustificazione speciale e probabilmente indicano un problema di design
5. I flag booleani come argomenti non sono accettabili — indicano che la funzione fa due cose
6. Argomenti che appaiono sempre insieme devono essere incapsulati in un oggetto
7. Preferire verbi nella firma della funzione che esprimano il significato degli argomenti

## Best Practices

- Incapsulare gruppi di parametri correlati in oggetti dedicati (Parameter Object pattern)
- Usare nomi di funzione che esprimano il significato degli argomenti (es. `assertExpectedEqualsActual` invece di `assertEquals(expected, actual)`)
- Estrarre logiche condizionali in funzioni separate invece di usare flag
- Preferire metodi di istanza su oggetti configurati piuttosto che funzioni con molti parametri
- Usare il Builder pattern per oggetti complessi con molti campi opzionali
- Valutare se una funzione con troppi parametri sta violando SRP

## Errori comuni

- Aggiungere un flag booleano come parametro per "risparmiare" una funzione separata
- Continuare ad aggiungere parametri opzionali a una funzione esistente
- Non raggruppare parametri che appaiono sempre insieme
- Usare oggetti generici (Mappe, List) per evitare parametri espliciti
- Avere parametri di output (mutazione di oggetti passati come argomenti)
- Confondere parametri di configurazione con dipendenze reali

## Esempi

### ✅ Buon esempio — Zero argomenti (niladic)

```java
public class Session {
    private User currentUser;

    public boolean isLoggedIn() {
        return currentUser != null;
    }
}
```

La funzione non ha bisogno di argomenti perché opera sullo stato interno dell'oggetto.

### ✅ Buon esempio — Un argomento (monadic) con nome descrittivo

```java
public void assertExpectedEqualsActual(String expected, String actual) {
    if (!expected.equals(actual)) {
        throw new AssertionError(
            String.format("Expected <%s> but was <%s>", expected, actual)
        );
    }
}
```

I nomi dei parametri `expected` e `actual` rendono chiaro l'ordine senza ambiguità. Il verbo `assertExpectedEqualsActual` codifica il significato.

### ✅ Buon esempio — Parameter Object per gruppi di parametri

```java
public class Address {
    private final String street;
    private final String city;
    private final String state;
    private final String zipCode;

    public Address(String street, String city, String state, String zipCode) {
        this.street = street;
        this.city = city;
        this.state = state;
        this.zipCode = zipCode;
    }
}

public class CustomerService {
    public void shipOrder(Order order, Address shippingAddress) {
        // ...
    }
}
```

I quattro parametri di indirizzo sono incapsulati in un oggetto `Address`, riducendo la firma del metodo a due parametri chiari.

### ❌ Cattivo esempio — Troppi parametri

```java
public void createUser(
    String name,
    String email,
    String phone,
    String street,
    String city,
    String state,
    String zip,
    boolean isAdmin,
    boolean sendWelcomeEmail
) {
    // ...
}
```

Nove parametri rendono la funzione difficile da leggere, testare e mantenere. I flag booleani indicano che la funzione fa molte cose.

### ❌ Cattivo esempio — Flag booleano come argomento

```java
public void render(boolean isAdminView) {
    if (isAdminView) {
        renderAdminPanel();
    } else {
        renderUserPanel();
    }
}
```

Il flag `isAdminView` mostra che `render` fa due cose diverse. Dovrebbe essere divisa in `renderAdminPanel()` e `renderUserPanel()`.

### ❌ Cattivo esempio — Train wreck (concatenazione di chiamate)

```java
double fuel = car.getEngine().getFuelSystem().getFuelLevel();
```

Questo viola la Law of Demeter e crea dipendenze su oggetti lontani. La funzione conosce troppi dettagli implementativi.

## Checklist

- [ ] La funzione ha zero, uno o al massimo due argomenti?
- [ ] Se ci sono tre o più argomenti, ho una giustificazione valida?
- [ ] Ci sono flag booleani come parametri? Se sì, rifattorizzare
- [ ] I parametri che appaiono sempre insieme sono incapsulati in un oggetto?
- [ ] I nomi dei parametri e della funzione comunicano chiaramente il significato?
- [ ] La funzione ha parametri di output? (dovrebbero essere evitati)
- [ ] La funzione viola SRP a causa dei suoi parametri?
- [ ] Ci sono parametri opzionali che potrebbero essere rimossi?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|SRP]] | correlato | Funzioni con troppi argomenti spesso violano SRP |
| [[law-of-demeter|Law of Demeter]] | correlato | Train wreck nei parametri viola Law of Demeter |
| [[data-abstraction|Data Abstraction]] | correlato | Oggetti nascondono dati, riducendo la necessità di parametri |
| [[switch-polymorphism|Switch/Polymorphism]] | correlato | Polymorphism elimina flag booleani nei parametri |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 3 | 40-46 | Function arguments: niladic, monadic, dyadic, triadic |
| Clean Code | 3 | 41 | Flag arguments are ugly |
| Clean Code | 3 | 42 | Argument objects |
| Clean Code | 3 | 43 | Verbs and keywords in function names |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
