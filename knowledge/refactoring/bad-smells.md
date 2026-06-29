---
---

# Code Smells Catalog

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `bad-smells`

---

## Descrizione

Code smells are surface indications that usually correspond to a deeper problem in the system. They are not bugs — they are structural characteristics that suggest the code may need refactoring. Fowler's catalog defines 22 code smells, each with its own recommended refactoring techniques. Smells make code harder to maintain, understand, and extend. Recognizing smells is the first skill a refactoring practitioner must develop.

## Quando usarlo

- During code review to identify areas needing improvement
- Before starting a refactoring session — scan code for smells
- When onboarding to a new codebase — smell detection builds understanding
- When estimating technical debt in a legacy system
- When writing new code — to recognize and avoid introducing smells
- During design discussions to articulate structural problems precisely

## Quando NON usarlo

- As a substitute for deeper architectural analysis — smells are symptoms, not root causes
- To justify unnecessary refactoring of working, stable code
- As a rigid checklist — some code may legitimately exhibit a smell-like characteristic
- In code that is scheduled for replacement
- When the team is not equipped to perform the recommended refactorings

## Vantaggi

- Provides a shared vocabulary for discussing code quality problems
- Links each problem to specific, proven refactoring solutions
- Helps developers develop the skill of recognizing problematic code
- Covers a wide range of structural issues from methods to class hierarchies
- Language-agnostic — applicable to Java, C#, and most OO languages
- Prioritizes the most impactful problems (Duplicated Code, Long Method)

## Svantaggi

- Some smells are subjective (e.g., what constitutes "long" is context-dependent)
- Can lead to over-refactoring if applied without judgment
- The catalog is OO-focused — less directly applicable to functional or procedural code
- Some smells overlap (e.g., Large Class and Divergent Change are related)
- Novices may misdiagnose smells and apply wrong refactorings
- Does not address architectural or ecosystem-level problems

## Regole

1. A smell is a symptom, not a diagnosis — always understand the underlying cause before refactoring.
2. Address the most painful smells first — the code that hurts most to work with.
3. Use the specific refactoring technique recommended for each smell.
4. Do not fix a smell if the code is working and stable with no planned changes.
5. Prioritize smells by impact: Duplicated Code, Long Method, and Large Class are the most damaging.

## Best Practices

- Learn to recognize smells by reading code — practice on open-source projects.
- Use automated tools (SonarQube, PMD, IntelliJ inspections) to detect common smells.
- When you identify a smell, check for related smells (e.g., Large Class often hides Divergent Change).
- Pair with another developer when deciding whether a smell warrants refactoring.
- Document the smell and the refactoring applied in the commit message.
- Revisit code periodically — smells can re-emerge after changes.

## Errori comuni

- Fixing a smell in one place while introducing the same smell elsewhere.
- Applying a refactoring that eliminates a smell but introduces a worse one (e.g., removing Long Method but creating Message Chains).
- Refactoring a smell without having test coverage first.
- Misdiagnosing a smell because the code looks unusual but is actually correct.
- Gold-plating — spending excessive time on smells in stable, low-churn code.

## Esempi

### 1. Duplicated Code

The most common and most damaging smell. The same code structure appears in multiple places.

**Refactoring**: Extract Method, Pull Up Method, Form Template Method.

### ✅ Buon esempio (Duplicated Code)

```java
// AFTER: Extract Method removes duplication
public class InvoiceService {
    public BigDecimal calculateElectronicsTotal(List<Item> items) {
        BigDecimal subtotal = sumPrices(items);
        return applyTax(subtotal, new BigDecimal("0.08"));
    }

    public BigDecimal calculateGroceryTotal(List<Item> items) {
        BigDecimal subtotal = sumPrices(items);
        return applyTax(subtotal, new BigDecimal("0.04"));
    }

    private BigDecimal sumPrices(List<Item> items) {
        return items.stream()
                .map(Item::getPrice)
                .reduce(BigDecimal.ZERO, BigDecimal::add);
    }

    private BigDecimal applyTax(BigDecimal amount, BigDecimal rate) {
        return amount.add(amount.multiply(rate));
    }
}
```

### ❌ Cattivo esempio (Duplicated Code)

