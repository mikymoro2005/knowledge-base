---
dg-publish: true
graph-id: "core-domain"
category: "architecture"
tags: [architecture, domain-driven-design]
created: 2026-06-29
---

# Core Domain

> **Categoria**: architecture
> **Priorità**: CRITICAL
> **ID Grafo**: `core-domain`

---

## Descrizione

Il Core Domain è la parte del modello di dominio che è unica, di valore e differenziante per il business. È ciò che rende l'azienda competitiva e che giustifica l'investimento in un software su misura. Il Core Domain merita la massima priorità nello sviluppo, i migliori sviluppatori e gli investimenti più significativi in qualità del design. Non è un dominio generico — se può essere comprato o preso in prestito, non è Core Domain. Il Core Domain viene identificato attraverso un processo di **distillazione**, che separa ciò che è strategicamente importante da ciò che è solo di supporto. Evans paragona il Core Domain al cuore del sistema: tutto il resto esiste per supportarlo.

## Quando usarlo

- In qualsiasi progetto DDD strategico per allocare correttamente le risorse
- Quando si decide dove investire in design di alta qualità (modellazione raffinata, testing approfondito)
- Quando si prendono decisioni di make vs. buy per componenti software
- Durante la pianificazione strategica di prodotto a lungo termine
- Quando si valuta l'outsourcing di parti del sistema
- Per guidare le priorità di refactoring e manutenzione

## Quando NON usarlo

- Quando non esiste un vero differenziatore competitivo nel software (es. applicazioni CRUD commodity)
- In progetti dove tutto è considerato "core" (senza priorità reali)
- Quando la distinzione core/generic viene usata come scusa per scrivere codice scadente nei generic subdomains

## Vantaggi

- **Allocazione ottimale delle risorse**: concentra i migliori talenti dove contano di più
- **Differenziazione competitiva**: protegge e coltiva ciò che rende unico il business
- **Qualità mirata**: permette di investire in design sofisticato solo dove produce il massimo ritorno
- **Chiarezza strategica**: tutta l'organizzazione capisce qual è la priorità numero uno
- **Guida alle decisioni**: ogni scelta architetturale può essere valutata in base al suo impatto sul Core Domain
- **Protezione dagli sprechi**: evita di sovraingegnerizzare parti non differenzianti del sistema

## Svantaggi

- **Difficoltà di identificazione**: richiede comprensione profonda del business e visione strategica
- **Rischio politico**: dichiarare qualcosa "non core" può essere percepito come sminuire il lavoro di un team
- **Evoluzione nel tempo**: ciò che è core oggi potrebbe diventare commodity domani (e viceversa)
- **Tentazione di espansione**: tendenza a includere troppo nel Core Domain ("tutto è importante")
- **Sottovalutazione dei generic subdomain**: se mal gestita, porta a codebase di bassa qualità nelle aree di supporto

## Regole

1. Il Core Domain deve essere identificato attivamente e dichiarato esplicitamente (Domain Vision Statement)
2. Il Core Domain merita gli sviluppatori più talentuosi, il design più raffinato e gli investimenti maggiori
3. Se può essere comprato o preso in prestito, non è Core Domain
4. Il Core Domain rappresenta ciò che rende il business unico e competitivo
5. La distinzione core/generic deve essere rivalutata periodicamente (competitor dynamics, cambi di business)
6. I generic subdomain devono essere sviluppati con qualità adeguata ma senza sovraingegnerizzazione
7. Il design del Core Domain dovrebbe essere la parte più pura e ricca del modello di dominio

## Best Practices

- Organizzare workshop con domain expert e stakeholder per identificare il Core Domain
- Usare la Domain Vision Statement per documentare e comunicare il Core Domain
- Investire in tecniche avanzate (Event Storming, Model Exploration Whirlpool) per raffinare il Core Domain
- Proteggere il Core Domain dalle contaminazioni dei generic subdomain con Anticorruption Layer
- Considerare l'estrazione di generic subdomain in servizi separati o librerie
- Misurare la copertura di test del Core Domain in modo più stringente
- Assegnare le task più complesse del Core Domain agli sviluppatori più esperti (pair programming, mob programming)

## Errori comuni

- Dichiarare tutto "Core Domain" per evitare conflitti politici, rendendo la distinzione inutile
- Investire poco nel Core Domain per dedicarsi a tecnologie più "interessanti" nei generic subdomain
- Outsourciare il Core Domain per risparmiare, perdendo il vantaggio competitivo
- Sovraingegnerizzare generic subdomain con pattern DDD complessi inutilmente
- Non rivalutare periodicamente la definizione di Core Domain (il business cambia)
- Separare il team del Core Domain troppo presto, perdendo il flusso di conoscenza condivisa

## Esempi

### ✅ Buon esempio

