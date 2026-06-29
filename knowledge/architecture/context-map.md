---
dg-publish: true
graph-id: "context-map"
category: "architecture"
tags: [architecture, domain-driven-design]
created: 2026-06-29
---

# Context Map

> **Categoria**: architecture
> **Priorità**: CRITICAL
> **ID Grafo**: `context-map`

---

## Descrizione

Il Context Map è la rappresentazione globale di tutti i Bounded Context del sistema e delle loro relazioni reciproche. Mostra i punti di contatto, le modalità di traduzione e i flussi di integrazione tra contesti diversi. Ogni Bounded Context deve essere nominato esplicitamente: il nome entra a far parte dell'Ubiquitous Language dell'intera organizzazione. Il Context Map deve essere condiviso e compreso dall'intero team — non è un artefatto tecnico nascosto, ma uno strumento di comunicazione fondamentale. Il primo passo nella creazione di un Context Map non è progettare relazioni ideali, ma mappare accuratamente il terreno esistente, includendo sistemi legacy e contesti esterni. Evans sottolinea che la mappa deve riflettere la realtà, non un desiderata.

## Quando usarlo

- In qualsiasi progetto DDD che coinvolge più Bounded Context
- Quando si integrano sistemi nuovi con sistemi legacy esistenti
- Come parte della fase iniziale di un progetto DDD (mapping del terreno)
- Quando team diversi lavorano su parti correlate del sistema
- Durante la pianificazione di refactoring architetturale che attraversa confini di contesto
- Come strumento di onboarding per nuovi membri del team

## Quando NON usarlo

- In progetti con un singolo Bounded Context (nessuna integrazione tra contesti)
- Quando viene creato una volta e mai più aggiornato (la mappa deve evolvere con il sistema)
- Se diventa uno strumento puramente formale senza impatto reale sulle decisioni di design
- Quando descrive solo lo stato desiderato, non la realtà effettiva del sistema

## Vantaggi

- **Visione d'insieme**: fornisce una comprensione globale di come i diversi modelli si relazionano
- **Chiarezza organizzativa**: mostra esplicitamente i team responsabili di ogni contesto
- **Riduzione ambiguità**: ogni contesto è nominato, e il nome entra nel vocabolario comune
- **Guida all'integrazione**: specifica quali pattern di integrazione (ACL, Shared Kernel, etc.) usare dove
- **Base per decisioni strategiche**: aiuta a identificare core domain, colli di bottiglia e aree di miglioramento
- **Strumento di comunicazione**: allinea il team sul panorama architetturale complessivo

## Svantaggi

- **Manutenzione continua**: la mappa deve essere aggiornata man mano che il sistema evolve
- **Rischio di obsolescenza**: se non mantenuta, diventa fuorviante (mappa vs. realtà divergono)
- **Complessità visiva**: in sistemi grandi, la mappa può diventare difficile da leggere e gestire
- **Sforzo iniziale**: richiede tempo per mappare accuratamente il terreno esistente
- **Resistenza al cambiamento**: una volta pubblicata, può cristallizzare relazioni che dovrebbero invece evolvere

## Regole

1. Ogni Bounded Context nel sistema deve apparire nel Context Map con un nome esplicito
2. Il Context Map deve descrivere la realtà esistente, non un futuro desiderato (prima si mappa, poi si progetta)
3. Le relazioni tra contesti devono essere tipizzate usando i pattern di integrazione (Shared Kernel, ACL, Conformist, etc.)
4. Il Context Map deve essere un artefatto condiviso e visibile a tutto il team
5. Il nome di ogni Bounded Context deve essere parte dell'Ubiquitous Language dell'organizzazione
6. I sistemi legacy e i contesti esterni devono essere inclusi nella mappa
7. La mappa deve essere aggiornata quando i confini o le relazioni cambiano

## Best Practices

- Mantenere il Context Map in un formato semplice e accessibile (diagramma, documento condiviso, wiki)
- Organizzare sessioni periodiche di revisione del Context Map con tutto il team
- Iniziare sempre mappando ciò che esiste, non ciò che si vorrebbe esistesse
- Includere note sulle modalità di traduzione (es. "traduzione via Anticorruption Layer in Java", "eventi ASINC su Kafka")
- Collegare ogni relazione a un contratto o interfaccia documentata
- Usare il Context Map come strumento di analisi durante le retrospective architetturali
- Evidenziare visivamente i core domain e i generic subdomain nella mappa

## Errori comuni

- Creare un Context Map che mostra solo i sistemi "belli" omettendo i sistemi legacy
- Disegnare la mappa dello stato desiderato spacciandola per la realtà
- Non aggiornare la mappa dopo cambiamenti architetturali significativi
- Tenere il Context Map nascosto in un documento che nessuno legge
- Usare il Context Map una volta in fase di design e poi abbandonarlo
- Omettere le relazioni non esplicite (es. dipendenze di database condivise) dalla mappa

## Esempi

### ✅ Buon esempio

