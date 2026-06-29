# Service Layer

## 1. Descrizione

Il **Service Layer** definisce un confine (boundary) applicativo tra i client esterni e la logica di business. Stabilisce un insieme di operazioni disponibili e coordina la risposta dell'applicazione per ogni operazione. Funge da punto di ingresso unico per i client (web, API, mobile) e gestisce la demarcazione delle transazioni, la sicurezza, e l'orchestrazione.

Esistono due varianti principali:
- **Service Layer sottile (Thin)**: funge da facciata che delega al Domain Model, contenendo solo logica di coordinamento e transazionale.
- **Service Layer spesso (Thick)**: contiene una parte significativa della logica di business (tipicamente usato con Transaction Script).

Esempio tipico: `OrderService.placeOrder()` che coordina validazione, controllo credito, aggiornamento scorte, e notifica. Il servizio non contiene la logica di business di dominio (es. calcolo totale), ma orchestra le chiamate agli oggetti del dominio.

## 2. Quando usarlo

- Esistono piu client diversi (web, API REST, mobile, batch) che devono accedere alla stessa logica
- Si vuole centralizzare la gestione delle transazioni, sicurezza e auditing
- La logica di business richiede coordinamento tra piu oggetti del dominio
- Si devono esporre operazioni di business come unita atomiche ai client
- Si vuole isolare i client dalla complessita del modello di dominio
- Si applica un'architettura a strati (layered architecture)

## 3. Quando NON usarlo

- L'applicazione ha un solo client (es. semplice applicazione web monolitica)
- La logica di business e cosi semplice che il service layer diventa un pass-through senza valore aggiunto
- Si usa un Transaction Script come pattern di logica di business e non c'e bisogno di un ulteriore strato
- L'aggiunta del service layer introduce complessita inutile e l'applicazione non necessita di multipli punti di accesso
- Non ci sono operazioni transazionali che richiedono coordinamento tra oggetti
- L'applicazione e talmente piccola che il service layer sarebbe puramente cerimoniale

## 4. Vantaggi

- **Confine chiaro**: definisce un contratto stabile per tutti i client
- **Riutilizzo**: la stessa operazione di business e accessibile da qualsiasi client senza duplicazione
- **Transazioni centralizzate**: la demarcazione delle transazioni avviene in un unico punto
- **Sicurezza e auditing**: facile applicare controlli trasversali (security, logging) in un unico strato
- **Isolamento**: i client non conoscono il modello di dominio, solo le operazioni del servizio
- **Testabilita a livello di contratto**: test di integrazione che verificano operazioni complete

## 5. Svantaggi

- **Complessita aggiuntiva**: uno strato in piu da mantenere e navigare
- **Rischio di "anemic service"**: servizi che non fanno nulla se non delegare senza valore aggiunto
- **Duplicazione involontaria**: logica trasversale non ben incapsulata si replica tra servizi
- **Service Layer spesso fuori controllo**: se contiene troppa logica di business, diventa un Transaction Script con nomi diversi
- **Overhead di sviluppo**: ogni nuova operazione richiede un metodo nel servizio anche se semplice
- **Difficolta a mantenere "thin service"**: la tentazione di mettere logica di business nei servizi e forte

## 6. Regole

- Il service layer non deve contenere logica di business del dominio (quella va nel Domain Model)
- Ogni metodo del servizio deve rappresentare una operazione di business atomica e completa
- Le transazioni devono essere gestite a livello di servizio (mai nei controller o nel dominio)
- I metodi del servizio devono essere stateless: tutto lo stato necessario e passato come parametro o caricato
- I parametri di input e output dovrebbero essere DTO (Data Transfer Object) o parametri semplici
- Il service layer e il punto dove applicare cross-cutting concerns (sicurezza, logging, validazione)
- Separare le interfacce del servizio dall'implementazione per disaccoppiamento

## 7. Best Practices

- Utilizzare **DTO** per separare il modello di dominio dal contratto del servizio
- Applicare **Transaction per Request** pattern: aprire una transazione all'inizio del metodo e committare prima del return
- Implementare servizi come **classi stateless** (tutto lo stato e caricato dal repository)
- Utilizzare un **astrazione delle transazioni** (es. @Transactional di Spring, o programmatica)
- Separare **interfacce** del servizio per facilitare test e sostituzione
- Documentare ogni metodo del servizio come contratto: pre-condizioni, post-condizioni, eccezioni
- Non esporre mai entita del dominio direttamente al client — usare DTO
- Raggruppare servizi per dominio logico (es. BillingService, ShippingService, NotificationService)

## 8. Errori comuni

