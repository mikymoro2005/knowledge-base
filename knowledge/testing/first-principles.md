---
dg-publish: true
graph-id: "first-principles"
category: "testing"
tags: [testing, clean-code]
created: 2026-06-29
---

# F.I.R.S.T. Principles

> **Categoria**: testing
> **Priorita**: HIGH
> **ID Grafo**: `first-principles`

---

## Descrizione

I test di qualita' seguono l'acronimo F.I.R.S.T.: Fast (i test devono essere veloci per essere eseguiti frequentemente), Independent (i test non devono dipendere l'uno dall'altro), Repeatable (i test devono funzionare in qualsiasi ambiente), Self-Validating (i test devono avere output booleano: pass o fail), Timely (i test devono essere scritti prima del codice di produzione, seguendo TDD).

## Quando usarlo

- Come criterio di qualita' per ogni test unitario scritto
- Durante la progettazione di una suite di test — verificare che ogni test rispetti tutti e cinque i principi
- In code review, per valutare la qualita' dei test
- Quando si rifattorizza una suite di test esistente che e' lenta o inaffidabile
- Prima di aggiungere nuovi test a una suite esistente

## Quando NON usarlo

- In test di integrazione che per natura richiedono ambienti specifici (Repeatable e' piu' difficile)
- In test E2E che sono tipicamente lenti (Fast e' difficile da raggiungere)
- In test di performance o carico dove la velocita' non e' l'obiettivo primario
- In smoke test rapidi su ambiente di staging (possono essere meno rigorosi)

## Vantaggi

- Test veloci incoraggiano l'esecuzione frequente, che cattura i bug prima
- Test indipendenti possono essere eseguiti in parallelo, riducendo i tempi di CI/CD
- Test ripetibili danno fiducia che il fallimento sia reale, non ambientale
- Test self-validating eliminano l'interpretazione umana — pass/fail e' inequivocabile
- Test timely (TDD) portano a codice meglio progettato e testabile

## Svantaggi

- Richiedono disciplina: e' facile scrivere test che dipendono dall'ordine di esecuzione
- Mantenere i test veloci puo' richiedere sforzi aggiuntivi di mock e disaccoppiamento
- Test indipendenti richiedono setup ripetuto, che puo' essere verboso
- La ripetibilita' richiede di eliminare tutte le dipendenze esterne (DB, rete, filesystem)
- Scrivere test prima del codice richiede un cambiamento culturale nel team

## Regole

1. **Fast**: ogni test deve essere eseguibile in millisecondi — secondi al massimo
2. **Independent**: i test non devono dipendere l'uno dall'altro — nessun ordine di esecuzione, nessuno stato condiviso
3. **Repeatable**: i test devono funzionare in qualsiasi ambiente — locale, CI, server di produzione, senza rete
4. **Self-Validating**: il test deve avere output booleano — pass o fail, nessuna interpretazione manuale
5. **Timely**: i test devono essere scritti prima del codice di produzione (TDD)
6. Un test che viola uno di questi principi e' un test di qualita' inferiore

## Best Practices

- Usare mock e stub per eliminare dipendenze lente (DB, API esterne, filesystem)
- Ogni test deve creare i propri dati di test — non condividere stato con altri test
- Non usare variabili statiche o campi condivisi tra test
- Usare BeforeEach/Setup per creare dati freschi prima di ogni test
- Evitare di usare file di configurazione esterni o variabili d'ambiente nei test
- Assicurarsi che i test producano solo output pass/fail — niente log da ispezionare manualmente
- Eseguire i test dopo ogni modifica al codice (qualche secondo di attesa, non minuti)

## Errori comuni

- Test che dipendono dall'ordine di esecuzione (es. un test assume che un altro abbia creato dati)
- Test che usano database condivisi o file su filesystem — falliscono se cancellati
- Test che richiedono rete o API esterne — falliscono se la rete non e' disponibile
- Test che producono output su console e richiedono ispezione manuale per validazione
- Test scritti dopo il codice di produzione e quindi influenzati dall'implementazione
- Suite di test che richiedono minuti per essere eseguite e quindi vengono eseguite raramente
- Test che passano in locale ma falliscono in CI per differenze ambientali

## Esempi

### ✅ Buon esempio

```java
// Test F.I.R.ST. compliant: veloce, indipendente, ripetibile, self-validating, tempestivo

public class PriceCalculatorTest {

    @Test
    void shouldCalculateDiscountedPriceForPremiumCustomers() {
        // BUILD — dati creati localmente, senza dipendenze esterne
        Customer customer = new Customer(CustomerType.PREMIUM);
        PriceCalculator calculator = new PriceCalculator();
        Money basePrice = Money.of(100.00);

        // OPERATE
        Money discountedPrice = calculator.calculatePrice(customer, basePrice);

        // CHECK — output booleano, nessuna ispezione manuale
        assertEquals(Money.of(90.00), discountedPrice);
    }

    @Test
    void shouldApplyFullPriceForRegularCustomers() {
        Customer customer = new Customer(CustomerType.REGULAR);
        PriceCalculator calculator = new PriceCalculator();
        Money basePrice = Money.of(100.00);

        Money finalPrice = calculator.calculatePrice(customer, basePrice);

        assertEquals(Money.of(100.00), finalPrice);
    }

    @Test
    void shouldThrowExceptionForNullCustomer() {
        PriceCalculator calculator = new PriceCalculator();
        assertThrows(IllegalArgumentException.class,
            () -> calculator.calculatePrice(null, Money.of(100.00)));
    }
}
```

Ogni test crea i propri dati (indipendente). Nessuna dipendenza esterna (veloce, ripetibile). Output booleano con assertion (self-validating). Il test e' scritto prima dell'implementazione (timely). I test possono essere eseguiti in qualsiasi ordine o in parallelo.

### ❌ Cattivo esempio

```java
// Test NON F.I.R.S.T.: lento, dipendente, non ripetibile, non self-validating, tardivo

public class OrderProcessingTest {

    private static List<String> processedOrders = new ArrayList<>();  // stato condiviso!

    @Test
    void testProcessOrder() throws Exception {
        // Dipende da database reale — lento, non ripetibile
        DatabaseConnection conn = new DatabaseConnection("jdbc:postgresql://prod-db:5432/orders");
        conn.connect();
        Order order = conn.fetchOrder("ord-123");

        // Dipende dall'ordine di esecuzione — assume che un altro test abbia inserito l'ordine
        assertNotNull(order);

        OrderProcessor processor = new OrderProcessor();
        processor.process(order);
        processedOrders.add(order.getId());

        // Output su console per validazione manuale
        System.out.println("Processed order: " + order.getId());
        System.out.println("Total: " + order.getTotal());
        // Lo sviluppatore deve leggere il log per verificare — NON self-validating!
    }

    @Test
    void testAnotherProcess() throws Exception {
        // Dipende dall'ordine — processedOrders potrebbe contenere dati da test precedenti
        DatabaseConnection conn = new DatabaseConnection("jdbc:postgresql://prod-db:5432/orders");
        conn.connect();

        // Dipende dal test precedente
        assertTrue(processedOrders.size() > 0);
        // ...
    }
}
```

Il test dipende da un database reale (lento, non ripetibile, non veloce). Usa stato statico condiviso tra test (non indipendente). Produce output su console che richiede ispezione manuale (non self-validating). Scritto dopo l'implementazione (non timely). Fallisce se il database non e' disponibile, se l'ordine "ord-123" non esiste, se i test vengono eseguiti in ordine diverso.

## Checklist

- [ ] **Fast**: il test viene eseguito in millisecondi
- [ ] **Independent**: il test non dipende da altri test (nessuno stato condiviso)
- [ ] **Repeatable**: il test funziona in qualsiasi ambiente (locale, CI, senza rete)
- [ ] **Self-Validating**: il test ha output booleano pass/fail
- [ ] **Timely**: il test e' stato scritto prima del codice di produzione
- [ ] Il test non usa database, rete o filesystem
- [ ] Il test crea i propri dati — non si affida a dati esistenti
- [ ] Il test puo' essere eseguito in qualsiasi ordine rispetto agli altri test

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[unit-tests|Unit Tests]] | prerequisite | Fondamenti dei test unitari e TDD |
| [[clean-tests|Clean Tests]] | related | Come scrivere test puliti che rispettano F.I.R.S.T. |
| [[test-structure|Test Structure]] | related | BUILD-OPERATE-CHECK per strutturare test F.I.R.S.T. |
| [[error-handling|Error Handling]] | related | I test devono coprire casi di errore (Self-Validating) |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | Ch. 9 | p. 121-134 | Unit Tests — F.I.R.S.T. Principles |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
