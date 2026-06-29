# Test Double Comparison

> **Categoria**: testing
> **Priorita**: CRITICAL
> **ID Grafo**: `test-double-comparison`

---

## Descrizione

Guida alla scelta del Test Double appropriato (Dummy, Stub, Spy, Mock, Fake) in base allo scenario di test. Ogni tipo ha uno scopo, un livello di complessita e un rischio di accoppiamento diversi. La combinazione Stub + Spy e spesso la piu pragmatica per test unitari. I framework di mocking moderni (Mockito) tendono a sfumare i confini tra Mock e Spy, rendendo importante comprendere le distinzioni concettuali.

## Quando usarlo

- Quando si progetta un test che richiede sostituzione di dipendenze esterne
- Come riferimento durante code review per valutare se il Test Double scelto e appropriato
- Per orientare sviluppatori meno esperti nella scelta del tipo giusto
- Quando si valutano framework di mocking e le loro capacita
- Per bilanciare velocita del test vs realismo della simulazione

## Quando NON usarlo

- Quando il test non richiede alcuna sostituzione delle dipendenze
- Come sostituto per test di integrazione reali (i Test Double hanno limiti)
- Per giustificare un uso eccessivo di mock (overmocking)
- Quando la complessita del Test Double supera la complessita della dipendenza reale

## Vantaggi

- Guida chiara alla scelta del tipo corretto per ogni scenario
- Riduce il rischio di overmocking e test fragili
- Aiuta a bilanciare isolamento vs realismo del test
- I Stub sono semplici e riutilizzabili
- Gli Spy offrono verifica comportamentale senza l'accoppiamento stretto dei Mock

## Svantaggi

- I Mock creano accoppiamento forte tra test e implementazione (test fragili)
- I Fake richiedono implementazione e manutenzione significative
- I Dummy aggiungono rumore se usati senza necessita
- La scelta sbagliata puo portare a test che passano ma non verificano nulla
- I framework moderni possono incoraggiare l'abuso di Mock per default

## Regole

1. Usare DUMMY per parametri richiesti ma non utilizzati dal test (es. `null`, oggetti vuoti)
2. Usare STUB quando serve un valore di ritorno predefinito (es. `when(repo.findById(1)).thenReturn(user)`)
3. Usare SPY quando serve verificare se un metodo e stato chiamato, senza mockare l'implementazione
4. Usare MOCK solo quando la verifica delle interazioni e ESSENZIALE per lo scenario
5. Usare FAKE quando serve un'implementazione semplificata ma funzionante (es. repository in memoria)
6. Preferire State Verification (assert su stato) a Behavior Verification (verify su interazioni)

## Best Practices

- Default a Stub + State Verification; passare a Spy/ Mock solo quando necessario
- Con Mockito, usare `@Mock` + `@InjectMocks` per stub, e `verify()` solo per interazioni critiche
- Evitare di mockare value objects e tipi Java standard (String, List, Map)
- Incapsulare la creazione dei Test Double in metodi factory per riutilizzo
- Preferire Fake per repository e database in test di integrazione leggeri
- Documentare perche si e scelto uno specifico tipo di Test Double nel test

## Errori comuni

- Usare Mock per tutto (overmocking): test diventano fragili e accoppiati all'implementazione
- Confondere Stub e Mock: uno stub non fallisce se non viene chiamato, un mock si
- Mockare classi che non dovrebbero essere mockate (value objects, utility class)
- Usare Spy su oggetti reali senza capire le implicazioni (side effects reali)
- Creare Fake troppo complessi che richiedono manutenzione continua

## Esempi

### Tabella comparativa

| Tipo | Scopo | Complessita | Riutilizzabilita | Stile Verifica | Rischio Accoppiamento |
|------|-------|-------------|-----------------|----------------|----------------------|
| **Dummy** | Riempire parametri obbligatori non usati | Molto bassa | Alta | Nessuna | Molto basso |
| **Stub** | Fornire risposte predefinite a chiamate | Bassa | Media | State | Basso |
| **Spy** | Registrare e verificare chiamate su oggetto reale | Media | Bassa | Behavior + State | Medio |
| **Mock** | Verificare interazioni attese tra oggetti | Media-Alta | Bassa | Behavior | Alto |
| **Fake** | Implementazione funzionante ma semplificata | Alta | Alta | State | Molto basso |

