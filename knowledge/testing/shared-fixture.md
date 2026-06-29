# Shared Fixture

> **Categoria**: testing
> **Priorita**: HIGH
> **ID Grafo**: `shared-fixture`

---

## Descrizione

La Shared Fixture e un pattern in cui piu test condividono la stessa configurazione iniziale (fixture) attraverso un metodo `setUp()` comune (es. `@BeforeEach` in JUnit 5). Nella variante Prebuilt Fixture, la fixture viene caricata una volta sola da file o database e riutilizzata da tutti i test. Questo approccio e piu performante per domini complessi dove la creazione della fixture e costosa.

## Quando usarlo

- Quando la creazione della fixture e computazionalmente costosa (oggetti complessi, connessioni di rete)
- Quando la fixture e di sola lettura e i test non la modificano
- In test di integrazione dove il setup del contesto e oneroso (caricamento contesto Spring, connessione DB)
- Per la variante Prebuilt Fixture: quando i dati vengono da file esterni (JSON, XML) letti una volta
- Quando si vuole ridurre il rumore visivo nei test spostando il setup in un metodo comune

## Quando NON usarlo

- Quando i test MODIFICANO la fixture condivisa (usare Fresh Fixture invece)
- Quando i test hanno bisogno di configurazioni iniziali diverse (creare fixture specifiche)
- Quando il test e l'unico a usare quella fixture (non c'e condivisione)
- Quando la fixture condivisa introduce dipendenze tra test prima indipendenti
- In test che devono essere eseguiti in parallelo (modifiche concorrenti alla fixture)

## Vantaggi

- Performance: evita di ricreare fixture costose per ogni test
- Riduzione della duplicazione: setup comune in un punto solo
- Leggibilita: i test si concentrano sulla logica specifica, non sul setup ripetitivo
- La variante Prebuilt Fixture permette di caricare dati realistici da file
- Manutenibilita: cambiare la fixture si riflette su tutti i test automaticamente

## Svantaggi

- Rischio di test interdependence: un test che modifica la fixture puo rompere altri test
- Difficolta di debugging: un fallimento potrebbe essere causato da un altro test che ha alterato la fixture
- Complessita: la fixture condivisa deve soddisfare tutti i test (tendenza a crescere)
- I test perdono chiarezza: non e immediato vedere da dove arrivano i dati
- La Prebuilt Fixture puo diventare fragile se il formato dei file cambia

## Regole

1. I test NON DEVO MAI modificare una Shared Fixture. Se serve modifica, usare Fresh Fixture
2. La fixture DEVE essere re-inizializzata tra le classi di test (es. `@BeforeEach` non `@BeforeAll` per fixture mutabili)
3. Documentare esplicitamente che la fixture e condivisa e quali sono le assunzioni
4. Ogni test DEVE funzionare in isolamento: non deve assumere l'ordine di esecuzione dei test

## Best Practices

- Preferire Fresh Fixture (ogni test ha la propria copia) come default; Shared Fixture come ottimizzazione
- Se si usa Shared Fixture, assicurarsi che sia immutabile o che i test non la modifichino
- Per la Prebuilt Fixture: caricare da file JSON/XML con un factory method una tantum (`@BeforeAll`)
- Combinare con Guard Assertion per verificare l'integrita della fixture prima di ogni test
- Estrarre la creazione della fixture in metodi dedicati (Creation Methods) per riuso controllato

## Errori comuni

- Un test modifica la fixture e i test successivi falliscono misteriosamente (Test Interdependence)
- Creare una fixture "tuttofare" che cerca di soddisfare tutti i test (diventa enorme e fragile)
- Usare `@BeforeAll` per fixture mutabile che viene modificata dai test
- Non resettare la fixture tra le classi di test (inquinamento tra suite di test)
- Confondere Shared Fixture (riutilizzo) con Fresh Fixture (nuova copia per ogni test)

## Esempi

### Buon esempio

```java
import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import java.math.BigDecimal;

class OrderCalculationTest {

    // Shared fixture -- read-only domain objects reused across tests
    private Order standardOrder;
    private TaxCalculator taxCalculator;

    @BeforeEach
    void setUp() {
        // Shared fixture created fresh for each test (but shared across tests in this class)
        standardOrder = new Order.Builder()
                .id(1001L)
                .status("PENDING")
                .addItem(new OrderItem("Laptop", 1, new BigDecimal("1200.00")))
                .addItem(new OrderItem("Mouse", 2, new BigDecimal("25.00")))
                .build();

        taxCalculator = new TaxCalculator();
    }

    @Test
    void shouldCalculateSubtotal() {
        BigDecimal subtotal = taxCalculator.calculateSubtotal(standardOrder);

        assertEquals(new BigDecimal("1250.00"), subtotal,
            "Subtotal should be sum of all line items");
    }

    @Test
    void shouldCalculateTaxForStandardRate() {
        // Both tests use the same `standardOrder` fixture -- read-only, no modification
        BigDecimal tax = taxCalculator.calculateTax(standardOrder, 0.20);

        assertEquals(new BigDecimal("250.00"), tax,
            "Tax should be 20% of subtotal");
    }
}
```

### Cattivo esempio

```java
import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

class OrderProcessingTest {

    private Order sharedOrder;

    @BeforeEach
    void setUp() {
        sharedOrder = new Order.Builder()
                .id(2001L)
                .status("PENDING")
                .build();
    }

    @Test
    void shouldApproveOrder() {
        // BUG: modifies shared fixture!
        sharedOrder.approve();
        assertEquals("APPROVED", sharedOrder.getStatus());
    }

    @Test
    void shouldShipApprovedOrder() {
        // Test relies on order being APPROVED, but setUp sets it to PENDING
        // THIS TEST WILL FAIL because the fixture was modified by shouldApproveOrder
        // IF shouldApproveOrder runs first AND JUnit does NOT recreate fixture between tests
        // With @BeforeEach it actually does recreate, but this is still a bad pattern

        sharedOrder.ship();  // May throw if status is PENDING
        assertEquals("SHIPPED", sharedOrder.getStatus());
    }
}
```

## Checklist

- [ ] I test NON modificano la fixture condivisa (sola lettura)
- [ ] La fixture e ricreata tra una classe di test e l'altra
- [ ] I test non dipendono dall'ordine di esecuzione
- [ ] La fixture condivisa e minima (solo i dati necessari per i test)
- [ ] Non ci sono test che assumono side effect di test precedenti
- [ ] Se si usa Prebuilt Fixture, i file sono versionati e il caricamento e robusto

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Database Sandbox](database-sandbox.md) | complementare | I seed data del Database Sandbox sono una Prebuilt Fixture |
| [Guard Assertion](guard-assertion.md) | complementare | Guard Assertion verifica l'integrita della fixture condivisa |
| [Test Anti-Patterns](test-anti-patterns.md) | previene | Erratic Tests e Test Interdependence causati da shared fixture mutabili |
| [Custom Assertion](custom-assertion.md) | complementare | Custom Assertion per verificare i risultati su fixture condivise |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| xUnit Test Patterns | Shared Fixture | p. 305-309 | Definizione e pattern completo |
| xUnit Test Patterns | Fresh Fixture | p. 309-312 | Alternativa con fixture ricreata per ogni test |
| xUnit Test Patterns | Prebuilt Fixture | p. 312-315 | Variante con fixture caricata da file |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