```java
public class InvoiceService {
    public BigDecimal calculateElectronicsTotal(List<Item> items) {
        BigDecimal subtotal = BigDecimal.ZERO;
        for (Item item : items) {
            subtotal = subtotal.add(item.getPrice());
        }
        return subtotal.add(subtotal.multiply(new BigDecimal("0.08")));
    }

    public BigDecimal calculateGroceryTotal(List<Item> items) {
        BigDecimal subtotal = BigDecimal.ZERO;
        for (Item item : items) {
            subtotal = subtotal.add(item.getPrice());
        }
        return subtotal.add(subtotal.multiply(new BigDecimal("0.04")));
    }
}
```

### 2. Long Method

Methods that are too long are hard to understand, test, and reuse. The longer a method, the harder it is to understand.

**Refactoring**: Extract Method, Replace Temp with Query, Introduce Parameter Object, Preserve Whole Object.

### ✅ Buon esempio (Long Method)

```java
public class OrderProcessor {
    public void processOrder(Order order) {
        if (!isValidOrder(order)) {
            throw new IllegalArgumentException("Invalid order");
        }
        BigDecimal total = calculateTotal(order);
        applyDiscounts(order, total);
        chargeCustomer(order, total);
        sendConfirmation(order);
    }

    private boolean isValidOrder(Order order) {
        return order != null && order.hasItems() && order.getCustomer() != null;
    }

    private BigDecimal calculateTotal(Order order) { /* ... */ return total; }
    private void applyDiscounts(Order order, BigDecimal total) { /* ... */ }
    private void chargeCustomer(Order order, BigDecimal total) { /* ... */ }
    private void sendConfirmation(Order order) { /* ... */ }
}
```

### ❌ Cattivo esempio (Long Method)

```java
public void processOrder(Order order) {
    // 80 lines of logic: validation, calculation, discount, charging, notification
    if (order == null || !order.hasItems() || order.getCustomer() == null) {
        throw new IllegalArgumentException("Invalid order");
    }
    BigDecimal total = BigDecimal.ZERO;
    for (Item item : order.getItems()) {
        total = total.add(item.getPrice());
    }
    if (order.getCustomer().isPremium()) {
        total = total.multiply(new BigDecimal("0.9"));
    }
    // ... discounts, charging logic, email logic ... all in one method
}
```

### 3. Large Class

A class that has too many fields, methods, or lines of code. It tries to do too much and violates the Single Responsibility Principle.

**Refactoring**: Extract Class, Extract Subclass, Extract Interface.

### ✅ Buon esempio (Large Class → Extract Class)

```java
public class Customer {
    private String name;
    private String email;
    // Customer-specific behavior only
}

public class CustomerOrderHistory {
    private List<Order> orders;
    // Order history behavior only
}

public class CustomerPaymentManager {
    private List<Payment> payments;
    // Payment behavior only
}
```

### ❌ Cattivo esempio (Large Class)

```java
public class Customer {
    private String name;
    private String email;
    private List<Order> orders;
    private List<Payment> payments;
    private List<Invoice> invoices;
    private List<SupportTicket> tickets;
    private Address shippingAddress;
    private Address billingAddress;
    // ... 30 more fields and 50 methods mixing order, payment, support logic
}
```

### 4. Long Parameter List

Methods that take too many parameters are hard to understand and call correctly.

**Refactoring**: Replace Parameter with Method, Introduce Parameter Object, Preserve Whole Object.

### ✅ Buon esempio (Long Parameter List → Introduce Parameter Object)

```java
public class BookingService {
    public boolean bookRoom(BookingRequest request) {
        // Use request object
    }
}

public class BookingRequest {
    private RoomType type;
    private LocalDate checkIn;
    private LocalDate checkOut;
    private int guests;
    private boolean breakfastIncluded;
    // getters
}
```

### ❌ Cattivo esempio (Long Parameter List)

```java
public boolean bookRoom(RoomType type, LocalDate checkIn, LocalDate checkOut,
                        int guests, boolean breakfastIncluded, boolean lateCheckout,
                        String specialRequests, String promoCode, String paymentMethod) {
    // ...
}
```

### 5. Divergent Change

A class that changes in different ways for different reasons. When you need to change the class, you find yourself changing the same class for different reasons.

**Refactoring**: Extract Class (separate each concern into its own class).

### ✅ Buon esempio (Divergent Change → Extract Class)

```java
public class TaxCalculator {
    public BigDecimal calculateTax(Order order) { /* ... */ }
}

public class InvoiceGenerator {
    public Invoice generate(Order order) { /* ... */ }
}

public class EmailNotifier {
    public void sendConfirmation(Order order) { /* ... */ }
}
```

### ❌ Cattivo esempio (Divergent Change)