- Mettere logica di business nel service layer anziche nel Domain Model (Anemic Domain Model + Fat Service)
- Mischiare responsabilita di presentazione nel servizio (restituire ViewModel invece di DTO)
- Non gestire le transazioni correttamente, lasciando connessioni aperte o senza commit
- Servizi enormi (God Service) con troppe responsabilita non correlate
- Esporre entita JPA/Hibernate direttamente al client causando LazyInitializationException
- Creare dipendenze circolari tra servizi
- Implementare la stessa logica trasversale (logging, auditing) manualmente in ogni metodo
- Non gestire eccezioni di dominio trasformandole in errori HTTP o messaggi appropriati

## 9. Esempi

### Buona implementazione — Service Layer sottile con Domain Model

```java
// DTO per la richiesta
public class PlaceOrderRequest {
    private Long customerId;
    private List<OrderLineRequest> items;
    // getter e setter...
}

public class OrderLineRequest {
    private Long productId;
    private int quantity;
    // getter e setter...
}

// DTO per la risposta
public class OrderResponse {
    private Long orderId;
    private Money total;
    private String status;
    private LocalDateTime createdAt;

    public static OrderResponse from(Order order) {
        OrderResponse response = new OrderResponse();
        response.orderId = order.getId();
        response.total = order.calculateTotal();
        response.status = order.getStatus().name();
        response.createdAt = LocalDateTime.now();
        return response;
    }
}

// Interfaccia del servizio
public interface OrderService {
    OrderResponse placeOrder(PlaceOrderRequest request);
    OrderResponse getOrder(Long orderId);
    void cancelOrder(Long orderId);
}

// Implementazione del servizio — sottile, orchestra il Domain Model
@Service
@Transactional
public class OrderServiceImpl implements OrderService {

    private final OrderRepository orderRepository;
    private final CustomerRepository customerRepository;
    private final ProductRepository productRepository;
    private final PricingStrategy pricingStrategy;
    private final EventPublisher eventPublisher;

    public OrderServiceImpl(OrderRepository orderRepository,
                            CustomerRepository customerRepository,
                            ProductRepository productRepository,
                            PricingStrategy pricingStrategy,
                            EventPublisher eventPublisher) {
        this.orderRepository = orderRepository;
        this.customerRepository = customerRepository;
        this.productRepository = productRepository;
        this.pricingStrategy = pricingStrategy;
        this.eventPublisher = eventPublisher;
    }

    @Override
    public OrderResponse placeOrder(PlaceOrderRequest request) {
        // 1. Carica entita necessarie (delega ai Repository)
        Customer customer = customerRepository.findById(request.getCustomerId())
            .orElseThrow(() -> new CustomerNotFoundException(request.getCustomerId()));

        // 2. Crea ordine tramite il Domain Model (factory method)
        Order order = new Order(customer, pricingStrategy);

        // 3. Aggiunge linee — la logica di business e nell'Order, non qui
        for (OrderLineRequest item : request.getItems()) {
            Product product = productRepository.findById(item.getProductId())
                .orElseThrow(() -> new ProductNotFoundException(item.getProductId()));
            order.addLineItem(product, item.getQuantity());
        }

        // 4. Submit — contiene regole di business (credito, validazione)
        order.submit();

        // 5. Persiste
        orderRepository.save(order);

        // 6. Evento di dominio (effetto collaterale, non business logic)
        eventPublisher.publish(new OrderPlacedEvent(order.getId(), customer.getId()));

        // 7. Ritorna DTO
        return OrderResponse.from(order);
    }

    @Override
    @Transactional(readOnly = true)
    public OrderResponse getOrder(Long orderId) {
        Order order = orderRepository.findById(orderId)
            .orElseThrow(() -> new OrderNotFoundException(orderId));
        return OrderResponse.from(order);
    }

    @Override
    public void cancelOrder(Long orderId) {
        Order order = orderRepository.findById(orderId)
            .orElseThrow(() -> new OrderNotFoundException(orderId));
        order.cancel(); // Comportamento nel dominio
        orderRepository.save(order);
        eventPublisher.publish(new OrderCancelledEvent(order.getId()));
    }
}
```

### Cattiva implementazione — Fat Service con Anemic Domain Model

