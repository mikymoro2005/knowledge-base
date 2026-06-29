---
---

# Domain Vision Statement

> **Categoria**: architecture
> **Priorità**: MEDIUM
> **ID Grafo**: `domain-vision-statement`

---

## Descrizione

Il Domain Vision Statement è un documento breve (idealmente una pagina) che descrive il Core Domain del sistema e il suo valore per il business. Deve rispondere a due domande fondamentali: "Di cosa parla questo software?" e "Cosa lo rende degno di essere costruito?" Guida la direzione dello sviluppo, aiutando a mantenere il focus su ciò che è strategicamente importante. Serve anche come strumento di comunicazione per allineare stakeholder, domain expert e team di sviluppo sulla visione condivisa del prodotto. Il Domain Vision Statement aiuta a distinguere ciò che è Core Domain da ciò che è Generic Subdomain, perché stabilisce chiaramente qual è il valore differenziante.

## Quando usarlo

- All'inizio di un nuovo progetto DDD per stabilire la direzione strategica
- Durante la fase di distillazione per identificare il Core Domain
- Come strumento di comunicazione con stakeholder non tecnici (dirigenti, product owner)
- Per allineare team multi-disciplinari su una visione condivisa
- Quando si prendono decisioni architetturali che richiedono una bussola strategica
- Per onboarding di nuovi membri del team, dando contesto sul "perché" del software

## Quando NON usarlo

- Quando il progetto è puramente tecnico senza valore di business diretto (librerie, tool interni)
- Quando si trasforma in un documento formale di 50 pagine che nessuno legge (deve essere breve)
- Quando viene creato, approvato e dimenticato (deve essere vivo e consultato)
- Quando sostituisce il dialogo diretto con i domain expert

## Vantaggi

- **Chiarezza strategica**: tutti sanno qual è lo scopo fondamentale del sistema
- **Allineamento**: stakeholder, domain expert e sviluppatori condividono la stessa visione
- **Guida alle priorità**: ogni decisione può essere valutata contro "serve al Core Domain?"
- **Strumento di filtro**: aiuta a dire "no" a funzionalità che non servono il Core Domain
- **Comunicazione**: spiega il valore del progetto a chi non ha contesto tecnico
- **Focus sulla distillazione**: forza l'identificazione di ciò che è veramente importante

## Svantaggi

- **Rischio di astrazione**: se troppo vago o generico, non guida realmente le decisioni
- **Obsolescenza**: se non aggiornato, può descrivere una visione che non corrisponde più alla realtà
- **Sforzo iniziale**: richiede conversazioni profonde con domain expert per identificare il vero valore
- **Disallineamento politico**: può essere difficile trovare una visione condivisa tra stakeholder con interessi divergenti

## Regole

1. Deve essere breve — idealmente una pagina, massimo due
2. Deve rispondere esplicitamente a "Di cosa parla questo software?" e "Cosa lo rende degno di essere costruito?"
3. Deve identificare il Core Domain e il suo valore differenziante
4. Deve essere scritto in linguaggio accessibile a stakeholder non tecnici
5. Deve essere un documento vivo, aggiornato quando la visione evolve
6. Deve essere visibile e accessibile a tutto il team e agli stakeholder
7. Deve guidare le decisioni su cosa è Core Domain e cosa è Generic Subdomain

## Best Practices

- Scrivere il Domain Vision Statement in collaborazione con domain expert e stakeholder
- Usare un formato semplice: una sezione di contesto, una di visione, e una di valore atteso
- Tenere il documento in un luogo accessibile a tutti (wiki, repository, bacheca condivisa)
- Rivedere e aggiornare il Domain Vision Statement a ogni major release o change di business
- Usare il Domain Vision Statement come criterio di accettazione per decisioni architetturali
- Collegare ogni sprint goal al Domain Vision Statement per mantenere l'allineamento
- Condividere il Domain Vision Statement in ogni kickoff di progetto e onboarding

## Errori comuni

- Scrivere un Domain Vision Statement troppo tecnico, incomprensibile ai domain expert
- Creare un documento di 10+ pagine che nessuno legge
- Scrivere una visione così generica da essere inapplicabile ("vogliamo essere i migliori")
- Non aggiornare mai il Domain Vision Statement dopo la scrittura iniziale
- Usare il Domain Vision Statement come decorazione, non come strumento decisionale
- Dimenticare di includere il "perché" — cosa rende unico e valido questo software
- Produrre un Domain Vision Statement senza il coinvolgimento dei domain expert

## Esempi

### ✅ Buon esempio

