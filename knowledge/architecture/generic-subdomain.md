---
dg-publish: true
graph-id: "generic-subdomain"
category: "architecture"
tags: [architecture, domain-driven-design]
created: 2026-06-29
---

# Generic Subdomain

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `generic-subdomain`

---

## Descrizione

Il Generic Subdomain è una parte del sistema che fornisce capacità periferiche di supporto al Core Domain, ma non è distintiva per il business — ogni azienda del settore ha bisogno di queste funzionalità. Esempi tipici includono autenticazione, notifiche email, logging, elaborazione pagamenti (anche se parte della logica di pagamento può essere Core Domain), gestione documentale, e reporting standard. Poiché non sono differenzianti, i Generic Subdomain possono essere acquistati come prodotti off-the-shelf, outsourciati, o sviluppati con design più semplice. La capacità di distinguere tra Core Domain e Generic Subdomain è cruciale per allocare correttamente le risorse: non sprecare talento e design raffinato dove non serve.

## Quando usarlo

- Quando si identificano capacità che ogni competitor nel settore ha (es. login, notifiche)
- Quando si valuta l'acquisto di un prodotto commerciale vs. sviluppo interno
- Quando si decide di outsourciare parti del sistema
- Durante la pianificazione strategica per allocare correttamente risorse e talenti
- Quando si vuole evitare di sovraingegnerizzare componenti che non danno vantaggio competitivo

## Quando NON usarlo

- Quando una capacità apparentemente "generica" in realtà ha elementi differenzianti per il business specifico
- Quando la soluzione off-the-shelf creerebbe più problemi di integrazione che benefici
- Quando non c'è una chiara distinzione tra core e generic (alcune funzionalità sono zone grigie)
- Quando si usa "è generico" come scusa per scrivere codice di bassa qualità in parti importanti del sistema

## Vantaggi

- **Efficienza economica**: evita di sviluppare internamente ciò che può essere comprato
- **Focalizzazione**: permette di concentrare risorse e talento sul Core Domain
- **Velocità di sviluppo**: i componenti generici possono essere integrati rapidamente (prodotti esistenti)
- **Manutenzione ridotta**: i prodotti off-the-shelf hanno aggiornamenti gestiti dal fornitore
- **Specializzazione**: i fornitori specializzati spesso fanno meglio dei team interni su funzionalità commodity

## Svantaggi

- **Dipendenze esterne**: il fornitore può cambiare prezzi, terminare il prodotto, o non allinearsi con le esigenze
- **Costi di integrazione**: l'integrazione di prodotti esterni richiede comunque investimento
- **Personalizzazione limitata**: i prodotti standard potrebbero non supportare casi d'uso specifici
- **Rischio di lock-in**: passare da un fornitore all'altro può essere costoso e complesso
- **Qualità variabile**: non tutti i prodotti off-the-shelf hanno la qualità desiderata

## Regole

1. Un Generic Subdomain non è distintivo — se fosse rimosso, l'azienda opererebbe comunque (ma meno efficientemente)
2. Il design di un Generic Subdomain dovrebbe essere semplice e pragmatico, non ricco di pattern DDD
3. Se può essere comprato, valutare sempre l'acquisto prima dello sviluppo interno
4. L'integrazione di un Generic Subdomain deve essere protetta da un'interfaccia che permetta la sostituzione
5. La distinzione tra generic e core deve essere rivalutata periodicamente
6. Generic Subdomain non significa "codice scadente" — deve comunque essere funzionante e manutenibile
7. Quando si sviluppa internamente un Generic Subdomain, usare soluzioni semplici e ben conosciute

## Best Practices

- Valutare almeno 3 soluzioni commerciali prima di decidere di sviluppare internamente un Generic Subdomain
- Definire interfacce astratte (porte) per tutti i Generic Subdomain, indipendentemente dall'implementazione
- Usare pattern come Hexagonal Architecture per rendere sostituibili le implementazioni dei generic subdomain
- Mantenere la logica di business del Core Domain separata da quella dei Generic Subdomain
- Limitare l'uso di pattern DDD complessi (Event Sourcing, CQRS) nei Generic Subdomain
- Monitorare i costi di licenza e integrazione: a volte sviluppare internamente è più economico

## Errori comuni

- Trattare un Generic Subdomain come Core Domain e investire in design eccessivamente complesso
- Spacciare un Core Domain per Generic Subdomain per tagliare i costi (outsourcing del differenziante)
- Sviluppare internamente un Generic Subdomain quando esiste un prodotto off-the-shelf adeguato
- Acquistare un prodotto senza considerare i costi di integrazione e personalizzazione
- Non proteggere l'integrazione con interfacce astratte, creando lock-in col fornitore
- Ignorare la qualità del Generic Subdomain solo perché "non è core" (può comunque causare problemi gravi)

## Esempi

### ✅ Buon esempio