```java
// ERRORE: Service Layer spesso con logica di business invece del Domain Model
@Service
public class OrderService {

    @Autowired
    private OrderJpaRepository orderRepo;

    @Autowired
    private CustomerJpaRepository customerRepo;

    @Autowired
    private ProductJpaRepository productRepo;

    // ERRORE: logica di business nel service, non nel dominio
    public OrderResponse placeOrder(PlaceOrderRequest request) {
        // Validazione nel servizio — dovrebbe essere nel dominio
        if (request.getItems() == null || request.getItems().isEmpty()) {
            throw new IllegalArgumentException("Order must have at least one item");
        }

        Customer customer = customerRepo.findById(request.getCustomerId()).orElseThrow();

        Order order = new Order(); // Anemic — solo setter
        order.setCustomerId(customer.getId());

        BigDecimal total = BigDecimal.ZERO;
        for (OrderLineRequest item : request.getItems()) {
            Product product = productRepo.findById(item.getProductId()).orElseThrow();

            // ERRORE: logica di calcolo prezzo qui, non nel dominio
            BigDecimal lineTotal;
            if (item.getQuantity() >= 10) {
                lineTotal = product.getPrice().multiply(BigDecimal.valueOf(item.getQuantity()))
                    .multiply(new BigDecimal("0.85")); // sconto volume
            } else {
                lineTotal = product.getPrice().multiply(BigDecimal.valueOf(item.getQuantity()));
            }

            OrderItem orderItem = new OrderItem();
            orderItem.setProductId(product.getId());
            orderItem.setQuantity(item.getQuantity());
            orderItem.setLineTotal(lineTotal);
            order.getItems().add(orderItem);

            total = total.add(lineTotal);
        }

        // ERRORE: controllo credito qui
        if (customer.getCreditLimit().compareTo(total) < 0) {
            throw new BusinessException("Insufficient credit");
        }

        order.setStatus("SUBMITTED");
        order.setTotal(total);
        order.setCreatedAt(LocalDateTime.now());

        orderRepo.save(order);

        return OrderResponse.from(order);
    }

    // ERRORE: gestione transazionale implicita e non dichiarata
    // ERRORE: esposizione di entita JPA (Order, Customer con lazy loading)
    // ERRORE: nessuna separazione tra contratto API e dominio
    // ERRORE: mescolanza di responsabilita: DTO mapping, business logic, persistence
}
```

## 10. Checklist

- [ ] Il service layer e sottile: orchestra ma non contiene logica di business del dominio
- [ ] Ogni servizio ha una singola responsabilita ben definita
- [ ] Le transazioni sono gestite a livello di servizio (non nei controller o nel dominio)
- [ ] I DTO sono usati per separare il contratto dal modello di dominio
- [ ] I servizi sono stateless e thread-safe
- [ ] L'interfaccia del servizio e separata dall'implementazione
- [ ] Le eccezioni del dominio sono tradotte in risposte significative per il client
- [ ] Cross-cutting concerns (logging, auditing, security) sono applicati centralmente
- [ ] I servizi non dipendono direttamente da framework di presentazione (HTTP, Servlet)
- [ ] I metodi del servizio rappresentano operazioni atomiche di business
- [ ] Non ci sono dipendenze circolari tra servizi
- [ ] I test di integrazione coprono il comportamento transazionale dei servizi

## 11. Collegamenti

- **Transaction Script**: alternativa usata come foundation per service layer spesso — [transaction-script.md](transaction-script.md)
- **Domain Model**: back-end del service layer sottile — [domain-model.md](domain-model.md)
- **Unit of Work**: coordina le modifiche multiple gestite dal servizio — [unit-of-work.md](unit-of-work.md)
- **Data Mapper**: persistenza degli oggetti del dominio manipolati dal servizio — [data-mapper.md](data-mapper.md)
- **Lazy Load**: previene caricamenti indesiderati durante il servizio — [lazy-load.md](lazy-load.md)
- **Active Record**: alternativa se la logica e semplice e non serve service layer — [active-record.md](active-record.md)

## 12. Fonti

- Fowler, Martin. *Patterns of Enterprise Application Architecture*. Addison-Wesley, 2002. Chapter 9: Domain Logic Patterns (pp. 95-100). ISBN: 978-0321127426.
- Evans, Eric. *Domain-Driven Design*. Addison-Wesley, 2003. (Service Layer come application boundary.)
- Gamma, Erich et al. *Design Patterns: Elements of Reusable Object-Oriented Software*. Addison-Wesley, 1994. (Facade pattern.)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[dependency-inversion-principle|Dependency Inversion Principle]] | IMPLEMENTS | service-layer inietta dipendenze come astrazioni, invertendo il flusso di controllo |
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | service-layer separa la configurazione delle dipendenze / logica applicativa / coordinamento transazionale |
| [[domain-model|Domain Model]] | SUPPORTS | Service Layer definisce il confine dell'applicazione sopra il Domain Model |
| [[transaction-script|Transaction Script]] | ALTERNATIVE_TO | Service Layer con Domain Model vs Transaction Script: due approcci alla business logic |

