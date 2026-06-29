# Guard Assertion

> **Categoria**: testing
> **Priorita**: HIGH
> **ID Grafo**: `guard-assertion`

---

## Descrizione

Il Guard Assertion e una verifica delle precondizioni eseguita PRIMA di esercitare il SUT (System Under Test). Se il guard assertion fallisce, il test e considerato INVALIDO (non Failed), indicando un problema nel setup del test o nei dati di partenza, non un bug nel SUT. Questa tecnica protegge il tester da diagnosi errate durante il debugging.

## Quando usarlo

- Quando il setup del test e complesso e potrebbe produrre stato invalido
- Quando si lavora con fixture condivise o database sandbox che potrebbero essere in stato inconsistente
- Quando si testano metodi che richiedono precondizioni complesse (es. utente autenticato, ordine esistente)
- In test di integrazione dove i dati potrebbero non essere stati caricati correttamente
- Per test che dipendono da risorse esterne (file, servizi, database)

## Quando NON usarlo

- Quando il setup e banale e non puo fallire (es. `new ArrayList<>()`)
- Quando la precondizione e gia verificata dal framework di test (es. @BeforeEach che lancia eccezione)
- Quando il guard assertion duplica una validazione gia presente nel setup del test
- Per test puramente unitari con fixture create inline (poco valore aggiunto)

## Vantaggi

- Separa chiaramente i fallimenti di setup dai fallimenti del SUT
- Riduce il tempo di debugging: un guard failure indica immediatamente "guarda il test, non il SUT"
- Aggiunge chiarezza sulle precondizioni del test (documentazione eseguibile)
- Previene falsi positivi causati da test mal configurati

## Svantaggi

- Aggiunge linee di codice boilerplate al test
- Se usato eccessivamente, puo oscurare la logica principale del test
- Rischio di guard assertion che diventano obsoleti (precondizioni che non sono piu necessarie)
- Puo dare un falso senso di sicurezza se le precondizioni non sono abbastanza stringenti

## Regole

1. Il Guard Assertion DEVE essere eseguito PRIMA dell'esercizio del SUT, non dopo
2. Il messaggio del Guard Assertion DEVE distinguersi dai messaggi di fallimento del SUT (es. "Customer must exist before activation", non "Activation failed")
3. Se un Guard Assertion fallisce, non eseguire l'esercizio del SUT (early return implicito con assert)
4. Non usare Guard Assertion per verificare la logica del SUT stesso -- solo per precondizioni del test

## Best Practices

- Usare messaggi che iniziano con la precondizione violata: "Customer must exist...", "Order must be PENDING..."
- Preferire `assertNotNull`, `assertTrue`, `assertFalse` per precondizioni semplici
- Per precondizioni complesse, estrarre un metodo privato `ensureTestPreconditions()` richiamato all'inizio del test
- Documentare perche questa precondizione e necessaria nel commento del test

## Errori comuni

- Confondere un Guard Assertion con un'asserzione sul SUT (messaggio fuorviante)
- Posizionare il Guard Assertion DOPO l'esercizio del SUT (perde lo scopo)
- Creare Guard Assertion che verificano dettagli implementativi (accoppiamento eccessivo)
- Usare Guard Assertion per validare input che dovrebbero essere controllati a compile-time

## Esempi

### Buon esempio

```java
import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class CustomerActivationTest {

    @Test
    void shouldActivateEligibleCustomer() {
        Customer customer = customerRepository.findByEmail("active-eligible@example.com");

        // Guard Assertion: if this fails, the test data is wrong, not the SUT
        assertNotNull(customer, "Test data setup failure: Customer must exist before activation");
        assertEquals("PENDING", customer.getStatus(),
            "Test data setup failure: Customer status must be PENDING for activation test");

        // Exercise SUT
        customer.activate();

        // Verify result
        assertEquals("ACTIVE", customer.getStatus(), "Customer should be active after activation");
    }
}
```

### Cattivo esempio

```java
import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class CustomerActivationTest {

    @Test
    void shouldActivateEligibleCustomer() {
        Customer customer = customerRepository.findByEmail("active-eligible@example.com");

        // Exercise SUT first -- WRONG! Guard comes after exercise
        customer.activate();

        // Guard assertion placed here -- too late, SUT already executed
        assertNotNull(customer, "Customer must exist");  // This would pass anyway since activate() worked
        assertEquals("ACTIVE", customer.getStatus(), "Customer should be active");

        // If customer were null, we'd get a NullPointerException at activate(),
        // not a clean Guard Assertion failure message
    }
}
```

## Checklist

- [ ] Il Guard Assertion e posizionato PRIMA dell'esercizio del SUT
- [ ] Il messaggio di fallimento indica chiaramente che e un problema di setup del test
- [ ] Il Guard Assertion non verifica logica del SUT (solo precondizioni del test)
- [ ] Il Guard Assertion aggiunge valore (non e ridondante con @BeforeEach)
- [ ] Il test rimane leggibile e il Guard Assertion non ne oscura la logica principale

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Shared Fixture](shared-fixture.md) | complementare | Guard Assertion e essenziale con fixture condivise per verificarne l'integrita |
| [Database Sandbox](database-sandbox.md) | complementare | Guard Assertion verifica che i dati seed siano presenti nella sandbox |
| [Custom Assertion](custom-assertion.md) | complementare | Guard Assertion per precondizioni, Custom Assertion per risultati |
| [Test Anti-Patterns](test-anti-patterns.md) | previene | Erratic Tests: Guard Assertion previene falsi fallimenti per setup errato |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| xUnit Test Patterns | Guard Assertion | p. 586-589 | Definizione e pattern completo |
| xUnit Test Patterns | Four-Phase Test | p. 358-361 | Relazione con la struttura del test |
| xUnit Test Patterns | Assertion Method | p. 577-579 | Categoria delle asserzioni |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
