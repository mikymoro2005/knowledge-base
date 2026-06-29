---
dg-publish: true
graph-id: "naming"
category: "principle"
tags: [principle, clean-code]
created: 2026-06-29
---

# Meaningful Names

> **Categoria**: principle
> **Priorità**: HIGH
> **ID Grafo**: `naming`

---

## Descrizione

I nomi nel codice devono rivelare l'intenzione. Un buon nome racconta cosa fa una variabile, funzione o classe senza bisogno di commenti. La scelta dei nomi è la prima forma di documentazione e influisce direttamente sulla leggibilità e manutenibilità del codice.

## Quando usarlo

- In ogni classe, metodo, variabile e costante del codice
- Durante il refactoring di codice legacy con nomi poco chiari
- Nelle API pubbliche e interface contracts
- In qualsiasi contesto in cui il codice viene letto da altri sviluppatori

## Quando NON usarlo

- In snippet monouso o script temporanei destinati a essere eliminati
- In nomi di loop counter all'interno di lambda molto brevi (es. `i` in un `for` di 3 righe)
- In contesti matematici consolidati dove la notazione breve è standard (es. `x`, `y`, `z` per coordinate)

## Vantaggi

- Il codice diventa auto-documentante, riducendo la necessità di commenti
- Riduce il tempo di comprensione durante le code review
- Facilita il refactoring e la manutenzione a lungo termine
- Migliora la ricerca nel codice con strumenti di grep e IDE
- Previene bug dovuti a misinterpretazione dei nomi

## Svantaggi

- Richiede più tempo e attenzione durante la scrittura iniziale
- Nomi lunghi possono allargare le righe oltre i limiti di formattazione
- Può portare a nomi eccessivamente descrittivi se non si trova il giusto equilibrio
- Difficile da applicare retroattivamente su codebase esistenti senza refactoring mirato

## Regole

1. I nomi devono rivelare l'intenzione: un nome deve rispondere a "perché esiste, cosa fa, come viene usato"
2. Evitare disinformazione: non usare nomi che suggeriscono significati diversi (es. non chiamare `accountList` una struttura che non è una `List`)
3. Creare distinzioni significative: nomi diversi devono significare cose diverse (evitare `a1`, `a2`, `data`, `data1`)
4. Usare nomi pronunciabili: preferire `generationTimestamp` a `genymdhms`
5. Usare nomi ricercabili: nomi brevi come `e` sono difficili da cercare, preferire `errorMessage`
6. Non usare encoding (prefissi di tipo) né notazione ungherese
7. Evitare il mental mapping: il lettore non deve tradurre mentalmente nomi come `r` in "la URL"
8. I nomi di classe devono essere sintagmi nominali (es. `Customer`, `WikiPage`)
9. I nomi di metodo devono essere sintagmi verbali (es. `deletePage`, `save`)
10. Scegliere una parola per concetto e mantenerla: non mischiare `fetch`, `retrieve`, `get` per la stessa operazione
11. Non fare giochi di parole: se `add` significa "somma due valori", non usare `add` per "aggiungi elemento a lista"
12. Usare nomi del dominio della soluzione (termini CS come `JobQueue`, `Visitor`) e del dominio del problema (termini di business)
13. Aggiungere contesto significativo quando serve, ma non contesto gratuito

## Best Practices

- Dedicare tempo alla scelta dei nomi: se un nome è difficile da trovare, probabilmente il design è sbagliato
- Preferire nomi specifici a nomi generici: `customerShippingAddress` invece di `data`
- Usare la regola del "commento prima del nome": se serve un commento per spiegare cosa fa una variabile, il nome non è abbastanza buono
- Cambiare nome ogni volta che si scopre uno migliore — il refactoring dei nomi è sempre permesso
- Mantenere consistenza terminologica con il dominio di business

## Errori comuni

- Usare abbreviazioni criptiche per risparmiare battute (es. `calcUsrDscnt()` invece di `calculateUserDiscount()`)
- Aggiungere prefissi di tipo all'ungherese (es. `strFirstName`, `intCount`)
- Usare nomi generici come `data`, `info`, `temp`, `helper` privi di significato
- Duplicare il contesto (es. `customerObject.customerName` invece di `customerObject.name`)
- Usare verbi per variabili (es. `isRunning` come nome di variabile stringa che contiene "yes/no")
- Nomi di classi con suffisso `Manager`, `Processor`, `Handler` come foglia di fico per classi che violano SRP

## Esempi

### ✅ Buon esempio

```java
// I nomi rivelano l'intenzione: non serve commenti
public class Customer {
    private Address shippingAddress;
    private List<Order> completedOrders;
    private LocalDate accountCreationDate;

    public Money calculateOutstandingBalance() {
        // ...
    }

    public boolean hasValidSubscription() {
        // ...
    }
}
```

Il nome della classe è un sostantivo (`Customer`), le variabili comunicano chiaramente il loro scopo (`shippingAddress`), i metodi sono verbi che descrivono l'azione (`calculateOutstandingBalance`) o domande booleane (`hasValidSubscription`).

### ❌ Cattivo esempio

```java
// Nomi criptici, ambigui o fuorvianti
public class C {
    private String d;            // "data"? "description"?
    private List<String> theList; // Cosa contiene la lista?
    private int cnt;

    public void prc() {          // process? print?
        // ...
    }

    public boolean flg() {       // flag? fail?
        // ...
    }
}
```

Non si capisce cosa rappresentano le variabili e i metodi. Serve aprire l'implementazione per comprendere il codice. La classe `C` non ha significato. `theList` non dice cosa contiene.

## Checklist

- [ ] Ogni nome rivela l'intenzione senza bisogno di commenti
- [ ] Non ci sono abbreviazioni criptiche o prefissi di tipo
- [ ] I nomi sono pronunciabili e ricercabili
- [ ] Le classi hanno nomi di sostantivi, i metodi nomi di verbi
- [ ] Un solo termine per concetto in tutto il codebase
- [ ] I nomi sono consistenti con il dominio di business
- [ ] Non c'è contesto gratuito o ridondante

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[readability|Readability]] | related | La chiarezza dei nomi è il fondamento della leggibilità |
| [[boy-scout-rule|Boy Scout Rule]] | practice | Migliorare i nomi è un modo semplice per lasciare il codice più pulito |
| [[dry|DRY]] | related | La coerenza nei nomi evita duplicazione di significati |
| [[small-functions|Small Functions]] | complementary | Funzioni piccole rendono i nomi più facili da scegliere |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | Ch. 2 | p. 17-42 | Meaningful Names — regole complete per la scelta dei nomi |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