```java
public class OrderService {
    public BigDecimal calculateTax(Order order) { /* ... */ }
    public Invoice generateInvoice(Order order) { /* ... */ }
    public void sendConfirmationEmail(Order order) { /* ... */ }
    public void updateInventory(Order order) { /* ... */ }
    public void chargePayment(Order order) { /* ... */ }
}
// Changes for tax, invoicing, email, inventory, or payment all affect this class.
```

### 6. Shotgun Surgery

The opposite of Divergent Change: a single change requires many small changes across many different classes. You have to open many files to make one logical change.

**Refactoring**: Move Method, Move Field, Inline Class.

### ✅ Buon esempio (Shotgun Surgery → Move Method)

```java
public class CustomerValidator {
    public boolean isValid(Customer customer) {
        return customer != null && customer.getEmail() != null;
    }
}
// All email validation logic is in one place.
```

### ❌ Cattivo esempio (Shotgun Surgery)

```java
// To add a new validation rule for email, you must edit:
public class Order { public boolean isValid() { /* email check */ } }
public class Customer { public boolean isValid() { /* email check */ } }
public class Checkout { public boolean isValid() { /* email check */ } }
public class Registration { public boolean isValid() { /* email check */ } }
```

### 7. Feature Envy

A method that seems more interested in another class's data than its own. It accesses the data of another object more than its own data.

**Refactoring**: Move Method (move the method to the class it envies).

### ✅ Buon esempio (Feature Envy → Move Method)

```java
public class Customer {
    private String name;
    private String email;

    public boolean isValid() {
        return name != null && !name.isEmpty()
            && email != null && email.contains("@");
    }
}

public class OrderService {
    public void process(Order order, Customer customer) {
        if (customer.isValid()) { // Delegates to the envied class
            // process order
        }
    }
}
```

### ❌ Cattivo esempio (Feature Envy)

```java
public class OrderService {
    public void process(Order order, Customer customer) {
        // Envying Customer's data
        if (customer.getName() != null && !customer.getName().isEmpty()
            && customer.getEmail() != null && customer.getEmail().contains("@")) {
            // process order
        }
    }
}
```

### 8. Data Clumps

Groups of data items that frequently appear together in multiple places. If you see the same three or four data items together in many places, they want to be a class.

**Refactoring**: Extract Class (bundle the clump into an object), Introduce Parameter Object.

### ✅ Buon esempio (Data Clumps → Extract Class)

```java
public class Address {
    private String street;
    private String city;
    private String zipCode;
    private String country;
    // Validation and formatting logic lives here
}

public class Customer {
    private Address address;
}

public class Warehouse {
    private Address address;
}
```

### ❌ Cattivo esempio (Data Clumps)

```java
public class Customer {
    private String street;
    private String city;
    private String zipCode;
    private String country;
}

public class Warehouse {
    private String warehouseStreet;
    private String warehouseCity;
    private String warehouseZipCode;
    private String warehouseCountry;
}
// Same clump repeated — no reuse of validation or formatting.
```

### 9. Primitive Obsession

Overuse of primitive types instead of small objects for simple tasks. Using `String` for phone numbers, `int` for money, `String` for email addresses.

**Refactoring**: Replace Data Value with Object, Extract Class, Introduce Parameter Object.

### ✅ Buon esempio (Primitive Obsession → Replace Data Value with Object)

```java
public class Email {
    private final String value;

    public Email(String value) {
        if (value == null || !value.contains("@") || !value.matches(".+@.+\\..+")) {
            throw new IllegalArgumentException("Invalid email: " + value);
        }
        this.value = value;
    }

    public String getValue() { return value; }

    @Override
    public boolean equals(Object o) { /* value equality */ }
    @Override
    public int hashCode() { /* value hash */ }
}

public class Customer {
    private Email email; // Strongly typed, validated on creation
}
```

### ❌ Cattivo esempio (Primitive Obsession)

```java
public class Customer {
    private String email; // Any string can be assigned — no validation

    public void setEmail(String email) {
        this.email = email; // Invalid emails accepted silently
    }
}
```

### 10. Switch Statements

Switch statements (or chained if-else) that check the same type condition in multiple places. Adding a new type requires editing every switch.

**Refactoring**: Replace Conditional with Polymorphism, Extract Method, Move Method.

### ✅ Buon esempio (Switch Statements → Polymorphism)

