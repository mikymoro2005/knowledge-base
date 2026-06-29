---
dg-publish: true
graph-id: "separate-query-from-modifier"
category: "refactoring"
tags: [refactoring, refactoring]
created: 2026-06-29
---

# Separate Query From Modifier

> **Categoria**: refactoring
> **Priorita**: HIGH
> **ID Grafo**: `refactoring-separate-query-from-modifier`

---

## Descrizione

Separa un metodo che restituisce un valore E modifica lo stato interno in due metodi distinti: un metodo di query (restituisce il valore, senza effetti collaterali) e un metodo modificatore (cambia lo stato, restituisce void). E l'equivalente di Fowler del Command-Query Separation (CQS) di Bertrand Meyer. Un metodo non dovrebbe mai fare due cose contemporaneamente: rispondere a una domanda e cambiare la risposta per le domande future.

## Quando usarlo

- Quando un metodo restituisce un valore e modifica lo stato dell'oggetto (side-effect)
- Quando il nome del metodo suggerisce una query (es. `getTotal()`) ma ha effetti collaterali
- Quando si incontrano difficolta a testare perche i metodi combinano query e comandi
- Quando si vuole chiamare la query piu volte senza alterare lo stato dell'oggetto

## Quando NON usarlo

- Quando la modifica e parte integrante dell'operazione (es. `pop()` su uno stack)
- Quando separare i due metodi richiederebbe operazioni atomiche complesse (concorrenza)
- Quando il metodo e privato e il side-effect e documentato e locale
- In metodi factory o costruttori dove la creazione e la restituzione sono inseparabili

## Vantaggi

- Chiarezza del contratto: i metodi di query sono puri (nessun side-effect)
- Riduce le sorprese durante il debugging e la lettura del codice
- Facilita il testing: le query possono essere chiamate senza preoccuparsi di alterare lo stato
- Applica il principio Command-Query Separation rendendo il codice piu prevedibile

## Svantaggi

- Puo richiedere di cambiare tutti i chiamanti, aumentando temporaneamente la superficie di modifica
- Puo introdurre race condition se query e modifier vengono chiamati separatamente in contesti concorrenti
- Aumenta il numero di metodi nell'interfaccia pubblica
- A volte la separazione non e naturale e forza un uso a due chiamate dove una bastava

## Regole

1. Creare un metodo di query che restituisce lo stesso valore ma senza side-effect
2. Modificare il metodo originale per chiamare la query e poi restituire il valore (passaggio intermedio)
3. Cambiare i chiamanti uno alla volta: prima chiamare il modifier, poi la query separatamente
4. Rimuovere il valore di ritorno dal metodo originale, trasformandolo in puro modifier (void)
5. Rinominare entrambi i metodi per riflettere la loro nuova responsabilita

## Best Practices

- Usare nomi di metodi che distinguono chiaramente query (`getX()`, `calculateY()`) da comandi (`updateZ()`, `applyW()`)
- Garantire che i metodi di query restituiscano lo stesso valore a parita di stato (purezza referenziale)
- Documentare esplicitamente che un metodo e una query quando non e ovvio dalla firma
- In ambienti concorrenti, valutare se e necessario sincronizzare le coppie query+modifier

## Errori comuni

- Lasciare side-effect residui nel metodo di query dopo la separazione
- Non aggiornare tutti i chiamanti, lasciando il codice in uno stato ibrido
- Separare ma non rinominare, lasciando metodi con nomi fuorvianti
- Creare dipendenze tra query e modifier che richiedono di chiamarli sempre in coppia

## Esempi

### ✅ Buon esempio

```java
public class ShoppingCart {
    private int itemCount = 0;

    // Modifier: cambia lo stato, nessun valore di ritorno
    public void addItem() {
        itemCount++;
        // eventuale logica aggiuntiva (es. ricalcolo totale, notifica, etc.)
    }

    // Query: restituisce un valore, nessun side-effect
    public int getItemCount() {
        return itemCount;
    }
}

// Uso separato
public class CheckoutService {
    public void processItem(ShoppingCart cart) {
        cart.addItem();           // modifier first
        int count = cart.getItemCount(); // query separately
        System.out.println("Cart has " + count + " items");
    }
}
```

Spiegazione: `addItem()` modifica lo stato e restituisce void. `getItemCount()` restituisce il conteggio senza modificare nulla. I chiamanti chiamano prima il modifier, poi la query in un passaggio separato.

### ❌ Cattivo esempio

```java
public class ShoppingCart {
    private int itemCount = 0;

    // Combinato: modifica lo stato E restituisce un valore
    public int addItem() {
        itemCount++;
        return itemCount;
    }
}

// Uso ambiguo: il chiamante vuole solo aggiungere, ma ottiene anche un valore
public class CheckoutService {
    public void processItem(ShoppingCart cart) {
        int count = cart.addItem(); // Modifica e restituisce: e` query o command?
        // Cosa succede se chiamo addItem() due volte pensando sia una query?
        // Il conteggio cambia due volte!
    }
}
```

Spiegazione: `addItem()` fa due cose: modifica lo stato e restituisce il conteggio. Se un chiamante lo usa pensando sia una query pura, otterra risultati inconsistenti. Testare la logica e difficile perche ogni chiamata altera lo stato.

## Checklist

- [ ] Identificato il metodo che combina query e modifier
- [ ] Creato metodo di query puro (nessun side-effect)
- [ ] Metodo originale modificato per chiamare la query internamente (passaggio intermedio)
- [ ] Tutti i chiamanti aggiornati: prima chiamano il modifier, poi la query
- [ ] Valore di ritorno rimosso dal metodo originale
- [ ] Nomi dei metodi aggiornati per riflettere la separazione
- [ ] Test verificano che la query non abbia side-effect
- [ ] Test verificano che il modifier non restituisca valori

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[command-query-separation|Command-Query Separation]] | parent | Principio sottostante di Bertrand Meyer |
| [[rename-method|Rename Method]] | complements | Spesso necessario dopo la separazione |
| [[remove-setting-method|Remove Setting Method]] | related | Rimuovere setter che non dovrebbero essere pubblici |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler, 2nd ed.) | 10 | -- | Separate Query from Modifier |
| Refactoring (Fowler, 1st ed.) | 10 | -- | Separate Query from Modifier |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
