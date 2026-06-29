---
dg-publish: true
graph-id: "clean-tests"
category: "testing"
tags: [testing, clean-code]
created: 2026-06-29
---

# Clean Tests

> **Categoria**: testing
> **Priorita**: HIGH
> **ID Grafo**: `clean-tests`

---

## Descrizione

I test puliti seguono il pattern BUILD-OPERATE-CHECK: costruisci i dati di test, operi su quei dati, verifichi che l'operazione abbia prodotto i risultati attesi. Usano un Domain-Specific Testing Language (DSTL) per rendere i test espressivi e leggibili come documentazione. Applicano il Dual Standard: il codice di test puo' essere leggermente meno efficiente del codice di produzione, ma deve essere altrettanto leggibile. Idealmente, ogni test contiene un solo assert e verifica un singolo concetto.

## Quando usarlo

- In ogni test unitario scritto seguendo TDD
- Quando si scrivono test che devono fungere anche da documentazione del sistema
- In codebase con molti sviluppatori, per garantire consistenza e leggibilita' dei test
- Durante code review: test puliti rendono la review piu' rapida ed efficace
- Quando un test esistente e' troppo complesso e va rifattorizzato

## Quando NON usarlo

- In test di integrazione o E2E dove il pattern BUILD-OPERATE-CHECK potrebbe essere troppo restrittivo
- In test di performance dove l'efficienza e' prioritaria rispetto alla leggibilita'
- In contesti di esplorazione rapida (proof of concept) destinati a essere buttati
- Quando si testano scenari che richiedono necessariamente piu' asserzioni per essere validati

## Vantaggi

- I test sono leggibili come una storia: setup, azione, verifica
- Il DSTL nasconde i dettagli di implementazione e rivela l'intenzione
- Test con un singolo assert isolano immediatamente il fallimento
- I test diventano documentazione eseguibile del sistema
- Riduce la duplicazione nei test grazie a metodi helper del DSTL
- Facilita la manutenzione: quando il comportamento cambia, e' chiaro cosa aggiornare

## Svantaggi

- Richiede investimento iniziale per creare il DSTL (metodi helper, fixture factory)
- Un DSTL troppo astratto puo' nascondere dettagli importanti del test
- Rigore nell'unico assert puo' portare a molti test duplicati per varianti minime
- Il Dual Standard puo' portare a test meno performanti se portato all'estremo
- Difficile da applicare retroattivamente su codebase con test legacy

## Regole

1. Seguire il pattern BUILD-OPERATE-CHECK in ogni test (con sezioni separate da blank line)
2. Creare un Domain-Specific Testing Language (DSTL) per rendere i test espressivi
3. Applicare il Dual Standard: il codice di test puo' essere meno efficiente ma non meno leggibile
4. Un test dovrebbe idealmente avere un singolo assert (one assert per test)
5. Ogni test deve verificare un singolo concetto — non testare cose diverse nello stesso test
6. I nomi dei test devono descrivere il comportamento atteso (non il nome del metodo testato)
7. I test devono essere leggibili come una frase: "shouldReturnTotalWhenItemsAreAdded"

## Best Practices

- Separare BUILD, OPERATE e CHECK con blank line per leggibilita' immediata
- Creare metodi factory e helper nel DSTL per nascondere la complessita' del setup
- Preferire nomi di test descrittivi come `shouldThrowExceptionWhenOrderIsNull` invece di `testProcess`
- Usare assert singoli o, al massimo, assert multipli solo se tutti verificano lo stesso concetto
- Non sacrificare la leggibilita' per l'efficienza nei test — i test si eseguono, ma si leggono molte piu' volte
- Estrarre logica di setup complessa in metodi helper con nomi descrittivi
- Mantenere i test brevi: se un test supera le 10-15 righe, probabilmente fa troppe cose

## Errori comuni

- Test senza una chiara separazione tra BUILD, OPERATE e CHECK — tutto mischiato
- Usare nomi di test generici come `test1`, `testProcess`, `testMethod`
- Avere multipli assert che verificano concetti diversi nello stesso test
- Scrivere test con logica di setup complessa e poco leggibile inline
- Mescolare piu' operazioni (ACT) nello stesso test
- Scrivere test che richiedono scrolling per essere letti
- Usare nomi di variabili criptici nei test (es. `o`, `r`, `res`)