```java
public interface ShippingStrategy {
    BigDecimal calculateCost(Order order);
}

public class StandardShipping implements ShippingStrategy {
    public BigDecimal calculateCost(Order order) {
        return new BigDecimal("5.00");
    }
}

public class ExpressShipping implements ShippingStrategy {
    public BigDecimal calculateCost(Order order) {
        return new BigDecimal("15.00");
    }
}

public class ShippingCalculator {
    public BigDecimal calculate(Order order, ShippingStrategy strategy) {
        return strategy.calculateCost(order);
    }
}
```

### ❌ Cattivo esempio (Switch Statements)

```java
public BigDecimal calculateShipping(Order order, String type) {
    switch (type) {
        case "standard": return new BigDecimal("5.00");
        case "express": return new BigDecimal("15.00");
        case "overnight": return new BigDecimal("25.00");
        default: throw new IllegalArgumentException("Unknown type: " + type);
    }
}
// This switch appears in 5 other places checking the same type.
```

### 11. Parallel Inheritance Hierarchies

When adding a subclass to one hierarchy forces you to add a corresponding subclass to another hierarchy. This is a special case of Shotgun Surgery.

**Refactoring**: Move Method, Move Field (to break the parallelism).

### ✅ Buon esempio (Parallel Inheritance → Move Method)

```java
// Instead of maintaining parallel hierarchies, combine the axes of variation
public interface Renderable {
    String render();
    String getIcon();
    // Instead of separate Icon hierarchy that mirrors ScreenElement hierarchy
}
```

### ❌ Cattivo esempio (Parallel Inheritance)

```java
// Adding DesktopButton means you must also add DesktopButtonIcon
// Adding MobileButton means you must also add MobileButtonIcon
// Each new ScreenElement subclass requires a parallel Icon subclass.
```

### 12. Lazy Class

A class that does too little to justify its existence. It adds complexity without value.

**Refactoring**: Inline Class, Collapse Hierarchy.

### ✅ Buon esempio (Lazy Class → Inline Class)

```java
// BEFORE: LazyClass just delegates
public class OrderProcessor {
    private OrderLogger logger = new OrderLogger();
    public void process(Order order) {
        logger.log(order); // trivial delegation
    }
}

// AFTER: Inline the logger
public class OrderProcessor {
    public void process(Order order) {
        System.out.println("Processing order: " + order.getId());
    }
}
```

### ❌ Cattivo esempio (Lazy Class)

```java
public class OrderPrefixGenerator {
    public String generate() {
        return "ORD-"; // A one-line method wrapped in its own class
    }
}
// This class adds no value — it could be inlined or use a constant.
```

### 13. Speculative Generality

Code that is written to support features that "might be needed someday" but never are. Abstract classes with no concrete subclasses, unused parameters, unnecessary interfaces.

**Refactoring**: Inline Class, Collapse Hierarchy, Remove Parameter.

### ✅ Buon esempio (Speculative Generality → Inline Class)

```java
// BEFORE: AbstractPaymentProcessor is only ever extended by CreditCardProcessor
// AFTER: Merge into a single concrete class
public class PaymentProcessor {
    public void process(Payment payment) { /* ... */ }
}
```

### ❌ Cattivo esempio (Speculative Generality)

```java
public abstract class AbstractPaymentProcessor {
    protected abstract void validate(Payment payment);
    protected abstract void charge(Payment payment);
    protected abstract void notify(Payment payment);
}
// Only one subclass exists (CreditCardProcessor), written 2 years ago.
// No other implementations are planned.
```

### 14. Temporary Field

A field that is set only in certain circumstances but is used in others. Usually means the field is being used as a way to pass data between methods within a class.

**Refactoring**: Extract Class (put the temporary field and its related methods into a separate class), Introduce Parameter Object.

### ✅ Buon esempio (Temporary Field → Extract Class)

```java
public class OrderPricingService {
    public BigDecimal calculatePricing(Order order, PricingContext context) {
        return context.applyPricing(order);
    }
}

public class PricingContext {
    private final BigDecimal discountRate;
    private final BigDecimal taxRate;
    // Always set together
}
```

### ❌ Cattivo esempio (Temporary Field)

```java
public class OrderService {
    private BigDecimal discountRate; // Only set during holiday season
    private BigDecimal taxRate;      // Only set for international orders

    public BigDecimal calculateTotal(Order order) {
        if (discountRate != null) { // Conditional logic because field may not be set
            // ...
        }
        return total;
    }
}
```

### 15. Message Chains

A chain of calls like `a.getB().getC().getD()`. The client is coupled to the structure of the navigation. Changes anywhere in the chain break the client.

