---
dg-publish: true
graph-id: "ubiquitous-language"
category: "principle"
tags: [principle, domain-driven-design]
created: 2026-06-29
---

# Ubiquitous Language

> **Categoria**: principle
> **Priorità**: CRITICAL
> **ID Grafo**: `ubiquitous-language`

---

## Descrizione

L'Ubiquitous Language è un linguaggio comune basato sul modello di dominio, utilizzato da tutti i membri del team senza eccezioni. Sviluppatori E domain expert usano gli stessi termini, senza bisogno di traduzione tra "linguaggio da esperti" e "linguaggio da sviluppatori". Diagrammi UML, documentazione, codice e conversazioni quotidiane usano tutti lo stesso linguaggio. Il modello **È** il linguaggio — non c'è separazione tra la rappresentazione del modello e le parole usate per descriverlo. Termini come "Entity", "Value Object", "Aggregate" entrano a far parte del linguaggio, ma solo se riflettono concetti del dominio. L'Ubiquitous Language è il pilastro fondamentale del DDD: senza di esso, nessun altro pattern DDD funziona correttamente.

## Quando usarlo

- In qualsiasi progetto che adotta Domain-Driven Design
- Quando si lavora con domain expert che hanno un vocabolario specialistico
- Quando c'è disallineamento tra il modo in cui il business parla del dominio e il modo in cui il codice è strutturato
- Durante Event Storming, workshop di modellazione, e qualsiasi conversazione sul dominio
- In riunioni, documentazione, specifiche tecniche, user story, e codice
- Quando si fa refactoring di un codebase dove i termini del codice non corrispondono ai termini del business

## Quando NON usarlo

- In progetti puramente tecnici senza un dominio di business (es. librerie infrastrutturali)
- Quando i domain expert non sono coinvolti nel progetto (in questo caso, manca il presupposto fondamentale)
- In contesti dove esiste già un linguaggio standardizzato di settore che funziona (es. standard contabili IFRS)
- In team che non hanno accesso a domain expert e lavorano solo su specifiche scritte

## Vantaggi

- **Eliminazione della traduzione**: non c'è perdita di significato tra conversazioni e codice
- **Comunicazione fluida**: sviluppatori e domain expert parlano la stessa lingua, riducendo incomprensioni
- **Codice auto-documentante**: il codice racconta la storia del dominio usando i termini del business
- **Scoperta del modello**: le conversazioni rivelano ambiguità e portano a un modello più ricco
- **Allineamento continuo**: il linguaggio evolve insieme al modello, mantenendo sempre sincronia
- **Onboarding accelerato**: i nuovi membri del team imparano il dominio attraverso il linguaggio del codice
- **Riduzione errori**: meno traduzione = meno fraintendimenti = meno bug

## Svantaggi

- **Investimento iniziale**: richiede tempo e conversazioni approfondite per stabilire il linguaggio
- **Disciplina costante**: tutti devono usare gli stessi termini, richiedendo auto-controllo
- **Evoluzione continua**: quando il modello cambia, anche il linguaggio deve cambiare (refactoring incluso)
- **Resistenza al cambiamento**: persone abituate a vecchi termini possono resistere all'adozione di nuovi
- **Necessità di domain expert accessibili**: senza domain expert, l'Ubiquitous Language non può nascere
- **Costo di refactoring**: rinominare classi e metodi per allinearli al linguaggio ha un costo immediato

## Regole

1. L'Ubiquitous Language deve essere usato da TUTTI i membri del team, non solo dagli sviluppatori
2. Non deve esistere traduzione tra "linguaggio degli esperti" e "linguaggio del codice" — sono lo stesso
3. I termini devono essere rigorosamente definiti: un termine = un significato (nel Bounded Context)
4. UML, documenti, codice, email, conversazioni — tutto deve usare lo stesso linguaggio
5. Quando si scopre un'ambiguità nel linguaggio, è un'opportunità per raffinare il modello
6. Il linguaggio evolve con il modello: cambiamenti nel modello richiedono cambiamenti nel linguaggio
7. Termini tecnici (Entity, Value Object, Service) entrano nel linguaggio solo come descrizione del modello, non come sostituti del linguaggio del dominio

## Best Practices

- Organizzare sessioni regolari di modellazione con domain expert (Event Storming, Model Exploration Whirlpool)
- Mantenere un glossario condiviso dell'Ubiquitous Language accessibile a tutti
- Ascoltare attentamente i domain expert: usano termini precisi che rivelano concetti del dominio
- Quando un termine causa confusione, fermarsi e definirlo esplicitamente
- Refactoring del codice quando i nomi non corrispondono più al linguaggio corrente
- Nelle riunioni, correggere chi usa termini non allineati (con gentilezza e rigore)
- Usare i nomi dei domain expert per classi, metodi, variabili, tabelle di database
- Creare un Bounded Context quando lo stesso termine ha significati diversi in parti diverse del sistema
- Preferire nomi del dominio a nomi tecnici (es. `Prenotazione` invece di `BookingEntity`, `inviaConfermaCliente` invece di `processQueue`)

## Errori comuni

- Avere due linguaggi separati: gli sviluppatori usano termini tecnici, i domain expert usano termini di business
- Usare termini diversi per lo stesso concetto in parti diverse del codice (falsi cognati interni)
- Non coinvolgere i domain expert nella definizione del linguaggio
- Tradurre mentalmente ogni volta invece di usare i termini del dominio
- Non aggiornare il codice quando il linguaggio evolve (il codice rimane con vecchi termini)
- Creare un glossario che nessuno consulta o usa attivamente
- Permettere a termini tecnici (DTO, Manager, Facade) di sostituire termini del dominio nel codice

