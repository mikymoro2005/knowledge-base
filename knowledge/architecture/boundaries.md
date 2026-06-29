---
dg-publish: true
graph-id: "boundaries"
category: "architecture"
tags: [architecture, clean-code, clean-architecture]
created: 2026-06-29
---

# Boundaries

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `boundaries`

---

## Descrizione

Quando si usa codice di terze parti, bisogna incapsularlo dietro confini puliti. Non lasciare che i tipi di terze parti si propaghino attraverso il sistema. Usa learning test per comprendere le API di terze parti. Applica l'Adapter Pattern per avvolgere il codice di terze parti in una propria interfaccia. Quando il codice non esiste ancora, definisci la tua interfaccia e implementa un adapter in seguito.

## Quando usarlo

- Quando si integra una libreria esterna (framework, SDK, API client)
- Quando si lavora con API di terze parti che possono cambiare (instabili, in beta)
- Quando il codice di terze parti non esiste ancora (definire interfacce prima)
- Quando si vuole proteggere il dominio da dipendenze esterne (es. JPA, Jackson)
- Quando si usa codice con API complex o non intuitiva
- In architetture hexagon/onion/clean — per isolare il dominio dagli adapter

## Quando NON usarlo

- Per librerie stdlib ampiamente stabili che non cambiano interfaccia (es. `java.time`, `java.util`)
- In script o prototipi monouso dove l'astrazione aggiunge complessità non necessaria
- Quando il costo di wrapping supera il beneficio per librerie molto semplici
- Non creare un boundary per ogni singola classe di terze parti — grouping per concetto
- Quando il team ha controllo completo sulla libreria e non ci si aspetta cambi di API

## Vantaggi

