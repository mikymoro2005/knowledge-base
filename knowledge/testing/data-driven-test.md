# Data-Driven Test

> **Categoria**: testing
> **Priorita**: HIGH
> **ID Grafo**: `data-driven-test`

---

## Descrizione

Il Data-Driven Test e un pattern in cui i casi di test sono definiti in dati esterni (file CSV, JSON, YAML) separati dalla logica di test. Un singolo metodo di test interpreta i dati e li esegue parametricamente. In JUnit 5, si implementa con `@ParameterizedTest` e fonti dati come `@CsvSource`, `@CsvFileSource`, `@MethodSource` o `@ValueSource`. Aggiungere un nuovo caso di test significa aggiungere una riga al file dati, senza modificare il codice.

## Quando usarlo

- Quando lo stesso scenario di test deve essere eseguito con input e output diversi
- Quando si vuole separare la responsabilita dei dati dalla logica di test
- Per testare boundary conditions, edge cases e varianti di uno stesso comportamento
- Quando il team non tecnico deve poter aggiungere casi di test senza toccare codice Java
- Per test di regressione con un gran numero di combinazioni input-output

## Quando NON usarlo

- Quando ogni caso di test richiede una logica di setup o verifica diversa (preferire test separati)
- Quando il numero di varianti e piccolo (2-3) e fisso (test espliciti sono piu leggibili)
- Quando i dati di test sono generati proceduralmente e non ha senso separarli
- Quando il test ha bisogno di descrivere perche un caso specifico e importante

## Vantaggi

- Separazione netta tra logica di test e dati di test
- Aggiungere un caso di test non richiede modifica del codice (solo dati)
- Riduce drasticamente la duplicazione del codice di test
- Facilita la manutenzione: un cambiamento nella logica si riflette in un punto solo
- I dati esterni possono essere generati o validati da strumenti automatici

## Svantaggi

- I dati esterni possono diventare un "dump" senza documentazione se non strutturati bene
- Difficile debuggare un singolo caso tra centinaia di righe di dati
- Perdita di leggibilita: non e immediato capire cosa verifica il test senza leggere i dati
- I nomi dei test generati automaticamente possono essere poco descrittivi
- Dipendenza dal formato dei dati (CSV fragile con virgole e apici)

## Regole

1. Un Data-Driven Test DEVE avere dati indipendenti: ogni riga deve poter fallire o passare autonomamente
2. I dati DEVO essere convalidati (es. header del CSV corrispondono ai parametri del metodo)
3. Ogni caso di test DEVE avere un identificatore univoco per il debugging (es. prima colonna = id caso)
4. La logica di test NON DEVE contenere condizioni che dipendono dai dati (if/switch sui dati)

## Best Practices

- Usare `@ParameterizedTest(name = "[{index}] {arguments}")` per nomi descrittivi nell'output
- Preferire `@CsvFileSource` per dataset grandi, `@CsvSource` per 2-5 casi semplici
- Validare i dati con un test separato che verifica che il file CSV sia ben formato
- Documentare ogni colonna del CSV con un commento nell'header (se possibile)
- Per dataset complessi, usare `@MethodSource` con un factory method che carica JSON/YAML
- Mantenere i file di dati vicini ai test che li usano (stesso package)

## Errori comuni

- Usare `@CsvSource` per molti casi (il test diventa illeggibile)
- Non gestire correttamente virgole, apici e newline nei file CSV
- Dimenticare di invalidare il test quando il file dati non viene trovato
- Mischiare dati di input e output atteso in modo confusionario
- Creare un unico Data-Driven Test enorme invece di piu test focalizzati

## Esempi

### Buon esempio

```java
import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;

class DiscountCalculatorTest {

    @ParameterizedTest(name = "discount {0}% on {1} should give {2}")
    @CsvSource({
        "0,  100.00, 100.00",
        "10, 100.00, 90.00",
        "25, 200.00, 150.00",
        "50, 80.00,  40.00",
        "0,  0.00,   0.00",
        "100, 50.00, 0.00"
    })
    void shouldCalculateDiscount(int discountPercent, double orderTotal, double expectedFinalTotal) {
        DiscountCalculator calculator = new DiscountCalculator();

        double result = calculator.apply(orderTotal, discountPercent);

        assertEquals(expectedFinalTotal, result, 0.01,
            () -> String.format("Failed for discount=%d%%, total=%.2f", discountPercent, orderTotal));
    }
}
```

### Cattivo esempio

```java
import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class DiscountCalculatorTest {

    // Massive code duplication -- each test is identical except for values
    @Test
    void discountZeroPercentShouldReturnFullPrice() {
        DiscountCalculator calculator = new DiscountCalculator();
        assertEquals(100.00, calculator.apply(100.00, 0), 0.01);
    }

    @Test
    void discountTenPercentShouldReturnNinetyPercent() {
        DiscountCalculator calculator = new DiscountCalculator();
        assertEquals(90.00, calculator.apply(100.00, 10), 0.01);
    }

    @Test
    void discountTwentyFivePercentShouldReturnSeventyFivePercent() {
        DiscountCalculator calculator = new DiscountCalculator();
        assertEquals(150.00, calculator.apply(200.00, 25), 0.01);
    }

    // Adding a new case = writing a new method with duplicated code
}
```

### Alternativa con CsvFileSource

```java
import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvFileSource;

class DiscountCalculatorTest {

    @ParameterizedTest(name = "[{index}] {arguments}")
    @CsvFileSource(resources = "/test-data/discount-cases.csv", numLinesToSkip = 1)
    void shouldCalculateDiscount(int discountPercent, double orderTotal, double expectedFinalTotal) {
        DiscountCalculator calculator = new DiscountCalculator();

        double result = calculator.apply(orderTotal, discountPercent);

        assertEquals(expectedFinalTotal, result, 0.01);
    }
}
```

File `discount-cases.csv` (in `src/test/resources/test-data/`):
```
discountPercent,orderTotal,expectedFinalTotal
0,100.00,100.00
10,100.00,90.00
25,200.00,150.00
50,80.00,40.00
0,0.00,0.00
100,50.00,0.00
```

## Checklist

- [ ] Il nome del test parametrizzato e descrittivo (uso di `name` in `@ParameterizedTest`)
- [ ] I dati di test sono separati dalla logica di test
- [ ] Ogni caso di test ha un identificatore univoco per debugging
- [ ] Il file dati esterno (se usato) e ben formato e documentato
- [ ] La logica di test non contiene condizioni/diramazioni basate sui dati
- [ ] I dati di test coprono boundary conditions e edge cases

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Custom Assertion](custom-assertion.md) | complementare | Custom Assertion verifica i risultati dei Data-Driven Test |
| [Shared Fixture](shared-fixture.md) | complementare | I dati dei test possono creare fixture condivise |
| [Test Anti-Patterns](test-anti-patterns.md) | previene | Elimina Test Code Duplication nei test parametrici |
| [Test Double Comparison](test-double-comparison.md) | complementare | Dati esterni possono includere valori attesi da stub |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| xUnit Test Patterns | Data-Driven Test | p. 590-595 | Definizione e pattern completo |
| xUnit Test Patterns | Parameterized Test | p. 600-603 | Variante con parametri |
| xUnit Test Patterns | Test Code Duplication | p. 232-235 | Problema risolto dal pattern |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