**Refactoring**: Hide Delegate (add methods to intermediate objects that hide the chain).

### ✅ Buon esempio (Message Chains → Hide Delegate)

```java
public class Department {
    private Manager manager;

    public String getManagerEmail() { // Hides the chain
        return manager.getEmail();
    }
}

public class Employee {
    private Department department;

    public String getManagerEmail() {
        return department.getManagerEmail();
    }
}

// Client
String email = employee.getManagerEmail();
```

### ❌ Cattivo esempio (Message Chains)

```java
// Client is coupled to Employee → Department → Manager → Email
String email = employee.getDepartment().getManager().getEmail();
// If Department changes how it stores Manager, or Manager changes email field,
// every client that navigates this chain breaks.
```

### 16. Middle Man

A class that mostly delegates to another class. If a class is doing nothing but delegating, it is a middle man.

**Refactoring**: Remove Middle Man, Inline Method.

### ✅ Buon esempio (Middle Man → Remove Middle Man)

```java
// Client calls the real object directly
public class Warehouse {
    public boolean hasInventory(String itemId, int quantity) {
        return inventoryService.checkAvailability(itemId, quantity);
    }
}
```

### ❌ Cattivo esempio (Middle Man)

```java
public class WarehouseProxy { // Exists only to delegate
    private Warehouse warehouse;

    public boolean hasInventory(String itemId, int quantity) {
        return warehouse.hasInventory(itemId, quantity);
    }

    public void ship(String itemId, int quantity) {
        warehouse.ship(itemId, quantity);
    }
    // ... every method is a trivial delegation
}
```

### 17. Inappropriate Intimacy

Two classes that are too close, spending too much time looking at each other's private parts. They have too much knowledge of each other's implementation details.

**Refactoring**: Move Method, Move Field, Change Bidirectional Association to Unidirectional, Extract Class.

### ✅ Buon esempio (Inappropriate Intimacy → Move Method)

```java
public class License {
    private Calendar expiryDate;

    public boolean isExpired() {
        return Calendar.getInstance().after(expiryDate);
    }
}

public class Car {
    private License license;

    public boolean isValid() {
        return license != null && !license.isExpired(); // Delegates to License
    }
}
```

### ❌ Cattivo esempio (Inappropriate Intimacy)

```java
public class Car {
    private License license;

    public boolean isValid() {
        // Car knows about License's internal field and calculations
        return license != null
            && Calendar.getInstance().after(license.getExpiryDate());
    }
}
```

### 18. Alternative Classes with Different Interfaces

Two classes that do the same thing but have different method names or signatures.

**Refactoring**: Rename Method, Move Method.

### ✅ Buon esempio → Unified Interface

```java
public interface PaymentGateway {
    PaymentResult charge(String cardNumber, BigDecimal amount);
}

public class StripeAdapter implements PaymentGateway {
    public PaymentResult charge(String cardNumber, BigDecimal amount) { /* ... */ }
}

public class PayPalAdapter implements PaymentGateway {
    public PaymentResult charge(String cardNumber, BigDecimal amount) { /* ... */ }
}
```

### ❌ Cattivo esempio (Different Interfaces)

```java
public class StripePayment {
    public TransactionResult processCharge(String token, double amount) { /* ... */ }
}

public class PayPalPayment {
    public PaymentStatus executePayment(String cardNumber, BigDecimal value) { /* ... */ }
}
// Same concept, different method names, parameter types, and return types.
```

### 19. Incomplete Library Class

A library class that does not provide the functionality you need, and you cannot modify it.

**Refactoring**: Introduce Foreign Method (add a method to a client class that uses the library), Introduce Local Extension (create a subclass or wrapper).

### ✅ Buon esempio (Incomplete Library → Introduce Foreign Method)

```java
// Cannot modify java.time.LocalDate, so add a foreign method in a utility class
public class DateUtils {
    public static boolean isWeekend(LocalDate date) {
        DayOfWeek day = date.getDayOfWeek();
        return day == DayOfWeek.SATURDAY || day == DayOfWeek.SUNDAY;
    }
}
```

### ❌ Cattivo esempio (Incomplete Library)

```java
// Every time we need to check if a date is a weekend, we inline the logic:
if (date.getDayOfWeek() == DayOfWeek.SATURDAY || date.getDayOfWeek() == DayOfWeek.SUNDAY) {
    // ...
}
// Logic is scattered, hard to maintain, and mixed with business logic.
```

