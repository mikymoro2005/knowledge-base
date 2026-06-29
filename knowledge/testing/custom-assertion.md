# Custom Assertion

> **Categoria**: testing
> **Priorità**: HIGH
> **ID Grafo**: `custom-assertion`

---

## Descrizione

Il Custom Assertion è un metodo di verifica specifico del dominio che confronta solo gli attributi rilevanti di un oggetto, utilizzando una logica di uguaglianza definita per il test (non Object.equals()). Incapsula la logica di asserzione in un metodo riutilizzabile, riducendo la duplicazione e migliorando la leggibilità dei test.

## Quando usarlo

- Quando si confrontano oggetti complessi e si è interessati solo a un sottoinsieme di attributi
- Quando la stessa logica di asserzione appare in piu test (estrarre un Custom Assertion)
- Quando Object.equals() non e configurato per l'uguaglianza desiderata nel test
- Per migliorare i messaggi di fallimento con descrizioni semantiche specifiche del dominio
- In combinazione con test data-driven per verificare oggetti risultato

## Quando NON usarlo

- Quando Object.equals() e sufficiente e non serve logica aggiuntiva
- Quando il metodo di asserzione personalizzato e usato una sola volta (preferire assert inline)
- Quando nasconde dettagli importanti del confronto che dovrebbero essere visibili nel test
- Quando la logica di asserzione e piu complessa del test stesso (sintomo di test mal progettato)

## Vantaggi

- Riduce la duplicazione del codice di asserzione tra test multipli
- Migliora la leggibilita: il nome del metodo descrive semanticamente cosa viene verificato
- Messaggi di fallimento piu descrittivi e specifici del dominio
- Isola la logica di confronto in un punto singolo, facile da aggiornare
- Permette di ignorare campi irrilevanti (timestamp, ID generati, metadati)

## Svantaggi

- Aggiunge complessita alla codebase del test (manutenzione di metodi aggiuntivi)
- Se non aggiornato, puo nascondere regressioni ignorando campi che diventano rilevanti
- Rischio di creare troppi Custom Assertion specializzati, frammentando la logica
- Puo allontanare la lettura del test dalla comprensione immediata di cosa viene verificato

## Regole

1. Un Custom Assertion deve verificare UNO e UN SOLO concetto logico (es. "uguaglianza dell'ordine", non "uguaglianza dell'ordine E validita del pagamento")
2. Il nome del metodo deve descrivere COSA viene confrontato, non come (assertOrderEquals, non assertOrderFieldsOneByOne)
3. Ogni Custom Assertion DEVE produrre messaggi di fallimento descrittivi per ogni campo confrontato
4. Mantenere i Custom Assertion nella stessa directory/package dei test che li usano, non nel codice di produzione

## Best Practices

- Usare nomi che iniziano con `assert` per coerenza con JUnit (es. `assertOrderEquals`, `assertCustomerMatch`)
- Includere parametri per i valori attesi e actual, seguendo la convenzione di JUnit (expected, actual)
- Utilizzare `assertEquals` con messaggi descrittivi per ogni campo all'interno del Custom Assertion
- Documentare brevemente quali campi vengono confrontati e quali ignorati
- Preferire librerie come AssertJ per costruire Custom Assertion fluent (es. `assertThat(order).hasId(1).hasStatus("SHIPPED")`)

## Errori comuni

- Creare Custom Assertion che confrontano TUTTI i campi, duplicando di fatto Object.equals()
- Ignorare silenziosamente campi importanti senza documentarlo (future regressioni)
- Lanciare eccezioni generiche invece di usare le assertion di JUnit (perdita del messaggio di fallimento)
- Posizionare i Custom Assertion nel codice di produzione, creando dipendenza da framework di test
- Creare metodi troppo generici che accettano Object e fanno cast interni (perdita di type safety)

## Esempi

### Buon esempio

```java
import static org.junit.jupiter.api.Assertions.*;

class OrderAssertions {

    public static void assertOrderEquals(Order expected, Order actual, String message) {
        assertEquals(expected.getId(), actual.getId(), message + " -> id mismatch");
        assertEquals(expected.getStatus(), actual.getStatus(), message + " -> status mismatch");
        assertEquals(expected.getTotal(), actual.getTotal(), 0.01, message + " -> total mismatch");
        // timestamps, audit fields, and internal IDs are intentionally ignored
    }

    public static void assertOrderEquals(Order expected, Order actual) {
        assertOrderEquals(expected, actual, "");
    }
}

class OrderServiceTest {

    @Test
    void shouldApplyDiscountToOrder() {
        Order input = new Order(1, "PENDING", 100.0, LocalDateTime.now());
        Order expected = new Order(1, "DISCOUNTED", 90.0, LocalDateTime.now());

        Order result = orderService.applyDiscount(input, 10.0);

        OrderAssertions.assertOrderEquals(expected, result, "applyDiscount failed");
    }
}
```

### Cattivo esempio

```java
import static org.junit.jupiter.api.Assertions.*;

class OrderServiceTest {

    @Test
    void shouldApplyDiscountToOrder() {
        Order input = new Order(1, "PENDING", 100.0, LocalDateTime.now());

        Order result = orderService.applyDiscount(input, 10.0);

        // Duplicated assertion logic -- what if we need to change what we compare?
        assertEquals(1, result.getId(), "id mismatch");
        assertEquals("DISCOUNTED", result.getStatus(), "status mismatch");
        assertEquals(90.0, result.getTotal(), 0.01, "total mismatch");
        // No explanation why timestamps are NOT checked
        // Repeated in every test -- copy-paste maintenance nightmare
    }

    @Test
    void shouldApplyLoyaltyDiscount() {
        Order input = new Order(2, "PENDING", 200.0, LocalDateTime.now());

        Order result = orderService.applyDiscount(input, 15.0);

        // Same assertions duplicated
        assertEquals(2, result.getId(), "id mismatch");
        assertEquals("DISCOUNTED", result.getStatus(), "status mismatch");
        assertEquals(170.0, result.getTotal(), 0.01, "total mismatch");
    }
}
```

## Checklist

- [ ] Il Custom Assertion ha un nome che inizia con `assert` e descrive semanticamente la verifica
- [ ] Il metodo confronta SOLO gli attributi rilevanti per il concetto logico
- [ ] Ogni confronto produce un messaggio di fallimento descrittivo
- [ ] Il Custom Assertion e collocato nel codice di test (non in produzione)
- [ ] I campi ignorati sono documentati con un commento
- [ ] Il metodo e riutilizzato da almeno due test (altrimenti valutare se e necessario)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Test Code Duplication](test-anti-patterns.md) | risolve | Custom Assertion elimina la duplicazione della logica di asserzione |
| [Data-Driven Test](data-driven-test.md) | complementare | I Custom Assertion verificano i risultati dei test data-driven |
| [Guard Assertion](guard-assertion.md) | complementare | Guard Assertion verifica precondizioni, Custom Assertion verifica risultati |
| [Test Double Comparison](test-double-comparison.md) | correlato | Scelta tra State Verification (Custom Assertion) e Behavior Verification |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| xUnit Test Patterns | Custom Assertion | p. 580-583 | Definizione e motivazioni |
| xUnit Test Patterns | Assertion Method | p. 577-579 | Categoria dei metodi di asserzione |
| xUnit Test Patterns | Verification | p. 475-487 | Pattern di verifica |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