```java
// CORE DOMAIN: Sistema di tariffazione dinamica di un hotel
// Questo è ciò che rende l'hotel competitivo — algoritmo proprietario di pricing

package com.hotel.pricing.domain.model;

import java.math.BigDecimal;
import java.time.LocalDate;

// Value Object che cattura la logica di pricing differenziante
public class TariffaDinamica {
    private final BigDecimal prezzoBase;
    private final BigDecimal fattoreOccupazione;
    private final BigDecimal fattoreStagionale;
    private final BigDecimal fattoreEventi;

    public TariffaDinamica(BigDecimal prezzoBase,
                           BigDecimal fattoreOccupazione,
                           BigDecimal fattoreStagionale,
                           BigDecimal fattoreEventi) {
        this.prezzoBase = prezzoBase;
        this.fattoreOccupazione = fattoreOccupazione;
        this.fattoreStagionale = fattoreStagionale;
        this.fattoreEventi = fattoreEventi;
    }

    // Algoritmo proprietario — Core Domain puro
    public BigDecimal calcolaPrezzo(LocalDate data, int occupazioneCorrente) {
        return prezzoBase
            .multiply(BigDecimal.ONE.add(fattoreOccupazione
                .multiply(BigDecimal.valueOf(occupazioneCorrente / 100.0))))
            .multiply(BigDecimal.ONE.add(fattoreStagionale))
            .multiply(BigDecimal.ONE.add(fattoreEventi));
    }
}

// Aggregate Root — Core Domain
public class PoliticaPrezzi {
    private final PoliticaPrezziId id;
    private final CameraType tipoCamera;
    private final TariffaDinamica tariffaBase;
    private final List<Supplemento> supplementi;

    public PoliticaPrezzi(CameraType tipoCamera, TariffaDinamica tariffaBase) {
        this.id = new PoliticaPrezziId(UUID.randomUUID());
        this.tipoCamera = tipoCamera;
        this.tariffaBase = tariffaBase;
        this.supplementi = new ArrayList<>();
    }

    public PrezzoCalcolato calcolaPrezzoCamera(LocalDate data,
                                                int occupazioneCorrente) {
        BigDecimal prezzoDinamico = tariffaBase.calcolaPrezzo(data, occupazioneCorrente);
        BigDecimal totaleSupplementi = supplementi.stream()
            .map(s -> s.calcolaSupplemento(prezzoDinamico))
            .reduce(BigDecimal.ZERO, BigDecimal::add);
        return new PrezzoCalcolato(prezzoDinamico, totaleSupplementi);
    }
}

// GENERIC SUBDOMAIN (trattato diversamente): Notifiche email
package com.hotel.notification.gateway;

// Implementazione semplice — potrebbe essere outsourciata o sostituita
public class EmailGateway {
    public void inviaConfermaPrenotazione(String email, String dettagli) {
        // Implementazione standard, nessuna logica di dominio complessa
        // Non contiene intelligenza competitiva — solo supporto
    }
}
```

*Spiegazione: L'algoritmo di tariffazione dinamica (Core Domain) è modellato con ricchezza di design DDD (Value Object, Aggregate, logica di dominio esplicita). Le notifiche email (Generic Subdomain) hanno un design semplice e potrebbero essere sostituite senza impatto sulla differenziazione competitiva. Le risorse migliori vanno al Core Domain.*

### ❌ Cattivo esempio

```java
// ERRORE: Core Domain non identificato — tutto è trattato allo stesso modo
package com.hotel.core;

@Service
public class GestioneHotelService {
    // Algoritmo di pricing proprietario — dovrebbe essere Core Domain
    public BigDecimal calcolaPrezzo(BigDecimal base, int occupazione) {
        if (occupazione > 80) {
            return base.multiply(BigDecimal.valueOf(1.3));
        }
        return base;
    }

    // Invio email — dovrebbe essere generic subdomain
    public void inviaEmail(String a, String testo) {
        // Stesso livello di testing, stesso team, stessa priorità
        // del Core Domain
    }

    // Backup database — generic subdomain
    public void eseguiBackup() {
        // Trattato con la stessa priorità del pricing
    }

    // Reportistica — generic subdomain
    public void generaReport() {
        // Stessa attenzione e risorse del pricing
    }

    // TUTTO è mescolato, tutto ha la STESSA priorità
    // Non c'è distinzione tra core e generic
    // Le risorse sono distribuite uniformemente
}
```

*Spiegazione: Assenza di distinzione tra Core Domain e Generic Subdomain. L'algoritmo di pricing proprietario (differenziante) è trattato con la stessa priorità di backup e notifiche email (commodity). Le risorse migliori non sono concentrate dove creano valore differenziante.*

## Checklist

- [ ] Il Core Domain è identificato e documentato esplicitamente (Domain Vision Statement)
- [ ] Il team comprende cosa rende il business unico e competitivo
- [ ] Le risorse migliori sono allocate al Core Domain
- [ ] I generic subdomain sono identificati e trattati con priorità appropriata
- [ ] Il design del Core Domain è più ricco e raffinato rispetto ai generic subdomain
- [ ] Il Core Domain è protetto dalle contaminazioni esterne (ACL, interfacce chiare)
- [ ] Esiste un processo per rivalutare periodicamente la definizione di Core Domain
- [ ] Le decisioni make vs. buy considerano esplicitamente se il componente è core o generic

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[generic-subdomain|Generic Subdomain]] | complementare | Le aree non differenzianti che supportano il Core Domain |
| [[domain-vision-statement|Domain Vision Statement]] | dipende da | Documenta il Core Domain e la sua value proposition |
| [[bounded-context|Bounded Context]] | relazionato | Il Core Domain può risiedere in uno o più Bounded Context |
| [[generic-subdomain|Subdomain]] | relazionato | Il Core Domain è un tipo di subdomain (core, supporting, generic) |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans) | 15 | 377-382 | Definizione e identificazione del Core Domain |
| Domain-Driven Design (Evans) | 15 | 380-381 | La distillazione come processo per trovare il Core Domain |
| Domain-Driven Design (Evans) | 15 | 390-392 | Priorità e allocazione delle risorse |
| Domain-Driven Design (Evans) | 15 | 392-393 | Generic Subdomain come complemento al Core Domain |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