## Esempi

### ✅ Buon esempio

```java
import static org.junit.jupiter.api.Assertions.*;
import static com.myapp.testing.OrderTestFactory.*;

public class OrderServiceTest {

    // Domain-Specific Testing Language: metodi factory con nomi descrittivi
    private OrderService orderService = new OrderService();

    @Test
    void shouldCalculateTotalForMultipleItems() {
        // BUILD
        Order order = anOrder()
                .withItem(aLaptop().pricedAt("999.99"))
                .withItem(aMouse().pricedAt("19.99"))
                .build();

        // OPERATE
        BigDecimal total = orderService.calculateTotal(order);

        // CHECK — un solo assert
        assertEquals(new BigDecimal("1018.98"), total);
    }

    @Test
    void shouldApplyDiscountWhenTotalExceedsThreshold() {
        // BUILD
        Order order = anOrder()
                .withItem(aLaptop().pricedAt("999.99"))
                .withItem(aMonitor().pricedAt("299.99"))
                .build();

        // OPERATE
        BigDecimal discounted = orderService.applyDiscount(order);

        // CHECK — un solo concetto
        assertTrue(discounted.compareTo(order.getRawTotal()) < 0);
    }

    @Test
    void shouldReturnZeroForEmptyOrder() {
        BigDecimal total = orderService.calculateTotal(Collections.emptyList());
        assertEquals(BigDecimal.ZERO, total);
    }
}
```

Ogni test segue BUILD-OPERATE-CHECK separato da blank line. Il DSTL (`anOrder()`, `aLaptop()`, `pricedAt()`) rende il setup leggibile come una frase. Ogni test ha un singolo assert (o assert multipli che verificano lo stesso concetto).

### ❌ Cattivo esempio

```java
public class OrderTest {

    private OrderService service = new OrderService();

    @Test
    public void testProcess() {
        // BUILD e OPERATE mischiati, nessuna separazione
        Order o = new Order();
        o.addItem(new Item("prod-1", "Laptop", 999.99));  // double, non BigDecimal
        o.addItem(new Item("prod-2", "Mouse", 19.99));
        o.addItem(new Item("prod-3", "Mouse Pad", 9.99));
        BigDecimal r = service.calculateTotal(o);  // nome variabile criptico

        // Multipli assert che testano concetti diversi
        assertNotNull(o);
        assertTrue(o.getItems().size() > 0);
        assertEquals(1029.97, r.doubleValue(), 0.01);  // magic number
        assertTrue(o.isValid());

        // Altro test sullo stesso metodo
        o.addItem(new Item("prod-4", "Keyboard", 49.99));
        BigDecimal r2 = service.calculateTotal(o);
        assertEquals(1079.96, r2.doubleValue(), 0.01);  // secondo concetto!
    }
}
```

Build, Operate e Check sono mischiati. Il test verifica molteplici concetti (total, validita', aggiunta item). Nomi di variabili criptici (`o`, `r`, `r2`). Valori magici senza contesto. Setup ripetuto inline. Se il test fallisce, non si capisce quale comportamento si e' rotto.

## Checklist

- [ ] Il test segue il pattern BUILD-OPERATE-CHECK (sezioni visibilmente separate)
- [ ] Il test ha esattamente un assert (o assert multipli per lo stesso concetto)
- [ ] Il test verifica un singolo concetto
- [ ] Il nome del test descrive il comportamento atteso
- [ ] Il setup usa un DSTL (metodi helper o factory) per leggibilita'
- [ ] Il test e' breve (meno di 15 righe)
- [ ] Non ci sono valori magici senza contesto
- [ ] Il test non contiene logica di controllo (if, for, while)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[unit-tests|Unit Tests]] | prerequisite | Fondamenti dei test unitari e TDD |
| [[first-principles|F.I.R.S.T.]] | prerequisite | Principi che i test devono rispettare |
| [[test-structure|Test Structure]] | complementary | BUILD-OPERATE-CHECK in dettaglio |
| [[small-functions|Small Functions]] | related | Funzioni piccole si applicano anche ai test |
| [[do-one-thing|Do One Thing]] | related | Ogni test deve fare una cosa sola |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | Ch. 9 | p. 121-134 | Unit Tests — BUILD-OPERATE-CHECK, DSTL, Dual Standard, one assert |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