```java
// Context Map rappresentato come configurazione esplicita delle relazioni tra contesti
package com.hotel.infrastructure.contextmap;

import java.util.*;

public class ContextMap {

    public enum RelationshipType {
        SHARED_KERNEL,
        CUSTOMER_SUPPLIER,
        CONFORMIST,
        ANTICORRUPTION_LAYER,
        SEPARATE_WAYS,
        OPEN_HOST_SERVICE,
        PUBLISHED_LANGUAGE
    }

    public record BoundedContext(String name, String owner) {}
    public record Relationship(
        BoundedContext upstream,
        BoundedContext downstream,
        RelationshipType type,
        String contractInterface,  // Interfaccia o meccanismo di traduzione
        String description
    ) {}

    private final List<BoundedContext> contexts = new ArrayList<>();
    private final List<Relationship> relationships = new ArrayList<>();

    public ContextMap() {
        // Step 1: Registra tutti i Bounded Context esistenti, inclusi i sistemi legacy
        registerContext(new BoundedContext("Prenotazione", "Team Booking"));
        registerContext(new BoundedContext("Fatturazione", "Team Billing"));
        registerContext(new BoundedContext("Fidelizzazione", "Team Loyalty"));
        registerContext(new BoundedContext("Legacy PMS", "Team Ops")); // Legacy!

        // Step 2: Descrivi le relazioni reali, non desiderate
        addRelationship(
            new BoundedContext("Prenotazione", ""),
            new BoundedContext("Fatturazione", ""),
            RelationshipType.ANTICORRUPTION_LAYER,
            "com.hotel.billing.acl.PrenotazioneTranslator",
            "Traduzione eventi di prenotazione in comandi di fatturazione"
        );
        addRelationship(
            new BoundedContext("Legacy PMS", ""),
            new BoundedContext("Prenotazione", ""),
            RelationshipType.CONFORMIST,
            "LegacyPMSClient",
            "Prenotazione si conforma al modello del sistema legacy"
        );
    }

    public void registerContext(BoundedContext context) { contexts.add(context); }
    public void addRelationship(Relationship relationship) { relationships.add(relationship); }

    public void printMap() {
        System.out.println("=== Context Map ===");
        contexts.forEach(ctx ->
            System.out.println("BC: " + ctx.name() + " (Owner: " + ctx.owner() + ")"));
        System.out.println("--- Relazioni ---");
        relationships.forEach(rel ->
            System.out.printf("%s -> %s : %s [via %s]%n",
                rel.upstream().name(), rel.downstream().name(),
                rel.type(), rel.contractInterface()));
    }
}
```

*Spiegazione: Il Context Map è rappresentato come una struttura dati esplicita che registra tutti i Bounded Context (inclusi i sistemi legacy) e le relazioni reali tra di essi, con il tipo di relazione e il meccanismo di traduzione. Questo approccio rende la mappa visibile, interrogabile e versionabile.*

### ❌ Cattivo esempio

```java
// ERRORE: Context Map incompleto che mostra solo lo stato desiderato, ignorando la realtà
package com.hotel.infrastructure;

// Nessun Context Map esplicito: le relazioni sono implicite nel codice
public class ServizioClienti {
    // Chiamata diretta a PrenotazioneRepository — in un altro contesto!
    private PrenotazioneRepository prenotazioneRepo;

    public void gestisciRichiesta(String clienteId) {
        // Dipendenza implicita: non c'è traduzione, non c'è ACL
        List<Prenotazione> prenotazioni = prenotazioneRepo.findByCliente(clienteId);
        // Business logic mescolata tra clienti e prenotazioni
    }
}

// ERRORE: Mappa "desiderata" mai allineata alla realtà
// Documento (mai aggiornato dal 2020):
// "Bounded Context: NuovoSistema (futuro)"
// "Relazioni: tutte via eventi (ancora da implementare)"
// REALTA': vecchio sistema legacy ancora in produzione, chiamate REST sincrone
```

*Spiegazione: Nessuna mappa esplicita, dipendenze implicite attraverso chiamate dirette a repository di altri contesti, e documentazione obsoleta che descrive uno stato desiderato mai raggiunto. La mancanza di un Context Map accurato porta a integrazioni incontrollate e violazioni dei confini.*

## Checklist

- [ ] Tutti i Bounded Context del sistema sono elencati, inclusi quelli legacy
- [ ] Ogni contesto ha un nome che fa parte dell'Ubiquitous Language
- [ ] Le relazioni tra contesti sono tipizzate (Shared Kernel, ACL, Conformist, etc.)
- [ ] Il Context Map riflette la realtà, non uno stato desiderato
- [ ] Il Context Map è accessibile e visibile a tutto il team
- [ ] La mappa viene aggiornata regolarmente (almeno ogni sprint/iterazione)
- [ ] I pattern di integrazione scelti sono appropriati per ogni relazione
- [ ] Non esistono relazioni non documentate tra contesti

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[bounded-context|Bounded Context]] | dipende da | Il Context Map descrive le relazioni tra Bounded Context |
| [[context-relationships|Context Relationships]] | approfondisce | I pattern specifici di relazione tra contesti |
| [[core-domain|Core Domain]] | relazionato | Il Context Map aiuta a identificare il Core Domain |
| [[ubiquitous-language|Ubiquitous Language]] | relazionato | I nomi dei Bounded Context nel Context Map fanno parte dell'Ubiquitous Language |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans) | 14 | 345-347 | Definizione e scopo del Context Map |
| Domain-Driven Design (Evans) | 14 | 347-348 | Importanza di mappare la realtà esistente |
| Domain-Driven Design (Evans) | 14 | 345 | I nomi dei BC entrano nell'Ubiquitous Language |
| Domain-Driven Design (Evans) | 14 | 354-364 | Pattern di integrazione rappresentati nel Context Map |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
