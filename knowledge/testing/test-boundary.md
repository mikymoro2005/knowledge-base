---
dg-publish: true
graph-id: "test-boundary"
category: "testing"
tags: [testing, clean-architecture]
created: 2026-06-29
---

# Test Boundary

> **Categoria**: testing
> **Priorità**: CRITICAL
> **ID Grafo**: `test-boundary`

---

## Descrizione

Il Test Boundary considera i test come componenti del sistema a tutti gli effetti, parte integrante dell'architettura. I test seguono la Dependency Rule: dipendono dal codice del sistema, ma il sistema deve essere progettato per la testabilità. La Testing API fornisce una separazione strutturale dagli elementi volatili (GUI, database, framework). I test non dovrebbero dipendere da componenti volatili. I test che non sono parte del design del sistema sono fragili e lenti. L'architettura deve essere progettata per rendere i test facili, veloci e affidabili.

## Quando usarlo

- Durante l'intero ciclo di sviluppo, non come attività finale
- Per progettare sistemi che supportano test automatizzati a tutti i livelli
- Quando si adotta Clean Architecture e si vuole che i test siano cittadini di prima classe
- Per distinguere tra test di unità (veloci, isolati) e test di integrazione (lenti, con dipendenze)
- Quando si scrivono specifiche di sistema prima dell'implementazione (TDD)

## Quando NON usarlo

- In script monouso o prototipi dove i test non sono previsti
- Quando il costo di scrivere la Testing API supera i benefici (sistemi molto semplici)
- In contesti dove i test sono scritti solo post-factum come documentazione
- Quando il team non ha ancora la disciplina per mantenere i test come parte del sistema

## Vantaggi

- Test veloci e affidabili perché non dipendono da componenti volatili
- I test diventano documentazione eseguibile dell'architettura
- Il sistema è progettato per essere testabile, non "adattato" per i test
- I test guidano il design (TDD) verso componenti meglio separati
- Riduzione della fragilità dei test: cambiamenti UI non rompono test unitari

## Svantaggi

- La progettazione per testabilità richiede più astrazioni iniziali
- La Testing API è un investimento aggiuntivo da mantenere
- Può portare a un eccesso di interfacce se applicato dogmaticamente
- I tester tradizionali potrebbero non essere abituati a questo approccio

## Regole

1. I test non devono mai dipendere da GUI, database o framework esterni
2. Il sistema deve esporre una Testing API per l'ispezione e l'esercizio senza UI
3. I test seguono la Dependency Rule: test -> sistema (non viceversa)
4. I test devono poter essere eseguiti in qualsiasi ordine senza effetti collaterali
5. I test di unità devono essere eseguibili senza configurazione di infrastruttura

## Best Practices

- Progettare la Testing API come un insieme di interfacce e hook nel sistema
- Separare i test in unitari (veloci, isolati) e di integrazione (lenti, con dipendenze reali)
- Utilizzare mock e stub controllati per i componenti fuori dal confine del test
- Eseguire i test unitari come gate di pre-commit, i test di integrazione in CI
- Scrivere prima il test, poi l'implementazione (TDD) per garantire testabilità

## Errori comuni

- Testare la UI direttamente invece che usare una Testing API
- Creare dipendenze tra test (ordine di esecuzione, stato condiviso)
- Avere test che toccano il database per verificare logica di business semplice
- Scrivere test fragili che si rompono per cambiamenti di layout o stringhe UI
- Confondere test di integrazione con test di unità (o viceversa)
- Non eseguire i test localmente prima del commit

## Esempi

### ✅ Buon esempio: Sistema progettato per testabilità con Testing API