### Buon esempio: Stub + State Verification

```java
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

@ExtendWith(MockitoExtension.class)
class OrderServiceTest {

    @Mock
    private CustomerRepository customerRepository;   // Stub: provides return values

    @InjectMocks
    private OrderService orderService;

    @Test
    void shouldApplyDiscountForLoyalCustomer() {
        // Stub setup
        Customer loyalCustomer = new Customer(1L, "loyal@example.com", true);
        when(customerRepository.findById(1L)).thenReturn(loyalCustomer);

        // Exercise SUT
        Order order = orderService.createOrderForCustomer(1L, new BigDecimal("100.00"));

        // State Verification
        assertNotNull(order);
        assertEquals(new BigDecimal("90.00"), order.getTotal(),
            "Loyal customers get 10% discount");
    }
}
```

### Buon esempio: Spy per Behavior Verification

```java
import static org.mockito.Mockito.*;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.Spy;
import org.mockito.junit.jupiter.MockitoExtension;

@ExtendWith(MockitoExtension.class)
class NotificationServiceTest {

    @Spy
    private EmailGateway emailGateway = new EmailGateway();  // Spy: real object, verify calls

    @InjectMocks
    private NotificationService notificationService;

    @Test
    void shouldSendEmailWhenOrderShipped() {
        Order order = new Order(1L, "SHIPPED");

        notificationService.notifyCustomer(order);

        // Behavior Verification via Spy
        verify(emailGateway, times(1)).send(eq("customer@example.com"), anyString());
    }
}
```

### Cattivo esempio: Overmocking

```java
import static org.mockito.Mockito.*;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

@ExtendWith(MockitoExtension.class)
class OrderServiceTest {

    @Mock
    private Order order;              // Overmocking: Order is a value object, not a dependency

    @Mock
    private CustomerRepository customerRepository;

    @Mock
    private InventoryService inventoryService;

    @Mock
    private NotificationService notificationService;

    @Test
    void shouldCreateOrder() {
        when(customerRepository.findById(any())).thenReturn(new Customer());
        when(inventoryService.checkAvailability(any())).thenReturn(true);

        Order result = orderService.createOrder(1L, List.of("item-1"));

        // Over-verification: checking internal interactions
        verify(inventoryService).checkAvailability(any());
        verify(notificationService).notifyCustomer(any());
        assertNotNull(result);
    }
}
```

## Checklist

- [ ] Il Test Double scelto corrisponde allo scenario (Dummy/Stub/Spy/Mock/Fake)
- [ ] Si preferisce State Verification a Behavior Verification quando possibile
- [ ] Non si mockano value objects, tipi Java standard o dipendenze stabili
- [ ] I Stub sono configurati per restituire valori realistici
- [ ] I Mock sono usati solo per interazioni critiche da verificare
- [ ] I Fake sono mantenuti e testati come codice di produzione

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Custom Assertion](custom-assertion.md) | complementare | State Verification con Custom Assertion invece di Behavior Verification |
| [Database Sandbox](database-sandbox.md) | alternativa | Fake vs Sandbox: velocita vs realismo |
| [Test Anti-Patterns](test-anti-patterns.md) | previene | Overspecified Software: evitare Behavior Verification eccessivo |
| [Shared Fixture](shared-fixture.md) | complementare | Fixture condivise possono usare Test Double per dipendenze |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| xUnit Test Patterns | Test Double | p. 521-543 | Panoramica dei 5 tipi di Test Double |
| xUnit Test Patterns | Test Stub | p. 544-547 | Stub pattern |
| xUnit Test Patterns | Mock Object | p. 548-553 | Mock pattern |
| xUnit Test Patterns | Test Spy | p. 560-563 | Spy pattern |
| xUnit Test Patterns | Fake Object | p. 565-567 | Fake pattern |
| xUnit Test Patterns | Dummy Object | p. 568-570 | Dummy pattern |
| xUnit Test Patterns | State vs Behavior Verification | p. 475-487 | Quando usare l'uno o l'altro |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