```java
// GENERIC SUBDOMAIN: Autenticazione e gestione utenti
// Ogni azienda ha bisogno di login — non è differenziante per un hotel

// Porta (interfaccia) che permette di cambiare implementazione senza impatto
package com.hotel.iam.port;

public interface AutenticazionePort {
    Utente autentica(Credenziali credenziali);
    boolean verificaPermesso(Utente utente, Permesso permesso);
}

// Implementazione che wrappa un provider esterno (es. Auth0, Keycloak)
package com.hotel.iam.adapter;

public class Auth0Adapter implements AutenticazionePort {
    private final Auth0Client client;

    public Auth0Adapter(Auth0Client client) {
        this.client = client;
    }

    @Override
    public Utente autentica(Credenziali credenziali) {
        // Delega al servizio esterno — nessuna logica di dominio complessa
        Auth0Response response = client.login(credenziali.username(), credenziali.password());
        return new Utente(response.getUserId(), response.getEmail(), response.getRoles());
    }

    @Override
    public boolean verificaPermesso(Utente utente, Permesso permesso) {
        return client.hasPermission(utente.id(), permesso.codice());
    }
}

// GENERIC SUBDOMAIN: Notifiche email
package com.hotel.notification.port;

public interface NotificaPort {
    void inviaEmail(String a, String oggetto, String corpo);
}

package com.hotel.notification.adapter;

// Implementazione semplice con un fornitore esterno
public class SendGridAdapter implements NotificaPort {
    @Override
    public void inviaEmail(String a, String oggetto, String corpo) {
        // Chiamata API a SendGrid — design semplice, nessuna logica complessa
    }
}
```

*Spiegazione: Autenticazione e notifiche email sono implementate come Generic Subdomain: interfacce astratte (porte) wrappano fornitori esterni. Il design è semplice e pragmatico. L'interfaccia permette di cambiare fornitore senza impatto sul Core Domain.*

### ❌ Cattivo esempio

```java
// ERRORE: Generic Subdomain sovraingegnerizzato con pattern DDD complessi
// La gestione delle notifiche email NON è un differenziatore competitivo!

package com.hotel.notification.domain;

// Entity con Event Sourcing per... notifiche email?
public class NotificaEmail implements AggregateRoot {
    private NotificaEmailId id;
    private List<DomainEvent> eventi; // Event Sourcing per notifiche email!

    public NotificaEmail(Destinatario destinatario, Oggetto oggetto, Corpo corpo) {
        this.id = new NotificaEmailId(UUID.randomUUID());
        this.eventi = new ArrayList<>();
        addDomainEvent(new NotificaEmailInviataEvent(this.id));
    }

    // Value Object per l'oggetto dell'email?!
    public record Oggetto(String valore) {
        public Oggetto {
            if (valore == null || valore.isBlank()) {
                throw new DominioException("L'oggetto non può essere vuoto");
            }
            if (valore.length() > 200) {
                throw new DominioException("L'oggetto non può superare 200 caratteri");
            }
        }
    }
}

// Il team ha speso 3 settimane su questo, quando bastava una libreria standard
// Nel frattempo, il vero Core Domain (tariffazione dinamica) ha ricevuto meno attenzione
```

*Spiegazione: Un Generic Subdomain (notifiche email) è stato sovraingegnerizzato con pattern DDD complessi (Event Sourcing, Aggregate Root, Value Object con logica di validazione elaborata). Le risorse spese qui avrebbero dovuto essere investite nel Core Domain. Bastava un adapter che wrappasse SendGrid o SES.*

## Checklist

- [ ] Il Generic Subdomain è stato identificato e distinto dal Core Domain
- [ ] Sono state valutate alternative commerciali prima di decidere lo sviluppo
- [ ] Le interfacce (porte) permettono di cambiare implementazione
- [ ] Il design è semplice e pragmatico (nessuna sovraingegnerizzazione)
- [ ] L'integrazione con il Core Domain è protetta (ACL o interfacce chiare)
- [ ] Se esternalizzato, i costi di licenza e integrazione sono noti e accettabili
- [ ] Non ci sono dipendenze implicite dal fornitore esterno nel codice del Core Domain
- [ ] La decisione di develop vs. buy è documentata con le motivazioni

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[core-domain|Core Domain]] | complementare | Il Generic Subdomain è l'opposto del Core Domain — ciò che non è differenziante |
| [[domain-vision-statement|Domain Vision Statement]] | dipende da | Aiuta a distinguere tra Core Domain e Generic Subdomain |
| [[bounded-context|Bounded Context]] | relazionato | Generic Subdomain può essere un Bounded Context separato |
| [[hexagonal-architecture|Hexagonal Architecture]] | relazionato | Le porte e adapter sono ideali per Generic Subdomain |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans) | 15 | 392-393 | Definizione di Generic Subdomain |
| Domain-Driven Design (Evans) | 15 | 393-395 | Strategie per Generic Subdomain: acquisto, outsourcing, design semplice |
| Domain-Driven Design (Evans) | 15 | 390-392 | Distinzione tra Core Domain e Generic Subdomain per allocazione risorse |
| Domain-Driven Design (Evans) | 15 | 377-382 | Il processo di distillazione per identificare core e generic |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