```java
// === Testing API — interfaccia dedicata ai test ===
public interface OrderTestingApi {
    void givenOrders(List<Order> orders);
    void givenCustomer(Customer customer);
    void givenPaymentWillSucceed();
    void givenPaymentWillFail();
    List<Order> getAllStoredOrders();
    List<Notification> getSentNotifications();
}

// === Implementazione della Testing API ===
public class OrderTestingApiImpl implements OrderTestingApi {
    private final InMemoryOrderRepository orderRepo;
    private final InMemoryNotificationService notificationService;
    private final FakePaymentGateway paymentGateway;

    public OrderTestingApiImpl(InMemoryOrderRepository orderRepo,
                                InMemoryNotificationService notificationService,
                                FakePaymentGateway paymentGateway) {
        this.orderRepo = orderRepo;
        this.notificationService = notificationService;
        this.paymentGateway = paymentGateway;
    }

    @Override
    public void givenOrders(List<Order> orders) {
        orders.forEach(orderRepo::save);
    }

    @Override
    public void givenPaymentWillSucceed() {
        paymentGateway.setShouldSucceed(true);
    }

    @Override
    public void givenPaymentWillFail() {
        paymentGateway.setShouldSucceed(false);
    }

    @Override
    public List<Order> getAllStoredOrders() {
        return orderRepo.findAll();
    }

    @Override
    public List<Notification> getSentNotifications() {
        return notificationService.getSentNotifications();
    }
}

// === Test che usa la Testing API ===
public class CheckoutUseCaseTest {
    private CheckoutUseCase useCase;
    private OrderTestingApi testingApi;

    @BeforeEach
    void setUp() {
        InMemoryOrderRepository orderRepo = new InMemoryOrderRepository();
        InMemoryNotificationService notificationService =
            new InMemoryNotificationService();
        FakePaymentGateway paymentGateway = new FakePaymentGateway();
        testingApi = new OrderTestingApiImpl(
            orderRepo, notificationService, paymentGateway);

        useCase = new CheckoutUseCase(
            orderRepo, notificationService, paymentGateway);
    }

    @Test
    void shouldCreateOrderAndSendNotificationOnSuccessfulPayment() {
        // Arrange
        Customer customer = new Customer("Mario Rossi", "mario@example.com");
        Cart cart = new Cart(List.of(
            new CartItem("PROD-1", 2, new Money(1000)),
            new CartItem("PROD-2", 1, new Money(500))
        ));
        testingApi.givenCustomer(customer);
        testingApi.givenPaymentWillSucceed();

        // Act
        Receipt receipt = useCase.execute(customer, cart);

        // Assert — usando la Testing API per ispezionare lo stato
        assertNotNull(receipt);
        assertEquals(2, testingApi.getAllStoredOrders().size());
        assertEquals(1, testingApi.getSentNotifications().size());
    }

    @Test
    void shouldFailWhenPaymentFails() {
        // Arrange
        Customer customer = new Customer("Mario Rossi", "mario@example.com");
        Cart cart = new Cart(List.of(new CartItem("PROD-1", 1, new Money(500))));
        testingApi.givenPaymentWillFail();

        // Act & Assert
        assertThrows(PaymentFailedException.class,
            () -> useCase.execute(customer, cart));
        assertEquals(0, testingApi.getAllStoredOrders().size());
    }
}
```

Spiegazione: Il sistema espone una `OrderTestingApi` che permette di configurare (given) e ispezionare (assert) lo stato del sistema senza toccare UI, database reale o gateway di pagamento. I test sono veloci, deterministici e isolati. Il sistema è stato progettato con la testabilità come requisito architetturale.

### ❌ Cattivo esempio: Test che dipende da componenti volatili

```java
// Test che dipende da database e UI — fragile e lento
public class BadCheckoutTest {
    private WebDriver driver;
    private DatabaseCleaner dbCleaner;

    @BeforeEach
    void setUp() {
        // Avvia browser reale e database
        driver = new ChromeDriver();
        dbCleaner = new DatabaseCleaner();
        dbCleaner.clean();
    }

    @Test
    void shouldCompleteCheckout() {
        // Test end-to-end lento e fragile
        driver.get("http://localhost:8080/login");
        driver.findElement(By.id("email")).sendKeys("mario@example.com");
        driver.findElement(By.id("password")).sendKeys("password123");
        driver.findElement(By.id("login-btn")).click();

        driver.get("http://localhost:8080/cart");
        driver.findElement(By.id("add-product-1")).click();
        driver.findElement(By.id("checkout-btn")).click();

        // Dipende da UI — se il pulsante cambia ID, il test si rompe
        driver.findElement(By.id("confirm-order")).click();

        // Assert sul DOM invece che su dati
        String confirmationText =
            driver.findElement(By.id("confirmation-msg")).getText();
        assertTrue(confirmationText.contains("Ordine confermato"));

        // Verifica sul database (dipende da connessione e stato)
        Connection conn = DriverManager.getConnection("jdbc:postgresql://localhost/test");
        ResultSet rs = conn.createStatement()
            .executeQuery("SELECT COUNT(*) FROM orders");
        rs.next();
        assertEquals(1, rs.getInt(1));
    }

    @AfterEach
    void tearDown() {
        driver.quit();
        dbCleaner.clean();
    }
}
```

Spiegazione: Questo test è fragile e lento perche':
1) Dipende da un browser reale (WebDriver) — si rompe con cambi di layout
2) Dipende da un database reale — richiede configurazione e pulizia
3) Testa UI e business logic insieme — non si capisce cosa stia fallendo
4) Lento (secondi invece che millisecondi)
5) Non e' parte del design del sistema, e' un test "aggiunto dopo"

## Checklist

- [ ] I test non dipendono da GUI, database o framework esterni
- [ ] Il sistema espone una Testing API dedicata
- [ ] I test di unità sono eseguibili senza configurazione di infrastruttura
- [ ] I test sono indipendenti (eseguibili in qualsiasi ordine)
- [ ] I test sono veloci (millisecondi per unità, secondi per integrazione)
- [ ] Il sistema e' progettato per testabilità (DIP, Humble Object)
- [ ] Test di unità e integrazione sono separati in suite distinte

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[humble-object-pattern|Humble Object Pattern]] | implementazione | Come Humble Object abilita la testabilità del sistema |
| [[presenter-view|Presenter e View]] | correlazione | Presenter testabili grazie alla separazione Presenter/View |
| [[database-gateway|Database Gateway]] | correlazione | Gateway per testare use case senza database reale |
| [[boundary-anatomy|Boundary Anatomy]] | correlazione | I confini architetturali definiscono cosa entra nel test |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 28 | -- | I test come componenti del sistema architetturale |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
