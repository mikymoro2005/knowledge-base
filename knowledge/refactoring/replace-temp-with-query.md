---
dg-publish: true
graph-id: "replace-temp-with-query"
category: "refactoring"
tags: [refactoring, refactoring]
created: 2026-06-29
---

# Replace Temp with Query

> **Categoria**: refactoring
> **Priorita**: HIGH
> **ID Grafo**: `refactoring-replace-temp-with-query`

---

## Descrizione

Sostituisce le variabili temporanee con chiamate a metodi. Una variabile temporanea viene calcolata una volta e usata nel metodo; sostituendola con un metodo query, l'espressione diventa riutilizzabile e riduce l'accoppiamento locale. Questo refactoring e spesso un trampolino di lancio verso Extract Method, perche elimina le variabili locali che impediscono l'estrazione.

## Quando usarlo

- Una variabile temporanea e assegnata una sola volta (non e un accumulatore).
- Si vuole estrarre un blocco di codice in un metodo separato, ma le variabili locali lo impediscono.
- L'espressione calcolata nella variabile e utile in altri metodi della classe.
- La variabile temporanea e usata in piu punti del metodo e la sua sostituzione migliora la leggibilita.
- Si vuole ridurre il numero di variabili locali per semplificare un metodo lungo.

## Quando NON usarlo

- La variabile temporanea e un accumulatore (modificata piu volte, es. in un loop).
- L'espressione da estrarre ha effetti collaterali visibili (es. modifica lo stato dell'oggetto).
- La variabile e usata in un contesto performance-critical e il metodo query verrebbe chiamato molte volte (valutare caching o memoization).
- L'estrazione creerebbe un metodo query che accede a troppi campi della classe (odore di Feature Envy).
- La variabile e un risultato intermedio usato solo per chiarezza (in quel caso meglio usare Introduce Explaining Variable).

## Vantaggi

- Riduce il numero di variabili locali, semplificando i metodi.
- Abilita Extract Method: senza variabili locali, il codice puo essere facilmente estratto.
- Promuove il riuso: la nuova query puo essere chiamata da altri metodi.
- Rende esplicita la dipendenza: la query e un punto unico per l'espressione calcolata.
- Riduce l'accoppiamento locale: il metodo non dipende piu da una variabile temporanea.

## Svantaggi

- Puo causare problemi di performance se la query e costosa e chiamata piu volte (invece di una singola variabile memorizzata).
- Aumenta il numero di metodi nella classe.
- Puo nascondere effetti collaterali se la query non e pura (side-effect-free).
- Se la query accede a molti campi dell'oggetto, potrebbe indicare un problema di coesione.

## Regole

1. La variabile temporanea DEVE essere assegnata una sola volta (essere effettivamente "final").
2. Dopo la sostituzione, la variabile DEVE essere rimossa dal metodo.
3. Il metodo query NON DEVE avere effetti collaterali osservabili (deve essere una "query" pura).
4. Se la variabile era dichiarata `final`, il metodo query puo essere piu volte invocato senza rischi.
5. Il metodo query DEVE compilare e superare i test dopo ogni sostituzione.

## Best Practices

- Dichiarare la variabile come `final` prima di iniziare il refactoring, per verificare che sia assegnata una sola volta.
- Assicurarsi che il metodo query sia side-effect-free: se l'espressione modifica lo stato, il refactoring non e applicabile.
- Se il metodo query viene chiamato molte volte e l'espressione e costosa, considerare la memoization.
- Usare l'IDE per eseguire automaticamente "Introduce Method" sull'espressione.
- Preferire metodi query `private` se l'espressione non e utile esternamente.

## Errori comuni

- Applicare Replace Temp with Query a variabili accumulatore (modificate in loop), il che cambierebbe il comportamento perche la query restituirebbe un valore diverso a ogni chiamata.
- Creare metodi query con effetti collaterali (modificano stato).
- Non rimuovere la variabile temporanea dopo la sostituzione, lasciando codice morto.
- Introdurre problemi di performance chiamando la query piu volte invece della variabile singola.
- Estrarre espressioni che dipendono da variabili modificate da altri blocchi di codice.

## Esempi

### ✅ Buon esempio

```java
// PRIMA: variabile temporanea che impedisce l'estrazione
public class OrderService {
    private Customer customer;
    private List<Item> items;

    public double calculateTotal() {
        double basePrice = items.stream()
                .mapToDouble(i -> i.getPrice() * i.getQuantity())
                .sum();
        double discount = basePrice * (customer.isPremium() ? 0.10 : 0.05);
        double tax = basePrice * 0.08;
        return basePrice - discount + tax;
    }
}

// DOPO: variabili sostituite da metodi query
public class OrderService {
    private Customer customer;
    private List<Item> items;

    public double calculateTotal() {
        return getBasePrice() - getDiscount() + getTax();
    }

    private double getBasePrice() {
        return items.stream()
                .mapToDouble(i -> i.getPrice() * i.getQuantity())
                .sum();
    }

    private double getDiscount() {
        return getBasePrice() * (customer.isPremium() ? 0.10 : 0.05);
    }

    private double getTax() {
        return getBasePrice() * 0.08;
    }
}
```

Le variabili temporanee `basePrice`, `discount` e `tax` sono state sostituite da metodi query. Il metodo `calculateTotal` ora opera a un singolo livello di astrazione. Ogni query e riutilizzabile e l'estrazione di ulteriori metodi e ora possibile senza dover passare variabili locali.

### ❌ Cattivo esempio

```java
// ERRATO: variabile accumulatore modificata in un loop
public class InventoryService {
    private List<Warehouse> warehouses;

    public int getTotalStock() {
        int total = 0;
        for (Warehouse w : warehouses) {
            total += w.getStock();
        }
        return total;
    }

    // Tentativo errato di Replace Temp with Query
    public int getTotalStockErrato() {
        int total = getRunningTotal(); // ERRORE: ogni chiamata restituisce un valore diverso
        return total;
    }

    private int getRunningTotal() {
        // Questo non funziona: il loop non ha senso senza un accumulatore
        int total = 0;
        for (Warehouse w : warehouses) {
            total += w.getStock();
        }
        return total;
    }
}
```

L'esempio errato mostra perche Replace Temp with Query non funziona su accumulatori. In questo caso, il refactoring corretto e estrarre l'intero calcolo in un metodo `getTotalStockQuery()` che restituisce direttamente la somma, senza passare per una variabile temporanea.

## Checklist

- [ ] La variabile temporanea e assegnata una sola volta (non e un accumulatore).
- [ ] La variabile e stata dichiarata `final` prima del refactoring per verifica.
- [ ] Il metodo query non ha effetti collaterali.
- [ ] La variabile temporanea e stata rimossa dopo la sostituzione.
- [ ] Il metodo chiamante e ancora leggibile (non peggiorato).
- [ ] I test passano dopo ogni sostituzione.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[extract-method|Extract Method]] | dipendente | Replace Temp with Query abilita Extract Method eliminando variabili locali |
| [[introduce-explaining-variable|Introduce Explaining Variable]] | alternativo | Usare quando la variabile serve solo per chiarezza e non per abilitare estrazione |
| [[split-temporary-variable|Split Temporary Variable]] | propedeutico | Se la variabile e riassegnata, prima dividerla poi applicare Replace Temp with Query |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler, 2nd ed.) | 6 | p.158 | Composing Methods -- Replace Temp with Query |
| Clean Code (Martin) | 6 | p.95 | Oggetti vs. strutture dati -- preferire query a variabili pubbliche |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
