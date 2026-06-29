---
dg-publish: true
graph-id: "inline-method"
category: "refactoring"
tags: [refactoring, refactoring]
created: 2026-06-29
---

# Inline Method

> **Categoria**: refactoring
> **Priorita**: MEDIUM
> **ID Grafo**: `refactoring-inline-method`

---

## Descrizione

Quando il corpo di un metodo e altrettanto chiaro del suo nome, si sostituiscono tutte le chiamate con il corpo del metodo stesso e lo si elimina. E l'operazione inversa di Extract Method. L'inlining rimuove l'indirezione non necessaria, semplificando il flusso di chiamate quando la separazione non porta piu benefici.

## Quando usarlo

- Il corpo del metodo e piu chiaro del suo nome (l'indirezione non sta guadagnando il suo costo).
- Si ha una decomposizione eccessiva o maldestra: metodi troppo corti o che delegano senza aggiungere valore.
- Si sta preparando un altro refactoring e l'inlining semplifica la mossa (es. prima di Move Method o Replace Method with Method Object).
- Un metodo e utilizzato da un solo chiamante e il suo contenuto e banale.

## Quando NON usarlo

- Il metodo e polimorfico (sottoclassi lo sovrascrivono) -- l'inlining romperebbe il polimorfismo.
- Il metodo fornisce un livello di astrazione utile che rende il codice chiamante piu leggibile.
- Il metodo e utilizzato in molti punti e l'inlining causerebbe duplicazione massiccia.
- Il metodo fa parte di un'interfaccia pubblica e il suo inlining violerebbe l'incapsulamento.
- Il metodo e in un hot-path e l'inlining e puramente estetico (il JIT inlinea gia automaticamente).

## Vantaggi

- Riduce il numero di metodi, semplificando la navigazione del codice.
- Elimina indirezione non necessaria, rendendo il flusso piu diretto.
- Prepara il terreno per altri refactoring (es. Extract Method con una decomposizione migliore).
- Rimuove metodi che fungono solo da wrapper senza aggiungere valore semantico.

## Svantaggi

- Puo aumentare la duplicazione se il metodo era chiamato da piu punti.
- Puo ridurre la leggibilita se il metodo incorporato e complesso.
- Elimina un punto di variazione: se in futuro servisse un override polimorfico, bisognerebbe rieseguire Extract Method.
- Rimuove la documentazione implicita che il nome del metodo forniva.

## Regole

1. Il metodo NON deve essere polimorfico: nessuna sottoclasse deve sovrascriverlo.
2. Il corpo del metodo deve essere piu chiaro o almeno ugualmente chiaro del suo nome.
3. Dopo l'inlining, rimuovere il metodo originale.
4. Verificare che tutte le chiamate siano state sostituite prima di eliminare il metodo.
5. Se il metodo ha chiamate ricorsive, l'inlining non e possibile.

## Best Practices

- Preferire l'inlining quando il corpo del metodo e una singola riga o una semplice espressione.
- Eseguire l'inlining automatico dell'IDE per garantirne la correttezza.
- Dopo l'inlining, verificare che il codice risultante non abbia perso chiarezza.
- Se il metodo era documentato con JavaDoc, spostare la documentazione utile come commento inline.
- Considerare l'inlining come passo intermedio prima di un Extract Method con una decomposizione migliore.

## Errori comuni

- Inlinare un metodo polimorfico, rompendo le sottoclassi che lo sovrascrivono.
- Inlinare un metodo usato in molti punti, creando duplicazione massiccia.
- Mantenere il metodo dopo aver inlineato tutte le chiamate (dead code).
- Non aggiornare i commenti o la documentazione che si riferivano al metodo originale.
- Inlinare un metodo che faceva parte di un'interfaccia pubblica, esponendo dettagli implementativi.

## Esempi

### ✅ Buon esempio

```java
// PRIMA: metodo che aggiunge solo indirezione
public class OrderReport {
    private List<Order> orders;

    public void printOrders() {
        orders.forEach(this::printOrderDetails);
    }

    private void printOrderDetails(Order order) {
        System.out.printf("Ordine #%d: %.2f%n", order.getId(), order.getTotal());
    }
}

// DOPO: inline del metodo banale
public class OrderReport {
    private List<Order> orders;

    public void printOrders() {
        orders.forEach(order ->
            System.out.printf("Ordine #%d: %.2f%n", order.getId(), order.getTotal())
        );
    }
}
```

Il metodo `printOrderDetails` era un wrapper banale che non aggiungeva valore semantico. Dopo l'inlining, il codice e piu diretto e ugualmente leggibile. Il corpo dell'ex-metodo e altrettanto chiaro del nome che aveva.

### ❌ Cattivo esempio

```java
// PRIMA: metodo con nome descrittivo
public class PaymentProcessor {

    public void processPayment(Order order) {
        validatePayment(order);
        charge(order);
        sendConfirmation(order);
    }

    private void validatePayment(Order order) {
        if (order.getTotal() <= 0) {
            throw new IllegalArgumentException("Importo non valido");
        }
    }

    private void charge(Order order) { /* ... logica complessa ... */ }

    private void sendConfirmation(Order order) {
        emailService.send(order.getCustomer().getEmail(), "Conferma pagamento");
    }
}

// DOPO: inline eccessivo che ha peggiorato la leggibilita
public class PaymentProcessor {

    public void processPayment(Order order) {
        if (order.getTotal() <= 0) {
            throw new IllegalArgumentException("Importo non valido");
        }
        // ... logica complessa di charge ...
        emailService.send(order.getCustomer().getEmail(), "Conferma pagamento");
    }
}
```

L'inlining di `validatePayment` ha appiattito il livello di astrazione: ora validazione, addebito e notifica sono tutti allo stesso livello, rendendo il metodo principale meno leggibile. Inoltre, se la validazione dovesse cambiare, bisognera modificare questo metodo invece di un metodo separato.

## Checklist

- [ ] Il metodo NON e polimorfico (nessuna sottoclasse lo sovrascrive).
- [ ] Il corpo del metodo e piu o ugualmente chiaro del nome.
- [ ] Tutte le chiamate sono state sostituite con il corpo del metodo.
- [ ] Il metodo originale e stato rimosso (nessun dead code).
- [ ] I test passano dopo l'inlining.
- [ ] Il codice risultante e ancora leggibile e manutenibile.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[extract-method|Extract Method]] | opposto | Inline Method e l'operazione inversa di Extract Method |
| [[move-method|Move Method]] | complementare | Spesso si inlinea un metodo prima di spostarlo in un'altra classe |
| [[inline-class|Inline Class]] | analogo | Stessa logica applicata a livello di classe |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler, 2nd ed.) | 6 | p.155 | Composing Methods -- Inline Method |
| Clean Code (Martin) | 3 | p.35 | Discussione su quando l'indirezione e utile vs. eccessiva |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
