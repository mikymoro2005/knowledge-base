---
---

# Test Structure (BUILD-OPERATE-CHECK)

> **Categoria**: testing
> **Priorita**: HIGH
> **ID Grafo**: `test-structure`

---

## Descrizione

La struttura di un test deve seguire il pattern BUILD-OPERATE-CHECK (noto anche come Arrange-Act-Assert): prima si costruiscono i dati di test (BUILD), poi si opera su quei dati invocando il metodo da testare (OPERATE), infine si verifica che l'operazione abbia prodotto i risultati attesi (CHECK). Un test dovrebbe avere idealmente un solo assert per verificare un singolo concetto. I test non devono saltare casi banali — anche i casi semplici documentano il comportamento atteso. Vanno testati i boundary conditions e, in modo esaustivo, le aree vicine a bug recenti (i bug tendono a clusterizzare). I test devono essere veloci.

## Quando usarlo

- In ogni test unitario, come struttura standard e riconoscibile
- Quando si scrivono test che fungono da documentazione del comportamento del sistema
- In code review, per verificare rapidamente che un test sia ben strutturato
- Durante il refactoring di test legacy che mescolano setup, azione e verifica
- Quando si aggiungono test per bug fix — testare il boundary e i dintorni

## Quando NON usarlo

- In test di integrazione complessi dove le fasi di setup e verifica sono distribuite su piu' operazioni
- In test di accettazione BDD che usano Given-When-Then (e' lo stesso pattern, ma con nome diverso)
- In test di property-based dove i dati sono generati automaticamente
- In script di test di esplorazione monouso

## Vantaggi

- Struttura chiara e universalmente riconoscibile: si sa sempre dove cercare setup, azione e verifica
- Isolamento immediato del fallimento: se un test fallisce, la sezione CHECK indica cosa non ha funzionato
- Incoraggia test focalizzati su un singolo concetto
- I test diventano leggibili come una specifica: "dato X, quando faccio Y, allora Z"
- Facilita la manutenzione: ogni sezione ha una responsabilita' chiara

## Svantaggi

- Puo' portare a duplicazione di setup tra test simili (mitigabile con metodi helper o @BeforeEach)
- Rischio di test troppo rigidi: ogni test isola un solo comportamento, il numero di test cresce
- In scenari complessi, la sezione BUILD puo' diventare molto lunga
- Alcuni test potrebbero richiedere CHECK distribuiti su piu' punti (violando il singolo concetto)

## Regole

1. Ogni test deve avere tre sezioni separate visivamente: BUILD, OPERATE, CHECK (separate da blank line)
2. BUILD (Arrange): crea i dati di test, configura i mock, prepara lo stato iniziale
3. OPERATE (Act): invoca il metodo sotto test con una singola chiamata
4. CHECK (Assert): verifica che il risultato sia quello atteso con un singolo assert
5. Un test = un assert = un concetto (idealmente)
6. Non saltare test per casi triviali — ogni comportamento merita un test dedicato
7. Testare i boundary conditions (valori limite, empty, null, zero, massimi)
8. Testare esaustivamente vicino ai bug recenti (i bug tendono a clusterizzare)
9. I test devono essere veloci — se un test e' lento, rivedere le dipendenze

## Best Practices

- Separare BUILD, OPERATE e CHECK con una blank line per leggibilita' immediata
- Usare nomi di variabili descrittivi nella sezione BUILD (es. `emptyOrder`, `premiumCustomer`)
- Limitare OPERATE a una singola chiamata di metodo — non fare piu' azioni
- In CHECK, preferire assert singoli o assert multipli che verificano lo stesso concetto
- Scrivere test per i casi limite: liste vuote, valori null, stringhe vuote, zero, valori massimi
- Quando si fixa un bug, scrivere prima un test che lo riproduce, poi testare i casi adiacenti
- Mantenere ogni test sotto le 10-15 righe totali

## Errori comuni

- Mischiare BUILD, OPERATE e CHECK senza separazione — il test e' illeggibile
- Avere piu' operazioni (OPERATE) nello stesso test — non si sa quale ha causato il fallimento
- Multipli assert che verificano concetti diversi — se fallisce, non si sa cosa si e' rotto
- Non testare i casi triviali ("tanto e' ovvio che funziona") — i casi triviali documentano il contratto
- Non testare i boundary conditions (valori limite, array vuoti, null)
- Ignorare i dintorni di un bug fix — i bug tendono a presentarsi in cluster
- Test lenti che scoraggiano l'esecuzione frequente

## Esempi

### ✅ Buon esempio

```java
public class ShoppingCartTest {

    @Test
    void shouldCalculateTotalWithMultipleItems() {
        // BUILD
        ShoppingCart cart = new ShoppingCart();
        cart.addItem(new Item("Laptop", new BigDecimal("999.99")));
        cart.addItem(new Item("Mouse", new BigDecimal("19.99")));

        // OPERATE
        BigDecimal total = cart.calculateTotal();

        // CHECK
        assertEquals(new BigDecimal("1019.98"), total);
    }

    @Test
    void shouldReturnZeroForEmptyCart() {
        // BUILD — carrello vuoto (caso boundary)
        ShoppingCart cart = new ShoppingCart();

        // OPERATE
        BigDecimal total = cart.calculateTotal();

        // CHECK
        assertEquals(BigDecimal.ZERO, total);
    }

    @Test
    void shouldThrowExceptionWhenAddingNullItem() {
        // BUILD
        ShoppingCart cart = new ShoppingCart();

        // OPERATE + CHECK — boundary condition: null
        assertThrows(IllegalArgumentException.class,
            () -> cart.addItem(null));
    }

    @Test
    void shouldApplyMaxQuantityOf99() {
        // BUILD — boundary condition: valore massimo
        ShoppingCart cart = new ShoppingCart();

        // OPERATE
        cart.addItem(new Item("Laptop", new BigDecimal("999.99")), 99);

        // CHECK
        assertEquals(1, cart.getItemCount()); // solo un item
        assertEquals(99, cart.getQuantity("Laptop"));
    }

    @Test
    void shouldRejectQuantityOver99() {
        // BUILD — boundary condition: oltre il massimo
        ShoppingCart cart = new ShoppingCart();

        // OPERATE + CHECK
        assertThrows(IllegalArgumentException.class,
            () -> cart.addItem(new Item("Laptop", new BigDecimal("999.99")), 100));
    }
}
```

Ogni test segue BUILD-OPERATE-CHECK con blank line di separazione. Un singolo assert per test. I test coprono casi normali, casi boundary (carrello vuoto, quantita' massima, superamento limite) e casi di errore (item null). I test sono brevi e veloci.

### ❌ Cattivo esempio

```java
public class ShoppingCartTest {

    @Test
    public void testCart() {
        // BUILD, OPERATE e CHECK mischiati
        ShoppingCart cart = new ShoppingCart();
        cart.addItem(new Item("Laptop", new BigDecimal("999.99")));
        cart.addItem(new Item("Mouse", new BigDecimal("19.99")));

        // Primo assert
        BigDecimal total = cart.calculateTotal();
        assertEquals(new BigDecimal("1019.98"), total);

        // Seconda operazione — OPERATE aggiuntivo!
        cart.removeItem("Mouse");

        // Altro assert — secondo concetto
        BigDecimal totalAfterRemove = cart.calculateTotal();
        assertEquals(new BigDecimal("999.99"), totalAfterRemove);

        // Non testa casi boundary
        // Non testa errori
        // Non testa valori limite
    }
}
```

BUILD, OPERATE e CHECK sono mischiati. Ci sono due operazioni distinte (calculateTotal e removeItem) e due concetti (calcolo totale e rimozione item) nello stesso test. Se il test fallisce, non si capisce quale dei due comportamenti si e' rotto. Non vengono testati i casi boundary (carrello vuoto, null, quantita' massima).

## Checklist

- [ ] Il test ha le tre sezioni BUILD, OPERATE, CHECK (visibilmente separate)
- [ ] La sezione OPERATE contiene una singola chiamata al metodo sotto test
- [ ] La sezione CHECK contiene un singolo assert (o assert multipli per lo stesso concetto)
- [ ] Sono testati i casi normali
- [ ] Sono testati i casi boundary (valori limite, zero, null, massimi, minimi)
- [ ] Sono testati i casi di errore attesi
- [ ] Il test e' veloce (millisecondi)
- [ ] Il test e' breve (meno di 15 righe)
- [ ] I dintorni di bug recenti sono testati esaustivamente

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[clean-tests|Clean Tests]] | related | BUILD-OPERATE-CHECK come parte di test puliti |
| [[unit-tests|Unit Tests]] | prerequisite | Fondamenti dei test unitari e TDD |
| [[first-principles|F.I.R.S.T.]] | prerequisite | I test devono essere Fast, Independent, Repeatable, Self-Validating, Timely |
| [[small-functions|Small Functions]] | related | Funzioni piccole sono piu' facili da testare con BUILD-OPERATE-CHECK |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | Ch. 9 | p. 121-134 | Unit Tests — BUILD-OPERATE-CHECK, boundary conditions, test clustering |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
