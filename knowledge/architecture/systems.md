---
dg-publish: true
graph-id: "systems"
category: "architecture"
tags: [architecture, clean-code, clean-architecture]
created: 2026-06-29
---

# Systems

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `systems`

---

## Descrizione

Principio architetturale fondamentale: separare il processo di costruzione di un sistema (startup, configurazione, wiring delle dipendenze) dal suo utilizzo (logica di business a runtime). L'architettura di un sistema deve essere test-driven, flessibile, e capace di ritardare le decisioni al "last responsible moment". Si realizza attraverso Separation of Main, factories, dependency injection, e l'uso giudizioso di standard e linguaggi domain-specific (DSL). Un sistema ben architettato permette di modificare le decisioni architetturali senza impattare la logica di business.

## Quando usarlo

- In ogni applicazione di media/larga scala — la separazione costruzione/uso è universale
- Quando si inizia un nuovo progetto: test-drive l'architettura con i primi use-case
- Quando l'applicazione richiede configurazioni diverse per ambienti (dev/staging/prod)
- Quando componenti devono essere scambiati (implementazioni diverse per interfacce)
- Quando si introducono nuove tecnologie (database, message broker, cache) senza voler riscrivere la logica di business
- Quando il sistema cresce e più team contribuiscono a parti diverse

## Quando NON usarlo

- Script monouso o prototipi usa-e-getta — l'overhead della separazione non è giustificato
- Sistemi embedded o con risorse estremamente limitate (DI ha overhead)
- Applicazioni con un singolo deployment e nessuna variazione di configurazione
- Quando si segue YAGNI: non introdurre factory e DI se il sistema ha 5 classi e non crescerà
- In contesti dove l'inversion of control crea più complessità della dipendenza diretta (codice legacy stretto, framework invasivi)

## Vantaggi

- Disaccoppiamento completo: la logica di business non sa come vengono costruite le sue dipendenze
- Testabilità: ogni oggetto può essere istanziato con mock/stub senza configurazioni complesse
- Flessibilità: cambiare implementazione di un servizio non richiede modifiche al codice cliente
- Deferimento delle decisioni: non bisogna scegliere database o framework all'inizio; si può posticipare
- Chiarezza: il "main" diventa il punto di wiring dell'intera applicazione, visibile e modificabile

## Svantaggi

- Aumento della complessità iniziale: factory, container DI, interfacce aggiuntive
- Overhead di configurazione: wiring XML/annotation-based, container lifecycle
- Difficoltà di debugging: stack trace più lunghi con proxy DI, inversion of control
- Rischio di "magic" se il container DI è troppo invasivo (wiring implicito, autowiring eccessivo)
- Performance: reflection e proxy introducono overhead (minimo, ma misurabile in contesti estremi)

## Regole

1. Separare il processo di costruzione dall'uso — mai mescolare logica di startup con logica di business
2. Usare il pattern Separation of Main: il main costruisce il sistema, poi cede il controllo all'applicazione
3. Iniettare le dipendenze dall'esterno — gli oggetti non devono creare le proprie dipendenze
4. Ritardare le decisioni architetturali al "last responsible moment" — non sovra-ingegnerizzare in anticipo
5. Test-drive l'architettura: se non si può testare facilmente, l'architettura è sbagliata

## Best Practices

- Usare un vero container DI (Spring/Guice/Arquillian per Java) per applicazioni enterprise
- Preferire constructor injection rispetto a field injection — rende le dipendenze esplicite e immutabili
- Usare Abstract Factory quando la creazione richiede logica condizionale o parametri runtime
- Definire interfacce per i servizi, ma non per ogni singola classe — evitare interface explosion
- **Non usare un singleton "manuale"** per servizi — lasciare che il container DI gestisca il lifecycle
- Mantenere il wiring delle dipendenze centralizzato in un unico punto (o pochi punti modulari)

## Errori comuni

- Usare `new` direttamente dentro classi di business per dipendenze (viola la separazione costruzione/uso)
- Singleton pattern implementato male come variabile statica pubblica
- Service Locator pattern come sostituto di DI (dipendenze nascoste, testabilità ridotta)
- Framework DI che diventa un "king" del sistema (scope troppo ampio, configurazioni tentacolari)
- Sovra-ingegnerizzare: factory per ogni classe, interfacce per ogni oggetto, anche dove non serve
- Eager initialization di risorse costose che potrebbero non essere mai usate

