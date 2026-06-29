---
---

# Relationships Between Bounded Contexts

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `context-relationships`

---

## Descrizione

Le relazioni tra Bounded Context definiscono come contesti distinti interagiscono tra loro. Evans descrive sette pattern di relazione fondamentali: **Shared Kernel** (due team condividono un sottoinsieme del modello con test congiunti e alta coordinazione), **Customer/Supplier** (l'upstream pianifica per soddisfare i bisogni del downstream), **Conformist** (il downstream si adatta al modello dell'upstream senza traduzione), **Anticorruption Layer** (layer di isolamento che traduce bidirezionalmente usando Facade e Adapter), **Separate Ways** (nessuna integrazione, modelli completamente indipendenti), **Open Host Service** (protocollo/API che espone servizi accessibili ad altri contesti), e **Published Language** (linguaggio documentato e condiviso — XML, JSON, protocolli formali). La scelta del pattern appropriato dipende dal rapporto di potere tra i team, dalla necessità di autonomia e dalla maturità dei modelli coinvolti.

## Quando usarlo

- Quando si progetta l'integrazione tra due o più Bounded Context
- Quando si decide il grado di accoppiamento accettabile tra team diversi
- Quando un sistema legacy deve essere integrato con uno nuovo
- Quando si vuole proteggere un modello di dominio da un modello esterno o legacy
- Quando si espone funzionalità ad altri team/sistemi con interfacce ben definite
- Quando si valuta se due team devono coordinarsi strettamente o lavorare indipendentemente

## Quando NON usarlo

- Quando le relazioni tra contesti sono implicite e non documentate (è sempre meglio esplicitarle)
- Quando si forza un pattern di relazione inappropriato per ragioni politiche anziché tecniche
- Quando si sceglie Shared Kernel per contesti che dovrebbero essere indipendenti
- Quando si usa Conformist se il downstream ha il potere e la necessità di negoziare (Customer/Supplier è più appropriato)

## Vantaggi

- **Chiarezza architetturale**: ogni relazione ha un pattern noto con vantaggi e trade-off documentati
- **Allineamento organizzativo**: i pattern riflettono le dinamiche di potere e collaborazione tra team
- **Protezione del modello**: l'Anticorruption Layer protegge il modello di dominio dalla contaminazione
- **Flessibilità di integrazione**: diversi contesti possono usare pattern diversi in base alle loro esigenze
- **Scalabilità di squadra**: pattern come Separate Ways permettono ai team di lavorare in completo isolamento

## Svantaggi

- **Complessità di scelta**: selezionare il pattern giusto richiede comprensione profonda del contesto organizzativo
- **Costo di implementazione**: alcuni pattern (ACL, Open Host Service) richiedono investimento iniziale significativo
- **Overhead di coordinazione**: Shared Kernel e Customer/Supplier richiedono comunicazione frequente tra team
- **Rischio di fossilizzazione**: una volta scelto un pattern, può essere difficile cambiarlo

## Regole

1. La scelta del pattern di relazione deve riflettere il rapporto organizzativo tra i team, non solo considerazioni tecniche
2. Shared Kernel richiede test congiunti e accordi espliciti su cosa è condiviso e cosa no
3. Customer/Supplier stabilisce una relazione contrattuale: l'upstream si impegna a soddisfare i bisogni del downstream
4. L'Anticorruption Layer deve tradurre in entrambe le direzioni usando Facade e Adapter
5. Separate Ways è una scelta valida — non tutti i contesti devono integrarsi
6. Open Host Service richiede un protocollo stabile e ben documentato
7. Published Language deve essere indipendente da qualsiasi implementazione specifica

## Best Practices

- Preferire Customer/Supplier a Conformist quando il downstream ha capacità di negoziazione
- Implementare l'Anticorruption Layer come un confine esplicito con interfacce ben definite, non sparso nel codice
- Per Shared Kernel, tenere il sottoinsieme condiviso il più piccolo possibile
- Documentare ogni relazione nel Context Map con il pattern scelto e le motivazioni
- Per Open Host Service, usare protocolli standardizzati (REST, eventi) e versionare le API
- Iniziare con Conformist se l'upstream è legacy e non può cambiare, poi evolvere verso Customer/Supplier se possibile
- Valutare periodicamente se i pattern scelti sono ancora appropriati o necessitano di evoluzione

## Errori comuni

- Usare Shared Kernel tra contesti che dovrebbero essere autonomi (accoppiamento eccessivo)
- Implementare un Anticorruption Layer che filtra solo una direzione (deve tradurre entrambe le direzioni)
- Scegliere Conformist quando il downstream potrebbe negoziare un contratto (Customer/Supplier)
- Cadere in Separate Ways per partito preso senza considerare se l'integrazione porterebbe valore
- Non versionare l'Open Host Service, rompendo i client downstream a ogni modifica
- Creare un Published Language che rispecchia troppo una specifica implementazione

## Esempi

### ✅ Buon esempio