### 20. Data Class

A class that has only fields and getters/setters but no behavior. It is a data holder that forces other classes to manipulate its data.

**Refactoring**: Encapsulate Field, Move Method (move behavior from client classes into the data class).

### ✅ Buon esempio (Data Class → Add Behavior)

```java
public class Money {
    private BigDecimal amount;
    private Currency currency;

    public Money add(Money other) {
        if (!this.currency.equals(other.currency)) {
            throw new IllegalArgumentException("Currency mismatch");
        }
        return new Money(this.amount.add(other.amount), this.currency);
    }

    public Money multiply(BigDecimal factor) {
        return new Money(amount.multiply(factor), currency);
    }
}
```

### ❌ Cattivo esempio (Data Class)

```java
public class Money {
    private BigDecimal amount;
    private Currency currency;
    // Only getters and setters — no behavior
    // Every client must implement addition, multiplication, formatting themselves
    public BigDecimal getAmount() { return amount; }
    public void setAmount(BigDecimal amount) { this.amount = amount; }
    public Currency getCurrency() { return currency; }
    public void setCurrency(Currency currency) { this.currency = currency; }
}
```

### 21. Refused Bequest

A subclass that does not want or need what its parent gives it. It inherits methods and fields it never uses.

**Refactoring**: Replace Inheritance with Delegation.

### ✅ Buon esempio (Refused Bequest → Replace Inheritance with Delegation)

```java
public interface Queue<T> {
    void push(T item);
    T pop();
    int size();
}

public class BoundedQueue<T> implements Queue<T> {
    private final List<T> delegate = new ArrayList<>();
    private final int capacity;

    public BoundedQueue(int capacity) {
        this.capacity = capacity;
    }

    public void push(T item) {
        if (delegate.size() >= capacity) {
            throw new IllegalStateException("Queue full");
        }
        delegate.add(item);
    }

    public T pop() {
        return delegate.remove(0);
    }

    public int size() {
        return delegate.size();
    }
}
```

### ❌ Cattivo esempio (Refused Bequest)

```java
public class MyList<T> extends ArrayList<T> {
    private final int capacity;

    @Override
    public void add(T item) {
        if (size() >= capacity) {
            throw new IllegalStateException("Full");
        }
        super.add(item);
    }

    // Refuses: addAll, add(int, T), listIterator, subList, etc.
    // Also inherits 20+ methods that don't make sense for a bounded collection.
}
```

### 22. Comments as Deodorant

Comments that are used to mask bad code. If you need a comment to explain what a block of code does, extract it into a method named after the intent.

**Refactoring**: Extract Method, Rename Method, Introduce Assertion.

### ✅ Buon esempio (Comments as Deodorant → Extract Method)

```java
// No comment needed — the method name expresses intent
public BigDecimal calculatePremiumMemberDiscount(BigDecimal total) {
    return total.multiply(new BigDecimal("0.90"));
}
```

### ❌ Cattivo esempio (Comments as Deodorant)

```java
// Apply 10% discount for premium members because management decided on 2024-Q3
// Actually it's 10% for all members but we only apply it when total > 100
// TODO: check this logic with accounting
public BigDecimal calc(BigDecimal t) {
    // t stands for total
    return t.multiply(new BigDecimal("0.9")); // 10% off
}
// The comment compensates for the poor method name, cryptic variable name,
// stale TODO, and confusing logic.
```

## Checklist

- [ ] I can name the specific smells present in the code I am reviewing.
- [ ] I have the correct refactoring technique identified for each smell.
- [ ] I verified that the smell is not a false positive (the code is genuinely problematic).
- [ ] I prioritized the most impactful smells (Duplicated Code, Long Method, Large Class).
- [ ] I have tests covering the smelly code before I refactor.
- [ ] I addressed the root cause, not just the superficial symptom.
- [ ] I did not introduce a different smell while fixing the original one.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[refactoring-definition|Refactoring Defined]] | foundation | Smells tell you where to apply refactoring |
| [[two-hats|Two Hats]] | practice | Wear the refactoring hat when fixing smells |
| [[self-testing-code|Self-Testing Code]] | prerequisite | Smell removal requires test coverage |
| [[rule-of-three|Rule of Three]] | rule | Smells like Duplicated Code trigger the rule |
| [[technical-debt|Technical Debt]] | consequence | Smells are evidence of technical debt |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler) | Ch. 3 | p. 73-92 | Full catalog of 22 code smells |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
