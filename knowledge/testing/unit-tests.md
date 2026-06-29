---
dg-publish: true
graph-id: "unit-tests"
category: "testing"
tags: [testing, clean-code]
created: 2026-06-29
---

# Unit Tests

> **Categoria**: testing
> **Priorità**: CRITICAL
> **ID Grafo**: `unit-tests`

---

## Descrizione

I test unitari sono parte integrante del codice di produzione, non un accessorio opzionale. Le Tre Leggi del TDD stabiliscono: 1) Non scrivere codice di produzione se non per far passare un test fallimentare, 2) Non scrivere piu' di quanto basta per dimostrare un fallimento, 3) Non scrivere piu' codice di produzione del necessario per far passare il test. I test devono essere puliti quanto il codice di produzione — il codice di test e' importante quanto quello di produzione. I test abilitano le "-ilita'" (manutenibilita', flessibilita', riusabilita'). Test sporchi sono peggio di nessun test.

## Quando usarlo

- Sempre, per ogni nuova funzionalita' sviluppata
- Prima di scrivere qualsiasi codice di produzione (TDD)
- Durante il refactoring — i test garantiscono che il comportamento non cambi
- Quando si corregge un bug — scrivere prima un test che riproduce il bug
- In codebase esistenti, quando si aggiungono nuove funzionalita' a codice non testato

## Quando NON usarlo

- In contesti di esplorazione/prototyping dove il codice viene scartato
- In script monouso temporanei
- Quando si testano framework, librerie o codice di terze parti (non testare cio' che non e' nostro)
- In interfacce utente fortemente visive dove i test unitari non sono sufficienti (servono test di integrazione/E2E)

## Vantaggi

- I test permettono il refactoring con sicurezza: se i test passano, il comportamento e' preservato
- I test obbligano a scrivere codice disaccoppiato e testabile (miglior design)
- I test sono documentazione eseguibile: mostrano come il sistema dovrebbe funzionare
- Riduzione drastica dei bug in produzione
- Ciclo di feedback breve: lo sviluppatore sa immediatamente se ha rotto qualcosa
- I test abilitano la manutenibilita', la flessibilita' e il riuso

## Svantaggi

