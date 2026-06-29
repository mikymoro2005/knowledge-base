---
dg-publish: true
graph-id: "bounded-context"
category: "architecture"
tags: [architecture, domain-driven-design]
created: 2026-06-29
---

# Bounded Context

> **Categoria**: architecture
> **Priorità**: CRITICAL
> **ID Grafo**: `bounded-context`

---

## Descrizione

Il Bounded Context è un confine esplicito all'interno del quale un particolare modello di dominio viene definito e applicato. Ogni Bounded Context possiede una propria Ubiquitous Language e un proprio modello concettuale, e i termini al suo interno hanno significati precisi e non ambigui. Lo stesso termine (ad esempio "Charge") può rappresentare concetti radicalmente diversi in Bounded Context differenti. I Bounded Context sono autonomi: le decisioni prese all'interno di un contesto non dovrebbero impattare gli altri. Il riconoscimento della necessità di un nuovo Bounded Context avviene attraverso la *splinter recognition*: duplicazione di concetti e falsi cognati indicano che un contesto dovrebbe essere diviso. La dimensione di un Bounded Context non è l'intera enterprise né una singola classe, ma un'unità di modello semanticamente coerente.

## Quando usarlo

- Quando si lavora con modelli di dominio di medie/grandi dimensioni che coinvolgono più team
- Quando lo stesso termine (es. "Cliente", "Ordine", "Prodotto") ha significati diversi in parti diverse del sistema
- Quando diversi team devono lavorare in autonomia su parti distinte del sistema
- Quando si integrano sistemi legacy con nuovi sistemi basati su domain model
- Quando si adotta DDD su scala enterprise con più team e sottodomini

## Quando NON usarlo

- Per applicazioni molto piccole o semplici dove un singolo modello è sufficiente
- Dove il costo di mantenere un confine esplicito (traduzioni, ACL, interfacce) supera i benefici
- In contesti puramente CRUD senza complessità di dominio significativa
- Quando il team è troppo piccolo e la comunicazione diretta è già sufficiente

## Vantaggi

