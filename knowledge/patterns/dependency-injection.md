---
dg-publish: true
graph-id: "dependency-injection"
category: "pattern"
tags: [pattern, clean-code, clean-architecture, domain-driven-design-(evans)]
created: 2026-06-29
---

# Dependency Injection

> **Categoria**: pattern
> **Priorità**: CRITICAL
> **ID Grafo**: `dependency-injection`

---

## Descrizione

Separa la costruzione di un sistema dal suo utilizzo. Le dipendenze devono essere iniettate, non create internamente. Si realizza attraverso Separation of Main (il main costruisce gli oggetti e li passa all'applicazione), Factory (quando il momento della creazione dipende dal runtime) e Dependency Injection (un container DI gestisce le dipendenze). La DI migliora la testabilità, riduce l'accoppiamento e abilita un disaccoppiamento flessibile.

## Quando usarlo

- Ogni volta che una classe dipende da un servizio o componente esterno
- Quando si scrivono unit test che richiedono mock o stub delle dipendenze
- In sistemi che devono supportare configurazioni multiple (dev, test, prod)
- Quando si applica il Principle of Inversion of Control
- In architetture a microservizi o modulari
- Quando un servizio può avere più implementazioni (strategia, decorator)

## Quando NON usarlo

- In classi che rappresentano semplici DTO o Value Object senza logica
- In script o utility monouso dove la complessità della DI non è giustificata
- Quando il numero di dipendenze è eccessivo — questo indica una violazione di SRP
- In contesti dove il container DI introduce overhead inaccettabile (sistemi embedded, real-time strict)
- Non usare Service Locator come alternativa — è un anti-pattern che nasconde le dipendenze

## Vantaggi

- Migliora la testabilità permettendo di sostituire dipendenze reali con mock
- Riduce l'accoppiamento tra classi (dipendenze da interfacce, non implementazioni)
- Abilita la configurazione esterna delle dipendenze (ambiente, profili)
- Promuove il Single Responsibility Principle (le classi non gestiscono la propria costruzione)
- Rende esplicite le dipendenze di una classe (visibili nel costruttore)
- Facilita il riutilizzo dei componenti in contesti diversi

## Svantaggi

- Aumento della complessità iniziale (container DI, configurazioni)
- Curva di apprendimento per sviluppatori non familiari con la DI
- Overhead di configurazione per progetti piccoli
- Può nascondere la complessità del grafo delle dipendenze
- Debug più complesso (stack trace lunghi, proxy generati)
- Rischio di configurazione eccessiva (XML, annotation) se non gestita bene

## Regole

1. Tutte le dipendenze di una classe devono essere dichiarate esplicitamente nel costruttore — mai create internamente con `new()`.
2. Dipendi da interfacce/astrazioni, non da classi concrete.
3. Il container DI deve essere configurato in un unico punto (Composition Root), preferibilmente nel `main`.
4. Non passare il container DI alle classi dell'applicazione (anti-pattern Service Locator).
5. Le dipendenze devono essere immutabili (`final`) dopo la costruzione.

## Best Practices

- Usa Constructor Injection come tecnica primaria (rende le dipendenze esplicite e immutabili)
- Riserva Setter Injection per dipendenze opzionali con valori di default
- Usa Method Injection per dipendenze che variano per chiamata
- Definisci interfacce sottili e coese per le dipendenze (Interface Segregation Principle)
- Organizza il Composition Root separato dall'applicazione (Separation of Main)
- Usa un container DI solo quando necessario — per progetti piccoli il wiring manuale è preferibile
- Evita l'iniezione di dipendenze che non servono realmente (YAGNI)
- Preferisci framework DI maturi e ben supportati (Spring, Guice, Dagger)

## Errori comuni

- Usare Service Locator o dipendenze statiche/globali invece di iniezione
- Creare dipendenze con `new()` all'interno di classi di business logic
- Iniettare il container DI stesso nelle classi dell'applicazione
- Avere troppe dipendenze in una classe (violazione SRP — refactorizzare)
- Usare setter injection per dipendenze obbligatorie (rende l'oggetto parzialmente costruito)
- Configurare la DI in troppi punti sparsi nell'applicazione
- Non differenziare tra profili di configurazione (dev, test, prod)

## Esempi

### ✅ Buon esempio

```java
// Definizione dell'interfaccia
public interface PaymentGateway {
    PaymentResult charge(Order order, PaymentDetails details);
}

// Implementazione concreta
public class StripePaymentGateway implements PaymentGateway {
    // ...
}

// Classe che riceve la dipendenza per iniezione
public class CheckoutService {
    
    private final PaymentGateway paymentGateway;
    private final InventoryService inventoryService;
    private final EmailService emailService;
    
    public CheckoutService(
            PaymentGateway paymentGateway,
            InventoryService inventoryService,
            EmailService emailService) {
        this.paymentGateway = paymentGateway;
        this.inventoryService = inventoryService;
        this.emailService = emailService;
    }
    
    public Receipt processOrder(Order order, PaymentDetails payment) {
        inventoryService.reserve(order);
        PaymentResult result = paymentGateway.charge(order, payment);
        emailService.sendConfirmation(order, result);
        return new Receipt(order, result);
    }
}

// Composition Root
public class Application {
    public static void main(String[] args) {
        PaymentGateway gateway = new StripePaymentGateway(
                new StripeApiClient(config.apiKey()));
        InventoryService inventory = new InventoryService(
                new InventoryRepository(database));
        EmailService email = new SmtpEmailService(
                new SmtpConfig(config.smtpHost(), config.smtpPort()));
        
        CheckoutService checkout = new CheckoutService(gateway, inventory, email);
        // Usa checkout...
    }
}
```

Le dipendenze sono esplicite nel costruttore, immutabili, e costruite nel Composition Root.

### ❌ Cattivo esempio

```java
public class CheckoutService {
    
    private PaymentGateway paymentGateway;
    private InventoryService inventoryService;
    
    public CheckoutService() {
        // Le dipendenze sono create internamente — accoppiamento rigido
        this.paymentGateway = new StripePaymentGateway(
                new StripeApiClient("sk_live_123"));
        this.inventoryService = new InventoryService(
                new InventoryRepository(new DatabaseConnection()));
    }
    
    public Receipt processOrder(Order order, PaymentDetails payment) {
        // ...
    }
}
```

Le dipendenze sono create internamente, impossibile testare con mock, accoppiamento rigido alle implementazioni concrete.

## Checklist

- [ ] Tutte le dipendenze sono dichiarate nel costruttore?
- [ ] Le dipendenze sono interfacce/astrazioni, non classi concrete?
- [ ] Le dipendenze sono immutabili (final)?
- [ ] Il Composition Root è in un unico punto separato dall'applicazione?
- [ ] Non ci sono chiamate a servizi statici o Service Locator?
- [ ] L'oggetto può essere costruito in modo valido solo con le dipendenze obbligatorie?
- [ ] I test possono iniettare mock facilmente?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[dependency-inversion-principle|Dependency Inversion Principle]] | IMPLEMENTS | dependency-injection inietta dipendenze come astrazioni, invertendo il flusso di controllo |
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | dependency-injection separa la configurazione delle dipendenze / logica applicativa / coordinamento transazionale |
| Separation of Main | prerequisite | Separare costruzione da uso |
| [[single-responsibility-principle|Single Responsibility Principle]] | correlato | Classi con troppe dipendenze violano SRP |
| Inversion of Control | prerequisite | Principio alla base della DI |
| Testabilità | beneficio | La DI migliora la testabilità |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 11 | p. 183-196 | Sistemi: Separation of Main, DI, Factory |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
