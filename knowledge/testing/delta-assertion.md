# Delta Assertion

> **Categoria**: testing
> **Priorità**: HIGH
> **ID Grafo**: `delta-assertion`

---

## Descrizione

Il Delta Assertion e una tecnica di verifica che confronta lo stato pre-esercizio con lo stato post-esercizio del sistema, asserendo sulla differenza (delta) piuttosto che sullo stato finale assoluto. Questo approccio e utile quando lo stato finale esatto e difficile da prevedere o quando il SUT modifica dati esistenti invece di crearne di nuovi.

## Quando usarlo

- Quando il valore finale esatto e imprevedibile (timestamp, contatori, ID generati)
- Quando il SUT modifica dati esistenti (aggiornamento di record, incremento di contatori)
- Quando si testano operazioni di aggiunta a collezioni (es. itemsBefore vs itemsAfter)
- Per testare metodi che producono effetti collaterali misurabili (side effects)
- In contesti concorrenti dove l'ordine di esecuzione non e deterministico

## Quando NON usarlo

- Quando lo stato finale e completamente prevedibile e deterministico (preferire asserzione diretta)
- Quando il delta e sempre costante e noto a priori (es. aggiungere un elemento a una lista vuota)
- Quando il calcolo del delta introduce complessita inutile nel test
- Quando il test diventa meno leggibile a causa del calcolo del delta

## Vantaggi

- Test piu robusti quando i valori esatti non sono prevedibili
- Riduce l'accoppiamento a dettagli implementativi (es. timestamp precisi)
- Chiara separazione tra setup, azione e verifica
- Particolarmente efficace per test di integrazione con database

## Svantaggi

- Puo introdurre variabili di state holder che appesantiscono la lettura del test
- Non verifica lo stato assoluto, solo la variazione (potrebbe nascondere bug di stato iniziale)
- Richiede una misurazione pre-esercizio che potrebbe fallire se il setup non e corretto
- Piu complesso da debuggare quando il delta non e quello atteso

## Regole

1. La misurazione pre-stato DEVE essere effettuata immediatamente prima dell'esercizio del SUT
2. Il calcolo del delta DEVE essere semplice e lineare (una sottrazione, una differenza di size)
3. Asserire SEMPRE sul delta, non sul valore post-stato isolatamente
4. Se il delta e costante e prevedibile, preferire Fresh Fixture e asserzione diretta

## Best Practices

- Dichiarare le variabili pre-stato con nomi che indicano chiaramente "pre" (itemsBefore, countBefore)
- Mantenere la sequenza: (1) misura pre, (2) esercizio, (3) misura post, (4) assert delta
- Quando possibile, combinare con Guard Assertion per verificare che lo stato pre sia valido
- Documentare perche il delta e preferibile all'asserzione diretta nello specifico contesto

## Errori comuni

- Dimenticare di verificare che il delta sia positivo/negativo nel verso corretto
- Introdurre side effect nella misurazione pre-stato (es. chiamare un metodo che modifica lo stato)
- Asserire sul valore post-stato invece che sul delta (perdendo il vantaggio della tecnica)
- Calcolare il delta con logica complessa che merita un test a sua volta

## Esempi

### Buon esempio

```java
import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class ShoppingCartTest {

    @Test
    void shouldIncreaseItemCountWhenAddingItem() {
        ShoppingCart cart = new ShoppingCart();
        cart.addItem(new Item("base-item"));
        int itemsBefore = cart.getItemCount();

        cart.addItem(new Item("new-item"));

        int delta = cart.getItemCount() - itemsBefore;
        assertEquals(1, delta, "Adding one item should increase count by 1");
    }

    @Test
    void shouldIncreaseTotalByItemPriceWhenAddingItem() {
        ShoppingCart cart = new ShoppingCart();
        Item book = new Item("Book", 29.99);
        cart.addItem(book);
        double totalBefore = cart.getTotal();

        cart.addItem(new Item("Pen", 5.50));

        double delta = cart.getTotal() - totalBefore;
        assertEquals(5.50, delta, 0.01, "Total should increase by the price of the added item");
    }
}
```

### Cattivo esempio

```java
import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class ShoppingCartTest {

    @Test
    void shouldIncreaseItemCountWhenAddingItem() {
        ShoppingCart cart = new ShoppingCart();
        cart.addItem(new Item("base-item"));

        cart.addItem(new Item("new-item"));

        // Asserting absolute value -- fragile if setup changes
        assertEquals(2, cart.getItemCount(), "Cart should have 2 items");
    }

    @Test
    void shouldIncreaseTotalByItemPrice() {
        ShoppingCart cart = new ShoppingCart();
        cart.addItem(new Item("Book", 29.99));

        cart.addItem(new Item("Pen", 5.50));

        // Hard-coded expected total -- breaks if Book price changes
        assertEquals(35.49, cart.getTotal(), 0.01, "Total should be sum of prices");
    }
}
```

## Checklist

- [ ] La misurazione pre-stato e immediatamente prima dell'esercizio del SUT
- [ ] Il calcolo del delta e semplice (sottrazione, differenza di size)
- [ ] L'assert e sul delta, non sul valore assoluto post-stato
- [ ] Il verso del delta e verificato (positivo, negativo, zero)
- [ ] Il nome delle variabili pre-stato indica chiaramente "before" o "pre"

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Custom Assertion](custom-assertion.md) | complementare | Delta Assertion puo essere incapsulato in un Custom Assertion |
| [Guard Assertion](guard-assertion.md) | complementare | Guard Assertion verifica che lo stato pre-sia valido prima del delta |
| [Fresh Fixture](shared-fixture.md) | alternativa | Fresh Fixture fornisce stato iniziale deterministico |
| [Database Sandbox](database-sandbox.md) | complementare | Delta Assertion e ideale per operazioni CRUD in sandbox |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| xUnit Test Patterns | Delta Assertion | p. 583-586 | Definizione e pattern completo |
| xUnit Test Patterns | Custom Assertion | p. 580-583 | Confronto con Custom Assertion |
| xUnit Test Patterns | Result Verification | p. 475-478 | Tecniche di verifica |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