- Raddoppia (o triplica) il tempo iniziale di sviluppo
- Richiede disciplina e pratica per scrivere test puliti
- Test sporchi diventano un costo enorme invece di un beneficio
- Mantenere i test quando il design cambia richiede effort aggiuntivo
- Falsi positivi (test che passano ma il codice e' rotto) o falsi negativi (test che falliscono per motivi sbagliati)

## Regole

1. Prima Legge del TDD: Non scrivere codice di produzione se non per far passare un test fallimentare
2. Seconda Legge del TDD: Non scrivere piu' di un test di quanto basta per fallire (e il fallimento deve essere dimostrabile — compilazione non basta)
3. Terza Legge del TDD: Non scrivere piu' codice di produzione del necessario per far passare il test fallimentare corrente
4. Il codice di test e' importante quanto il codice di produzione — stessa qualita', stessa cura
5. I test devono essere mantenuti puliti — un test sporco e' peggio di nessun test
6. Senza test, il sistema perde le sue "-ilita'" (flessibilita', manutenibilita', riusabilita')
7. I test devono essere veloci per essere eseguiti frequentemente

## Best Practices

- Seguire le Tre Leggi del TDD rigorosamente — passare dalla scrittura del test al codice di produzione in cicli di 30-60 secondi
- Mantenere i test puliti come il codice di produzione: stessi standard di naming, refactoring, principi
- Trattare il codice di test come un cittadino di prima classe, non come un ripensamento
- Eseguire i test frequentemente (ogni pochi secondi/minuti) durante lo sviluppo
- Se un test e' lento, spostarlo in una suite separata
- Non permettere che i test diventino fragili (che falliscono per ragioni non significative)
- La copertura del codice e' una metrica utile ma non sufficiente — la qualita' dei test conta di piu'

## Errori comuni

- Scrivere tutto il codice di produzione prima e poi aggiungere i test come ripensamento
- Scrivere test che dipendono da altri test (ordine di esecuzione)
- Test che sono lenti e quindi non vengono mai eseguiti
- Test che testano troppe cose contemporaneamente (non isolano il fallimento)
- Test accoppiati all'implementazione invece che al comportamento
- Usare teardown per pulire dati invece di creare dati freschi per ogni test
- Ignorare test fallimentari ("lo fixiamo dopo") — si accumulano e diventano rumore

## Esempi

### ✅ Buon esempio

```java
// TDD: scriviamo prima il test, poi il codice di produzione
// Ciclo: test fallisce -> codice lo fa passare -> refactor -> ripeti

// Test scritto PRIMA del codice di produzione
public class OrderCalculatorTest {

    @Test
    void shouldCalculateTotalForMultipleItems() {
        // Arrange
        OrderCalculator calculator = new OrderCalculator();
        List<Item> items = Arrays.asList(
            new Item("Laptop", new BigDecimal("999.99")),
            new Item("Mouse", new BigDecimal("19.99"))
        );

        // Act
        BigDecimal total = calculator.calculateTotal(items);

        // Assert
        assertEquals(new BigDecimal("1019.98"), total);
    }

    @Test
    void shouldReturnZeroForEmptyOrder() {
        OrderCalculator calculator = new OrderCalculator();
        BigDecimal total = calculator.calculateTotal(Collections.emptyList());
        assertEquals(BigDecimal.ZERO, total);
    }
}

// Codice di produzione scritto per far passare il test
public class OrderCalculator {

    public BigDecimal calculateTotal(List<Item> items) {
        return items.stream()
                .map(Item::getPrice)
                .reduce(BigDecimal.ZERO, BigDecimal::add);
    }
}
```

I test sono scritti prima del codice di produzione (TDD). Ogni test verifica un comportamento specifico. I test sono puliti, leggibili, usano nomi descrittivi. Il codice di produzione e' esattamente quanto serve per far passare i test.

### ❌ Cattivo esempio

```java
// Test sporchi: accoppiati all'implementazione, lenti, testano troppe cose
public class OrderProcessorTest {

    private OrderProcessor processor;
    private DatabaseConnection connection;

    @BeforeEach
    void setUp() {
        connection = new DatabaseConnection("prod-db");  // dipende da DB reale!
        processor = new OrderProcessor(connection);
    }

    @Test
    void testProcess() {
        // Test che fa troppe cose e non isola il fallimento
        Order o = new Order();
        o.addItem(new Item("Laptop", new BigDecimal("999.99")));
        o.addItem(new Item("Mouse", new BigDecimal("19.99")));
        processor.process(o);

        // Verifica effetti collaterali lontani
        assertTrue(processor.isProcessed(o.getId()));
        assertEquals(1, connection.getEventCount());
        assertNotNull(processor.getConfirmation(o.getId()));

        // Altro test nello stesso metodo
        Order o2 = new Order();
        processor.process(o2);
        assertNotEquals(o.getId(), o2.getId());  // cosa sto testando?
    }

    @AfterEach
    void tearDown() {
        connection.close();  // cleanup costoso
    }
}

// Codice di produzione scritto senza test — difficile da testare
public class OrderProcessor {
    private DatabaseConnection connection;

    public OrderProcessor(DatabaseConnection connection) {
        this.connection = connection;
    }

    public void process(Order order) {
        // logica di business mischiata con persistenza
        connection.save(order);
        connection.sendEvent("order_processed");
    }
}
```

Il test dipende da un database reale (lento, non ripetibile). Un singolo test verifica molteplici comportamenti — se fallisce, non si capisce cosa si e' rotto. Il setUp e' costoso. Il codice di produzione e' difficile da testare perche' ha dipendenze dirette e non disaccoppiate.

## Checklist

- [ ] Il test e' stato scritto prima del codice di produzione (TDD)
- [ ] Ogni test verifica un singolo comportamento
- [ ] I test non dipendono l'uno dall'altro (possono essere eseguiti in qualsiasi ordine)
- [ ] I test non dipendono da risorse esterne (DB, rete, filesystem)
- [ ] I test sono veloci (millisecondi)
- [ ] Il codice di test e' pulito come il codice di produzione
- [ ] I nomi dei test descrivono il comportamento atteso
- [ ] Il test fallisce quando il comportamento atteso non si verifica
- [ ] C'e' esattamente abbastanza codice di produzione per far passare il test

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[clean-tests|Clean Tests]] | related | Come scrivere test puliti e leggibili |
| [[first-principles|F.I.R.S.T.]] | prerequisite | Principi per test di qualita': Fast, Independent, Repeatable, Self-Validating, Timely |
| [[test-structure|Test Structure]] | prerequisite | BUILD-OPERATE-CHECK pattern per strutturare i test |
| [[small-functions|Small Functions]] | complementary | Funzioni piccole sono piu' facili da testare |
| [[error-handling|Error Handling]] | related | I test devono coprire anche i casi di errore |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | Ch. 9 | p. 121-134 | Unit Tests — Tre Leggi del TDD, importanza dei test puliti |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
