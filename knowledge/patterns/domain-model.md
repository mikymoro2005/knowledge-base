# Domain Model

## 1. Descrizione

Il **Domain Model** e un pattern di logica di business che organizza il codice come un ricco modello a oggetti dove comportamento e dati sono combinati. Ogni entita del dominio (Invoice, LineItem, Product, Customer) e rappresentata da un oggetto che incapsula sia lo stato che le regole di business che operano su di esso.

A differenza del Transaction Script, il Domain Model sfrutta relazioni tra oggetti, polimorfismo, ereditarieta e composizione per modellare fedelmente il dominio. Esempio classico: un `Invoice` contiene `LineItem` che referenziano un `Product` con una `PricingStrategy`. Le regole di business (es. "calcola totale", "applica sconto", "verifica disponibilita creditizia") sono metodi degli oggetti stessi.

Il Domain Model richiede solitamente un Data Mapper o un ORM per la persistenza, poiche la struttura a oggetti raramente corrisponde direttamente alle tabelle del database.

## 2. Quando usarlo

- La logica di business e complessa, con molte regole, validazioni e interazioni tra entita
- Il dominio presenta comportamenti che dipendono dallo stato degli oggetti
- Le regole di business evolvono frequentemente e devono essere mantenibili
- Esistono relazioni complesse tra entita del dominio (gerarchie, aggregazioni, composizioni)
- Si vuole sfruttare polimorfismo e incapsulamento per gestire variazioni del comportamento
- Il team ha esperienza con paradigmi OOP e design pattern

## 3. Quando NON usarlo

- La logica di business e semplice e lineare (CRUD, validazioni basilari)
- Il dominio ha poche relazioni e comportamenti semplici
- Il costo di introdurre un ORM o Data Mapper non e giustificato dalla complessita
- L'applicazione ha requisiti di performance estremi che soffrirebbero dell'overhead OOP
- Il team non ha familiarita con pattern OOP complessi
- C'e un disallineamento significativo tra modello a oggetti e struttura del database

## 4. Vantaggi

- **Fedelta al dominio**: il codice riflette direttamente il linguaggio e i concetti del business
- **Manutenibilita**: le modifiche alle regole di business sono localizzate in singoli oggetti
- **Riutilizzo**: il comportamento e ereditabile e componibile attraverso ereditarieta e composizione
- **Testabilita**: ogni oggetto puo essere testato isolatamente con unit test
- **Estensibilita**: nuovo comportamento si aggiunge creando nuove classi o estendendo esistenti
- **Polimorfismo**: gestione elegante di variazioni (es. PricingStrategy) senza if-else dispersi
- **Coesione**: dati e comportamento che operano su quei dati sono nello stesso oggetto

## 5. Svantaggi

- **Complessita**: richiede una buona progettazione OOP e conoscenza dei pattern
- **Overhead**: necessita di un mapping O/R (Data Mapper, Hibernate, JPA) che introduce complessita
- **Curva di apprendimento**: il team deve comprendere il modello e le sue relazioni
- **Performance**: puo soffrire di problemi di lazy loading, N+1 queries, fetching strategies
- **Sforzo iniziale maggiore**: richiede piu tempo di progettazione rispetto a Transaction Script
- **Rischio di over-engineering**: per domini semplici, introduce complessita inutile

## 6. Regole

- Ogni oggetto del dominio deve rappresentare un concetto del business (ubiquitous language)
- Il comportamento deve essere incapsulato con i dati a cui si applica
- Le regole di business non devono trapelare nel layer di servizio o di presentazione
- Le dipendenze tecniche (ORM, database, framework) devono essere isolate dal dominio
- Le relazioni tra oggetti devono rispettare il dominio, non la struttura del database
- L'identita di un oggetto e definita da un ID, non dallo stato di tutti i suoi campi

## 7. Best Practices