```java
// ANTICORRUPTION LAYER: Protegge il modello di dominio "Prenotazione"
// dal sistema legacy "PMS" (Property Management System)

// Adapter: traduce dal legato del sistema legacy al modello di dominio
package com.hotel.booking.acl;

public class LegacyPMSAdapter {
    private final LegacyPmsClient legacyClient;

    public LegacyPMSAdapter(LegacyPmsClient legacyClient) {
        this.legacyClient = legacyClient;
    }

    // Traduzione dal modello legacy al nostro modello di dominio
    public CameraData traduciCamera(String legacyCode) {
        // Il sistema legacy usa codici numerici per le camere (es. "101A")
        // Il modello di dominio usa oggetti CameraData con semantica ricca
        LegacyCameraResponse response = legacyClient.getCamera(legacyCode);
        return new CameraData(
            new NumeroCamera(response.getRoomNumber()),
            TipoCamera.fromLegacyCode(response.getRoomTypeCode()),
            new Tariffa(response.getBasePrice())
        );
    }

    // Traduzione dal modello di dominio al formato del sistema legacy
    public LegacyPrenotazioneRequest traduciPrenotazione(Prenotazione prenotazione) {
        LegacyPrenotazioneRequest request = new LegacyPrenotazioneRequest();
        request.setRoomCode(prenotazione.camera().numero().toString());
        request.setCheckIn(prenotazione.checkIn().toString());
        request.setCheckOut(prenotazione.checkOut().toString());
        request.setGuestName(prenotazione.cliente().nomeCompleto());
        return request;
    }
}

// Facade: unico punto di accesso al sistema legacy
package com.hotel.booking.acl;

public class LegacyPMSFacade {
    private final LegacyPMSAdapter adapter;
    private final LegacyPmsClient legacyClient;

    public LegacyPMSFacade(LegacyPMSAdapter adapter, LegacyPmsClient legacyClient) {
        this.adapter = adapter;
        this.legacyClient = legacyClient;
    }

    public DisponibilitaCamera verificaDisponibilita(NumeroCamera numero,
                                                      LocalDate checkIn,
                                                      LocalDate checkOut) {
        // 1. Chiama il sistema legacy
        LegacyDisponibilitaResponse response =
            legacyClient.checkAvailability(numero.toString(), checkIn.toString(), checkOut.toString());
        // 2. Traduce la risposta legacy nel modello di dominio
        return new DisponibilitaCamera(response.getAvailable(), response.getTotalRooms());
    }
}
```

*Spiegazione: L'Anticorruption Layer è composto da un Adapter (che traduce dati tra i due modelli) e una Facade (che fornisce un'interfaccia semplificata e un punto di accesso unico). Questo protegge il modello di dominio "Prenotazione" dalla contaminazione del sistema legacy "PMS".*

### ❌ Cattivo esempio

```java
// ERRORE: Accoppiamento diretto con il sistema legacy — nessun ACL
package com.hotel.booking.service;

@Service
public class PrenotazioneService {
    // Chiamata diretta al client legacy — violazione del confine
    @Autowired
    private LegacyPmsClient legacyClient;

    public void confermaPrenotazione(Prenotazione prenotazione) {
        // Il modello legacy contamina direttamente il nostro codice
        LegacyPrenotazioneRequest req = new LegacyPrenotazioneRequest();
        req.setRoomCode(prenotazione.getNumeroCamera()); // Nome metodo del modello legacy!
        req.setGuestName(prenotazione.getClienteNome()); // Formattazione legacy

        legacyClient.createBooking(req);
    }
}

// ERRORE: Shared Kernel troppo grande tra contesti che dovrebbero essere autonomi
// Sotto pacchetto condiviso tra "Prenotazione" e "Fatturazione":
package com.hotel.shared;

// Tutto è condiviso, niente è protetto
public class Cliente {
    private String nome;
    private String email;
    private String fatturaPreferita; // Usato solo da Fatturazione
    private String noteFedelta;      // Usato solo da Loyalty
}
```

*Spiegazione: Nel primo esempio, l'assenza di un Anticorruption Layer espone il modello di dominio alla contaminazione del sistema legacy (naming legacy, formati legacy). Nel secondo esempio, un Shared Kernel troppo grande accoppia due contesti che dovrebbero essere autonomi, creando dipendenze indesiderate.*

## Checklist

- [ ] Il pattern di relazione scelto è appropriato per il rapporto organizzativo tra i team
- [ ] L'Anticorruption Layer traduce in entrambe le direzioni (se presente)
- [ ] Il Shared Kernel (se presente) è minimo e ben documentato
- [ ] Il Customer/Supplier (se presente) ha un contratto esplicito
- [ ] L'Open Host Service (se presente) è versionato
- [ ] Il Published Language (se presente) è indipendente dall'implementazione
- [ ] Le relazioni sono documentate nel Context Map
- [ ] Non esistono relazioni implicite non dichiarate tra contesti

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[context-map|Context Map]] | dipende da | Le relazioni tra contesti sono rappresentate nel Context Map |
| [[bounded-context|Bounded Context]] | dipende da | Le relazioni collegano due o più Bounded Context |
| [[anticorruption-layer|Anticorruption Layer]] | approfondisce | Pattern specifico per isolare modelli di dominio da modelli esterni |
| [[open-host-service|Open Host Service]] | approfondisce | Pattern per esporre servizi ad altri contesti |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans) | 14 | 354-357 | Shared Kernel, Customer/Supplier, Conformist |
| Domain-Driven Design (Evans) | 14 | 357-361 | Anticorruption Layer |
| Domain-Driven Design (Evans) | 14 | 361-362 | Separate Ways |
| Domain-Driven Design (Evans) | 14 | 362-364 | Open Host Service, Published Language |
| Domain-Driven Design (Evans) | 14 | 364-372 | Context Map e relazioni complete |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