- **Isolamento del modello**: ogni contesto mantiene la propria coerenza semantica senza contaminazioni esterne
- **Autonomia dei team**: team diversi possono evolvere indipendentemente all'interno dei propri confini
- **Chiarezza terminologica**: elimina l'ambiguità di termini che hanno significati diversi in parti diverse del sistema
- **Scalabilità**: permette di gestire modelli di grandi dimensioni suddividendoli in contesti gestibili
- **Allineamento organizzativo**: i confini del modello possono seguire i confini dei team (Conway's Law)

## Svantaggi

- **Overhead di integrazione**: richiede meccanismi di traduzione (ACL, Open Host Service) tra contesti diversi
- **Complessità aggiuntiva**: gestire molteplici contesti aumenta la complessità architetturale
- **Duplicazione concettuale**: concetti simili possono esistere in forme diverse in contesti diversi, creando ridondanza
- **Coordinazione necessaria**: le relazioni tra contesti richiedono accordi e contratti espliciti

## Regole

1. Ogni Bounded Context deve avere la propria Ubiquitous Language documentata e condivisa dal team
2. I termini all'interno di un Bounded Context non devono avere ambiguità: un termine = un significato
3. Il modello all'interno di un Bounded Context deve essere internamente coerente
4. Le comunicazioni tra Bounded Context diversi devono passare attraverso meccanismi di traduzione espliciti
5. Non esiste un modello unificato enterprise: ogni contesto ha il proprio modello
6. Il nome di ogni Bounded Context deve entrare a far parte dell'Ubiquitous Language dell'organizzazione
7. La dimensione di un Bounded Context deve essere guidata dalla coerenza semantica, non da considerazioni tecniche

## Best Practices

- Identificare i Bounded Context attraverso conversazioni con domain expert e analisi delle ambiguità terminologiche
- Documentare i confini esplicitamente in un Context Map condiviso da tutto il team
- Nominare ogni Bounded Context con un termine che rifletta il suo scopo nel dominio (es. "Prenotazione", "Fatturazione", "Spedizione")
- Validare i confini chiedendo: "Il termine X ha lo stesso significato per tutti in questa parte del sistema?"
- Mantenere all'interno dello stesso Bounded Context solo concetti che cambiano per le stesse ragioni e con la stessa frequenza
- Preferire l'integrazione tramite eventi asincroni per disaccoppiare i contesti
- Utilizzare un Anticorruption Layer quando si integra con sistemi legacy o contesti esterni

## Errori comuni

- Creare un Bounded Context troppo grande ("database monopolitico condiviso") perdendo i benefici dell'isolamento
- Creare Bounded Context troppo piccoli (uno per ogni classe o aggregate) aumentando inutilmente la complessità
- Ignorare i confini del linguaggio del dominio e usare confini tecnici (es. per layer architetturale) come Bounded Context
- Tentare di creare un modello enterprise unificato imponendo una singola Ubiquitous Language sull'intera organizzazione
- Non riconoscere falsi cognati: termini identici con significati diversi in parti diverse del sistema
- Introdurre dipendenze implicite tra contesti (es. condividendo il database tra contesti diversi)

## Esempi

### ✅ Buon esempio

```java
// Bounded Context: "Prenotazione" (Booking)
// Il termine "Cliente" qui rappresenta chi effettua una prenotazione
package com.hotel.booking.domain.model;

import java.time.LocalDate;

public class Cliente {
    private ClienteId id;
    private String nomeCompleto;
    private String email;
    private String telefono;

    // Solo i dati necessari per la prenotazione
    public void aggiornaDatiContatto(String email, String telefono) {
        this.email = email;
        this.telefono = telefono;
    }
}

public class Prenotazione {
    private PrenotazioneId id;
    private Cliente cliente;
    private Camera camera;
    private LocalDate checkIn;
    private LocalDate checkOut;

    public void conferma() {
        // Logica di prenotazione specifica per questo contesto
    }
}

// Bounded Context: "Fatturazione" (Billing)
// Il termine "Cliente" qui rappresenta il soggetto fiscalmente rilevante
package com.hotel.billing.domain.model;

public class Cliente {
    private String partitaIVA;
    private String ragioneSociale;
    private String indirizzoFiscale;
    private MetodoPagamento metodoPagamentoPreferito;

    public void emettiFattura(Fattura fattura) {
        // Logica di fatturazione specifica per questo contesto
    }
}
```

*Spiegazione: Due Bounded Context distinti ("Prenotazione" e "Fatturazione") usano lo stesso termine "Cliente" con significati e attributi diversi. Nel contesto di prenotazione, Cliente è chi prenota una camera; nel contesto di fatturazione, Cliente è un'entità fiscale. I due modelli sono indipendenti e coesi all'interno dei rispettivi confini.*

### ❌ Cattivo esempio

```java
// ERRORE: Modello unico "enterprise" con tutti gli attributi possibili
package com.hotel.shared.model;

// Classe "omnibus" che cerca di soddisfare tutti i contesti
public class Cliente {
    // Per prenotazione
    private String nome;
    private String email;

    // Per fatturazione
    private String partitaIVA;
    private String ragioneSociale;

    // Per loyalty program
    private int puntiFedelta;

    // Per customer service
    private String noteSulCliente;

    // Per marketing
    private LocalDate dataUltimaCampagna;

    public void aggiorna() {
        // Unico metodo che gestisce TUTTI i casi d'uso
        // Ogni modifica richiede coordinazione tra tutti i team
    }
}
```

*Spiegazione: Un modello unico "Cliente" che tenta di servire tutti i contesti (prenotazione, fatturazione, loyalty, customer service, marketing) viola il principio del Bounded Context. Ogni modifica richiede coordinazione tra team diversi, e il modello perde coerenza semantica. Inoltre, termini essenziali per alcuni contesti sono irrilevanti per altri.*

## Checklist

- [ ] Il Bounded Context ha un nome esplicito che riflette il suo scopo nel dominio
- [ ] L'Ubiquitous Language del contesto è documentata e condivisa dal team
- [ ] Ogni termine ha un significato univoco all'interno del contesto
- [ ] I confini del contesto sono definiti in modo esplicito e visibili a tutti
- [ ] Le relazioni con altri Bounded Context sono documentate in un Context Map
- [ ] I meccanismi di traduzione tra contesti sono implementati (es. ACL, eventi)
- [ ] Non esistono dipendenze implicite (database condivisi, chiamate dirette) verso altri contesti
- [ ] Il contesto non è né troppo grande (monolite) né troppo piccolo (frazionato)
- [ ] Le interfacce tra contesti sono stabili e versionate

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[context-map|Context Map]] | dipende da | Il Context Map è la mappa globale che contiene e descrive tutti i Bounded Context del sistema |
| [[context-relationships|Context Relationships]] | approfondisce | Le relazioni specifiche tra Bounded Context (Shared Kernel, ACL, etc.) |
| [[core-domain|Core Domain]] | dipende da | Il Core Domain può essere un Bounded Context specifico o un suo sottoinsieme |
| [[ubiquitous-language|Ubiquitous Language]] | dipende da | Ogni Bounded Context ha la propria Ubiquitous Language |
| [[generic-subdomain|Subdomain]] | relazionato | I Bounded Context possono corrispondere a subdomini ma non sono la stessa cosa |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans) | 14 | 335-353 | Definizione formale di Bounded Context, esempi e regole |
| Domain-Driven Design (Evans) | 14 | 348-350 | Splinter Recognition: riconoscere la necessità di dividere un contesto |
| Domain-Driven Design (Evans) | 14 | 341-343 | Relazione tra Bounded Context e Ubiquitous Language |
| Implementing Domain-Driven Design (Vernon) | 2 | 37-58 | Approfondimento pratico sui Bounded Context |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