```java
// Il Domain Vision Statement come artefatto nel codice — accessibile e versionato
package com.hotel.domain;

/**
 * DOMAIN VISION STATEMENT — Sistema di Revenue Management Alberghiero
 *
 * CONTESTO:
 * Il settore alberghiero tradizionale soffre di prezzi statici e
 * mancanza di ottimizzazione del revenue. I gestori usano fogli di calcolo
 * e intuizione per determinare i prezzi, perdendo opportunità di ricavo.
 *
 * VISIONE:
 * Questo software è un sistema di Revenue Management che massimizza
 * il profitto alberghiero attraverso:
 * 1. Tariffazione dinamica basata su occupazione, stagionalità ed eventi locali
 * 2. Previsione della domanda con modelli predittivi proprietari
 * 3. Ottimizzazione automatica del mix di camere e canali di vendita
 * 4. Dashboard decisionale per revenue manager
 *
 * VALORE:
 * - Incremento del 15-25% del RevPAR (Revenue Per Available Room)
 * - Automazione del 90% delle decisioni di pricing quotidiane
 * - Decisioni data-driven basate su analisi predittiva, non intuizione
 *
 * CORE DOMAIN:
 * - Algoritmo di tariffazione dinamica (proprietario)
 * - Modello di previsione della domanda
 * - Ottimizzatore di mix canali e camere
 *
 * GENERIC SUBDOMAIN:
 * - Autenticazione e autorizzazione
 * - Notifiche email e comunicazioni
 * - Integrazione con PMS legacy
 * - Reportistica standard
 */
@DomainVision
public class DomainVisionStatement {
    // Classe puramente documentale — rappresenta la visione del sistema
    private DomainVisionStatement() {}
}
```

*Spiegazione: Il Domain Vision Statement è breve (una pagina), distingue tra Core Domain e Generic Subdomain, risponde alle domande "di cosa parla" e "cosa lo rende degno", ed è scritto in linguaggio comprensibile sia tecnico che non tecnico. Una classe Java nel codice lo rende versionato e accessibile agli sviluppatori.*

### ❌ Cattivo esempio

```java
// ERRORE: Domain Vision Statement troppo vago, tecnico, e senza utilità pratica

/**
 * VISION:
 * We will build a microservice-based cloud-native platform using
 * Java 21, Spring Boot 3.x, Kafka, and Kubernetes that will modernize
 * our hotel infrastructure and enable digital transformation across
 * all touchpoints.
 *
 * GOALS:
 * - Migrate from monolith to microservices
 * - Achieve 99.99% uptime
 * - Implement CI/CD pipeline
 */
// ERRORE: Parla di tecnologia, non di dominio
// ERRORE: Non dice cosa rende unico il software
// ERRORE: Non identifica il Core Domain
// ERRORE: Usa solo inglese tecnico, non accessibile ai domain expert
```

*Spiegazione: Questo "Domain Vision Statement" è in realtà un documento tecnico che parla di microservizi e tecnologia, non di dominio. Non dice cosa rende unico il software, non identifica il Core Domain, ed è incomprensibile ai domain expert. Non può guidare decisioni strategiche.*

## Checklist

- [ ] Il Domain Vision Statement è breve (1-2 pagine massimo)
- [ ] Risponde a "Di cosa parla questo software?" e "Cosa lo rende degno di essere costruito?"
- [ ] Identifica esplicitamente il Core Domain e il suo valore differenziante
- [ ] È scritto in linguaggio comprensibile a stakeholder non tecnici
- [ ] È accessibile e visibile a tutto il team
- [ ] È stato creato con il coinvolgimento dei domain expert
- [ ] È aggiornato periodicamente (almeno annualmente o a ogni major release)
- [ ] Viene effettivamente usato per guidare decisioni architetturali e di priorità

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[core-domain|Core Domain]] | dipende da | Il Domain Vision Statement documenta il Core Domain |
| [[generic-subdomain|Generic Subdomain]] | complementare | La visione aiuta a distinguere core da generic |
| [[ubiquitous-language|Ubiquitous Language]] | relazionato | I termini della visione entrano nell'Ubiquitous Language |
| [[distillation|Distillation]] | relazionato | Domain Vision Statement è un output del processo di distillazione |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans) | 15 | 382-384 | Definizione e scopo del Domain Vision Statement |
| Domain-Driven Design (Evans) | 15 | 384 | Esempio di Domain Vision Statement |
| Domain-Driven Design (Evans) | 15 | 377-382 | Relazione con il processo di distillazione del Core Domain |
| Domain-Driven Design (Evans) | 15 | 392-393 | Come la visione aiuta a distinguere core da generic |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