- Utilizzare il **Value Object** per concetti senza identita (Money, Address, DateRange)
- Progettare **Aggregate Root** per definire confini di consistenza (es. Order e' radice, OrderItem no)
- Applicare **Factory** per costruzione complessa di oggetti (es. `Order.createOrder(customer, items)`)
- Separare la logica di dominio dall'infrastruttura con **Repository** e **Data Mapper**
- Utilizzare **Domain Events** per comunicare cambiamenti significativi tra oggetti
- Tenere il modello persistence-ignorant: gli oggetti non sanno come vengono salvati
- Scrivere test unitari che verificano il comportamento del dominio senza infrastruttura
- Applicare **Specification** pattern per regole di business complesse (es. `Order.isOverdue()`)

## 8. Errori comuni

- **Anemic Domain Model**: oggetti senza comportamento, solo getter/setter — di fatto un Transaction Script travestito
- **Infiltrate l'infrastruttura**: oggetti di dominio che dipendono da Hibernate, JPA, JDBC
- **Ignorare gli Aggregate boundary**: modificare oggetti interni senza passare dalla radice
- **Modellare il database invece del dominio**: classi che rispecchiano le tabelle invece dei concetti di business
- **Getter/Setter ovunque senza incapsulamento**: rompere l'incapsulamento esponendo tutto
- **Dipendenza da ID surrogati invece di identita naturale** (es. equals/hashCode basato su ID di database)
- **Caricare troppo in una transazione**: lazy loading che causa LazyInitializationException o N+1
- **Non gestire la concorrenza**: due utenti modificano lo stesso aggregate simultaneamente

## 9. Esempi

### Buona implementazione — Invoice con LineItem e PricingStrategy

```java
// Value Object
public class Money {
    private final BigDecimal amount;
    private final String currency;

    public Money(BigDecimal amount, String currency) {
        this.amount = Objects.requireNonNull(amount);
        this.currency = Objects.requireNonNull(currency);
    }

    public Money add(Money other) {
        if (!this.currency.equals(other.currency)) {
            throw new IllegalArgumentException("Currency mismatch");
        }
        return new Money(this.amount.add(other.amount), this.currency);
    }

    public Money multiply(BigDecimal multiplier) {
        return new Money(this.amount.multiply(multiplier), this.currency);
    }

    // Nessun setter — immutabile
    public BigDecimal getAmount() { return amount; }
    public String getCurrency() { return currency; }
}

// Interfaccia Strategy per pricing
public interface PricingStrategy {
    Money calculatePrice(Product product, int quantity);
}

public class StandardPricingStrategy implements PricingStrategy {
    @Override
    public Money calculatePrice(Product product, int quantity) {
        return product.getBasePrice().multiply(BigDecimal.valueOf(quantity));
    }
}

public class VolumeDiscountStrategy implements PricingStrategy {
    private static final int VOLUME_THRESHOLD = 10;
    private static final BigDecimal DISCOUNT_RATE = new BigDecimal("0.85");

    @Override
    public Money calculatePrice(Product product, int quantity) {
        Money base = product.getBasePrice().multiply(BigDecimal.valueOf(quantity));
        if (quantity >= VOLUME_THRESHOLD) {
            return base.multiply(DISCOUNT_RATE);
        }
        return base;
    }
}

// Entity
public class Product {
    private final Long id;
    private final String name;
    private final Money basePrice;

    public Product(Long id, String name, Money basePrice) {
        this.id = Objects.requireNonNull(id);
        this.name = Objects.requireNonNull(name);
        this.basePrice = Objects.requireNonNull(basePrice);
    }

    public Money getBasePrice() { return basePrice; }
    public Long getId() { return id; }
    public String getName() { return name; }
}

// Entity — root dell'aggregato Order
public class Order {
    private final Long id;
    private final Customer customer;
    private final List<OrderLine> lineItems = new ArrayList<>();
    private OrderStatus status = OrderStatus.PENDING;
    private PricingStrategy pricingStrategy;

    public Order(Long id, Customer customer, PricingStrategy pricingStrategy) {
        this.id = Objects.requireNonNull(id);
        this.customer = Objects.requireNonNull(customer);
        this.pricingStrategy = Objects.requireNonNull(pricingStrategy);
    }

    public void addLineItem(Product product, int quantity) {
        if (status != OrderStatus.PENDING) {
            throw new IllegalStateException("Can only add items to pending orders");
        }
        Money price = pricingStrategy.calculatePrice(product, quantity);
        this.lineItems.add(new OrderLine(product, quantity, price));
    }

    public Money calculateTotal() {
        return lineItems.stream()
                .map(OrderLine::getLineTotal)
                .reduce(Money::add)
                .orElse(new Money(BigDecimal.ZERO, "USD"));
    }

    public void submit() {
        if (lineItems.isEmpty()) {
            throw new IllegalStateException("Cannot submit an empty order");
        }
        if (!customer.hasSufficientCredit(calculateTotal())) {
            throw new IllegalStateException("Insufficient credit");
        }
        this.status = OrderStatus.SUBMITTED;
    }

    public OrderStatus getStatus() { return status; }
}

// Value Object interno all'aggregato
public class OrderLine {
    private final Product product;
    private final int quantity;
    private final Money lineTotal;

    public OrderLine(Product product, int quantity, Money lineTotal) {
        this.product = product;
        this.quantity = quantity;
        this.lineTotal = lineTotal;
    }

    public Money getLineTotal() { return lineTotal; }
}
```

### Cattiva implementazione — Anemic Domain Model (sembra Domain Model ma e' Transaction Script)

```java
// ERRORE: Anemic Domain Model — oggetti senza comportamento
@Entity
@Table(name = "orders")
public class Order {
    @Id
    private Long id;

    @Column
    private String customerName;

    @Column
    private BigDecimal creditUsed;

    @Column
    private String status;

    @OneToMany
    private List<OrderItem> items;

    // Solo getter e setter — nessun comportamento!
    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    public String getCustomerName() { return customerName; }
    public void setCustomerName(String n) { this.customerName = n; }
    public BigDecimal getCreditUsed() { return creditUsed; }
    public void setCreditUsed(BigDecimal c) { this.creditUsed = c; }
    public String getStatus() { return status; }
    public void setStatus(String s) { this.status = s; }
    public List<OrderItem> getItems() { return items; }
    public void setItems(List<OrderItem> i) { this.items = i; }
}

// La logica di business finisce nei service layer — Transaction Script travestito
@Service
public class OrderService {
    public void submitOrder(Long orderId) {
        // ERRORE: logica di business fuori dal modello
        Order order = orderRepository.findById(orderId);
        BigDecimal total = BigDecimal.ZERO;
        for (OrderItem item : order.getItems()) {
            total = total.add(item.getPrice().multiply(BigDecimal.valueOf(item.getQuantity())));
        }
        if (total.compareTo(BigDecimal.valueOf(1000)) > 0) {
            throw new BusinessException("Insufficient credit");
        }
        order.setStatus("SUBMITTED"); // setter viola incapsulamento
        orderRepository.save(order);
    }
}
```

## 10. Checklist

- [ ] Ogni oggetto del dominio incapsula sia dati che comportamento rilevante
- [ ] Non esistono oggetti "anemici" con solo getter/setter senza logica
- [ ] Le regole di business sono implementate nel dominio, non nei service layer
- [ ] Gli aggregati hanno confini chiari con radici (Aggregate Root) definite
- [ ] Le dipendenze infrastrutturali (ORM, DB) non contaminano il modello
- [ ] I Value Object sono immutabili
- [ ] L'identita degli oggetti (equals/hashCode) e correttamente definita
- [ ] I repository forniscono accesso ai soli Aggregate Root
- [ ] Il modello utilizza l'ubiquitous language del dominio
- [ ] I test unitari verificano il comportamento del dominio senza infrastruttura
- [ ] Le transazioni operano a livello di singolo aggregate
- [ ] Il polimorfismo e utilizzato per gestire variazioni di comportamento

## 11. Collegamenti

- **Transaction Script**: alternativa per domini semplici — [transaction-script.md](transaction-script.md)
- **Data Mapper**: necessario per la persistenza del Domain Model — [data-mapper.md](data-mapper.md)
- **Unit of Work**: coordina la persistenza di modifiche multiple — [unit-of-work.md](unit-of-work.md)
- **Lazy Load**: evita caricamenti eccessivi nelle relazioni del modello — [lazy-load.md](lazy-load.md)
- **Service Layer**: facciata che espone operazioni del dominio ai client — [service-layer.md](service-layer.md)
- **Active Record**: alternativa piu semplice ma meno isolata — [active-record.md](active-record.md)

## 12. Fonti

- Fowler, Martin. *Patterns of Enterprise Application Architecture*. Addison-Wesley, 2002. Chapter 9: Domain Logic Patterns (pp. 87-95, 116-123). ISBN: 978-0321127426.
- Evans, Eric. *Domain-Driven Design: Tackling Complexity in the Heart of Software*. Addison-Wesley, 2003.
- Vernon, Vaughn. *Implementing Domain-Driven Design*. Addison-Wesley, 2013.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[repository|Repository (DDD)]] | SUPPORTED_BY | Repository (DDD) lavora con il Domain Model per mantenere il dominio isolato |
| [[factory|Factory (DDD)]] | SUPPORTED_BY | Factory (DDD) lavora con il Domain Model per mantenere il dominio isolato |
| [[specification|Specification]] | SUPPORTED_BY | Specification lavora con il Domain Model per mantenere il dominio isolato |
| [[transaction-script|Transaction Script]] | ALTERNATIVE_TO | domain-model e transaction-script sono pattern architetturali alternativi per la business logic |
| [[table-module|Table Module]] | ALTERNATIVE_TO | domain-model e table-module sono pattern architetturali alternativi per la business logic |
| [[active-record|Active Record]] | RELATED_TO | Active Record accoppia il modello al database, a differenza di Data Mapper |
| [[service-layer|Service Layer]] | SUPPORTED_BY | Service Layer definisce il confine dell'applicazione sopra il Domain Model |