- Isola il dominio dal cambiamento di librerie esterne (cambia solo l'adapter)
- Riduce l'accoppiamento: il codice dipende da interfacce proprie, non da API esterne
- Migliora la testabilità: le interfacce possono essere mockate facilmente
- Learning test: capire l'API di terze parti in un ambiente controllato
- Controllo completo sull'interfaccia: si può modellare secondo le esigenze del dominio
- Facilità di migrazione: quando una libreria cambia o viene sostituita, si modifica solo l'adapter

## Svantaggi

- Aumento del codice: ogni boundary richiede interfacce e adapter
- Overhead di manutenzione: gli adapter devono essere aggiornati con le API di terze parti
- Complessità: più livelli di astrazione possono rendere il flusso meno diretto
- Learning curve: i nuovi sviluppatori devono imparare sia le interfacce astratte che gli adapter
- Rischio di over-engineering per librerie che non cambieranno mai

## Regole

1. Il codice di dominio non deve mai importare direttamente tipi di librerie esterne — usa solo interfacce definite nel dominio.
2. Ogni boundary deve avere un adapter dedicato che traduce tra la API esterna e l'interfaccia di dominio.
3. I learning test devono essere scritti prima di integrare una libreria nel codice di produzione.
4. Le interfacce di dominio devono essere definite secondo le esigenze del dominio, non modellate sull'API esterna.
5. Non esporre eccezioni di librerie esterne oltre il boundary — convertile in eccezioni di dominio.

## Best Practices

- Scrivi learning test come unit test indipendenti per verificare il comportamento dell'API di terze parti
- Definisci interfacce "what you want" (dominio) non "what they give you" (vendor)
- Usa Adapter Pattern e/o Facade Pattern per avvolgere codice di terze parti
- Per librerie con API molto estese, usa un anti-corruption layer per isolare il dominio
- Tieni l'adapter in un package/modulo separato (es. `infrastructure.client`, `adapters.outbound`)
- Versiona le interfacce di dominio separatamente dalle implementazioni

## Errori comuni

- Lasciare che i tipi di librerie esterne (es. `HttpResponse`, `JsonNode`) si propaghino in tutta l'applicazione
- Dipendere direttamente da API di terze parti senza interfaccia intermedia
- Modellare le interfacce di dominio sull'API esterna invece che sul dominio
- Non avere learning test e scoprire cambiamenti di API solo in produzione
- Wrapping eccessivo: creare un boundary per ogni singola classe della libreria
- Non testare gli adapter (manca la verifica dell'integrazione)
- Esporre eccezioni di terze parti oltre il boundary

## Esempi

### ✅ Buon esempio

```java
// Interfaccia definita dal dominio — modellata sulle esigenze applicative
public interface InvoiceSender {
    InvoiceSendResult send(Invoice invoice) throws InvoiceSendException;
}

// Adapter per un servizio esterno specifico
public class SendGridInvoiceSender implements InvoiceSender {
    
    private final SendGridClient sendGridClient;
    
    public SendGridInvoiceSender(SendGridClient sendGridClient) {
        this.sendGridClient = sendGridClient;
    }
    
    @Override
    public InvoiceSendResult send(Invoice invoice) throws InvoiceSendException {
        try {
            Email email = new Email();
            email.setFrom("billing@example.com");
            email.setTo(invoice.getCustomerEmail());
            email.setSubject("Invoice #" + invoice.getId());
            email.setBody(formatInvoiceHtml(invoice));
            
            SendGridResponse response = sendGridClient.send(email);
            return new InvoiceSendResult(response.getMessageId());
            
        } catch (SendGridApiException e) {
            throw new InvoiceSendException("Failed to send invoice via SendGrid", e);
        }
    }
    
    private String formatInvoiceHtml(Invoice invoice) {
        // ...
    }
}

// Uso — il dominio dipende solo dall'interfaccia, non da SendGrid
public class InvoiceService {
    
    private final InvoiceSender invoiceSender;
    
    public InvoiceService(InvoiceSender invoiceSender) {
        this.invoiceSender = invoiceSender;
    }
    
    public Invoice processInvoice(Order order) {
        Invoice invoice = new Invoice(order);
        InvoiceSendResult result = invoiceSender.send(invoice);
        invoice.markSent(result);
        return invoice;
    }
}
```

Il dominio dipende solo dall'interfaccia `InvoiceSender`. L'implementazione `SendGridInvoiceSender` incapsula tutta la logica di integrazione. Cambiare fornitore richiede solo un nuovo adapter.

### ❌ Cattivo esempio

```java
// Il dominio dipende direttamente da SendGrid — accoppiamento rigido
public class InvoiceService {
    
    private final SendGridClient sendGridClient;
    
    public InvoiceService(SendGridClient sendGridClient) {
        this.sendGridClient = sendGridClient;
    }
    
    public void processInvoice(Order order) {
        // Logica di business mescolata con dettagli di integrazione
        Invoice invoice = new Invoice(order);
        
        Email email = new Email();  // Tipo SendGrid nel dominio!
        email.setFrom("billing@example.com");
        email.setTo(order.getCustomerEmail());
        email.setSubject("Invoice #" + invoice.getId());
        email.setBody(buildHtml(invoice));
        
        try {
            SendGridResponse response = sendGridClient.send(email);  // Dipendenza diretta!
            invoice.markSent(new InvoiceSendResult(response.getMessageId()));
        } catch (SendGridApiException e) {  // Eccezione esterna nel dominio!
            throw new RuntimeException("SendGrid failed", e);
        }
    }
}
```

Il dominio dipende direttamente da tipi SendGrid (`Email`, `SendGridClient`, `SendGridResponse`, `SendGridApiException`). Cambiare fornitore significa riscrivere tutto.

## Checklist

- [ ] Il dominio importa tipi di librerie esterne? Se sì, introdurre un'interfaccia/boundary.
- [ ] Esiste un adapter per ogni servizio esterno?
- [ ] Le eccezioni esterne sono convertite in eccezioni di dominio?
- [ ] I learning test sono scritti per ogni API di terze parti?
- [ ] Le interfacce di dominio sono modellate sulle esigenze del dominio, non sull'API esterna?
- [ ] L'adapter è in un package/modulo separato dal dominio?
- [ ] Se la libreria cambiasse, quanti file dovrebbero essere modificati? Solo l'adapter?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[adapter|Adapter Pattern]] | implementazione | Pattern per tradurre tra interfacce |
| [[anti-corruption-layer|Anti-Corruption Layer]] | correlato | Layer per isolare il dominio da contesti esterni |
| [[hexagonal-architecture|Hexagonal Architecture]] | correlato | Architettura che usa boundaries come concetto centrale |
| [[learning-test|Learning Test]] | correlato | Test per capire API di terze parti |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 8 | p. 141-148 | Boundaries: terze parti, adapter, learning test |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