## Esempi

### ✅ Buon esempio

```java
// DOMINIO — pura logica di business, nessuna dipendenza sulla costruzione
public interface PaymentProcessor {
    boolean processPayment(Invoice invoice);
}

public class BillingService {
    private final PaymentProcessor paymentProcessor;
    private final InvoiceRepository invoiceRepository;

    public BillingService(PaymentProcessor paymentProcessor, InvoiceRepository invoiceRepository) {
        this.paymentProcessor = paymentProcessor;
        this.invoiceRepository = invoiceRepository;
    }

    public void bill(Account account) {
        Invoice invoice = invoiceRepository.findForAccount(account);
        boolean success = paymentProcessor.processPayment(invoice);
        if (!success) {
            throw new BillingException("Payment failed for account: " + account.getId());
        }
    }
}

// MAIN — separazione della costruzione
public class Application {
    public static void main(String[] args) {
        // Wiring delle dipendenze
        PaymentProcessor processor = new StripePaymentProcessor(
            Config.get("stripe.api.key"),
            Config.get("stripe.retry.count")
        );
        InvoiceRepository repository = new InvoiceRepository(
            Database.getConnection(Config.get("db.url"))
        );
        BillingService billingService = new BillingService(processor, repository);

        // Uso
        Application app = new Application(billingService);
        app.start();
    }
}
```

Spiegazione: `BillingService` riceve le sue dipendenze tramite costruttore (constructor injection) e non sa come vengono create. Il `main` si occupa della costruzione. Se si volesse cambiare `StripePaymentProcessor` con `PaypalPaymentProcessor`, si cambia solo il `main`. `BillingService` è immediatamente testabile con mock.

### ❌ Cattivo esempio

```java
public class BillingService {
    private PaymentProcessor paymentProcessor;
    private InvoiceRepository invoiceRepository;

    public BillingService() {
        // Costruzione mescolata con business logic
        this.paymentProcessor = new StripePaymentProcessor(
            Properties.getProperty("stripe.api.key")
        );
        this.invoiceRepository = new InvoiceRepository(
            Database.connect(Properties.getProperty("db.url"))
        );
    }

    public void bill(Account account) {
        Invoice invoice = invoiceRepository.findForAccount(account);
        boolean success = paymentProcessor.processPayment(invoice);
        if (!success) {
            throw new BillingException("Payment failed for account: " + account.getId());
        }
    }
}

// Uso del "main"
public class Main {
    public static void main(String[] args) {
        new BillingService().bill(new Account()); // Costruzione invisibile
    }
}
```

Spiegazione: `BillingService` crea le proprie dipendenze nel costruttore, mescolando costruzione e uso. Non può essere testato senza caricare il file di properties e connettersi al database reale. Cambiare implementazione di `PaymentProcessor` richiede modifiche al codice di `BillingService`. Il `main` non rivela come è strutturato il sistema.

## Checklist

- [ ] La logica di business NON contiene `new` per dipendenze di servizio?
- [ ] Le dipendenze sono iniettate (costruttore) invece di essere create internamente?
- [ ] Esiste una chiara separazione tra codice di "costruzione" e codice di "uso"?
- [ ] Il main/config si occupa del wiring, le classi di business della logica?
- [ ] Ogni classe di servizio è testabile con mock/stub senza configurazioni speciali?
- [ ] Le decisioni architetturali (database, framework, provider) possono essere cambiate senza impattare il dominio?
- [ ] Non ci sono Singleton "manuali" (static getInstance()) per servizi?
- [ ] Le risorse costose sono inizializzate lazy o al momento appropriato?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[extract-class|Extract Class]] | implementa | A livello di classe, lo stesso principio di separazione delle responsabilità |
| [[tdd|TDD]] | complementare | Test-drive l'architettura — TDD guida la separazione delle responsabilità |
| [[code-smells|Code Smells]] | correlato | G1: Multiple languages, G31: Hidden temporal couplings — smell che una buona architettura evita |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 11 (Systems) | p. 147-166 | Separation of Main, DI, Factories, Standards, DSL, Test-drive architecture |
| Clean Code | 10 (Classes) | p. 135-146 | SRP e organizzazione classi (base per la separazione) |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