## Esempi

### ✅ Buon esempio

```java
// Ubiquitous Language in azione: le classi parlano il linguaggio del dominio
package com.hotel.booking.domain.model;

// "Prenotazione" è il termine usato dai domain expert
public class Prenotazione {
    private PrenotazioneId id;
    private Cliente cliente;
    private Camera camera;
    private Soggiorno soggiorno;    // Periodo check-in / check-out
    private StatoPrenotazione stato; // Confermata, InAttesa, Cancellata
    private Tariffa tariffa;

    // Il metodo riflette il linguaggio degli esperti di dominio
    public void conferma() {
        if (this.stato != StatoPrenotazione.IN_ATTESA) {
            throw new StatoPrenotazioneNonValidoException(
                "Solo le prenotazioni 'In Attesa' possono essere confermate");
        }
        this.stato = StatoPrenotazione.CONFERMATA;
    }

    public void cancella(MotivoCancellazione motivo) {
        // "Cancellazione" è un termine del dominio con regole specifiche
        this.stato = StatoPrenotazione.CANCELLATA;
        // Notifica al cliente
    }
}

// Il domain expert dice: "Quando una prenotazione in attesa viene confermata,
// si blocca la camera e si invia la conferma al cliente."
// Nel codice: p.conferma() — esattamente la stessa cosa!

// Anche i nomi dei metodi nei service usano il linguaggio del dominio:
package com.hotel.booking.application;

@Service
public class GestionePrenotazioni {
    public Prenotazione avviaPrenotazione(Cliente cliente, Camera camera, Soggiorno soggiorno) { ... }
    public void confermaPrenotazione(PrenotazioneId id) { ... }
    public void applicaSupplemento(PrenotazioneId id, Supplemento supplemento) { ... }
}
```

*Spiegazione: Il codice usa gli stessi termini che i domain expert usano ogni giorno: "Prenotazione", "Cliente", "Camera", "Soggiorno", "conferma", "cancella". Non c'è traduzione tra ciò che dice l'esperto e ciò che è scritto nel codice. Il domain expert può leggere il codice (o almeno i nomi dei metodi) e capire cosa fa.*

### ❌ Cattivo esempio

```java
// ERRORE: Linguaggio tecnico al posto dell'Ubiquitous Language del dominio
package com.hotel.data.entity;

// Termine tecnico invece del termine del dominio
@Entity
@Table(name = "booking_data")
public class BkEntity {
    @Id
    private Long id;

    @Column(name = "guest_id")
    private Long guestFk;  // "FK" è tecnico

    @Column(name = "room")
    private String roomCode;

    @Column(name = "start")
    private Date startDate;

    @Column(name = "end")
    private Date endDate;

    @Column(name = "flag")
    private int statusFlag; // "flag" è incomprensibile per il domain expert

    // I nomi dei metodi usano terminologia database
    public void updateBkStatus(int newFlag) {
        this.statusFlag = newFlag;
    }
}

// ERRORE: Service con nomi astratti che non parlano il linguaggio del dominio
@Service
public class BookingManager {   // "Manager" non è un termine del dominio
    public void process(BookingRequest req) {  // "process" è vago
        // Qui dentro: logica che il domain expert chiamerebbe "conferma prenotazione"
    }
}

// Il domain expert dice: "conferma la prenotazione"
// Nel codice: updateBkStatus(2) — due linguaggi diversi!
```

*Spiegazione: Il codice usa terminologia tecnica (BkEntity, guestFk, statusFlag, BookingManager, process) invece dei termini del dominio. Il domain expert non capisce il codice, e lo sviluppatore deve tradurre mentalmente tra "conferma prenotazione" e "updateBkStatus(2)". Questa traduzione è fonte di errori e incomprensioni.*

## Checklist

- [ ] I domain expert sono coinvolti attivamente nella definizione del linguaggio
- [ ] I nomi di classi, metodi e variabili usano i termini del dominio, non termini tecnici
- [ ] Non esiste un glossario separato tra "linguaggio del business" e "linguaggio del codice"
- [ ] Le riunioni con domain expert usano gli stessi termini del codice
- [ ] I termini ambigui sono identificati e risolti attraverso il raffinamento del modello
- [ ] Il codice viene refactored quando il linguaggio evolve
- [ ] Ogni Bounded Context ha la propria Ubiquitous Language
- [ ] I termini del dominio sono preferiti ai termini tecnici (Entity, DTO, Manager) nel codice

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[bounded-context|Bounded Context]] | dipende da | Ogni Bounded Context ha la propria Ubiquitous Language |
| [[context-map|Context Map]] | relazionato | I nomi dei BC nel Context Map fanno parte dell'Ubiquitous Language |
| [[domain-model|Domain Model]] | complementare | Il Domain Model è l'espressione dell'Ubiquitous Language nel codice |
| [[model-driven-design|Model-Driven Design]] | dipende da | Model-Driven Design richiede Ubiquitous Language per funzionare |
| [[domain-event|Domain Event]] | relazionato | I nomi degli eventi devono usare il linguaggio del dominio |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans) | 2 | 26-29 | Definizione formale e principi fondamentali |
| Domain-Driven Design (Evans) | 2 | 27-28 | Esempio di Ubiquitous Language in azione |
| Domain-Driven Design (Evans) | 2 | 29-30 | Linguaggio come veicolo per la scoperta del modello |
| Domain-Driven Design (Evans) | 14 | 341-343 | Relazione con Bounded Context: un linguaggio per contesto |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
