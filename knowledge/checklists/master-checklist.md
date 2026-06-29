---
---

# Master Development Checklist

> Checklist operativa aggregata da tutta la Knowledge Base.
> Da eseguire prima, durante e dopo lo sviluppo.
> Ogni item è collegato al concetto da cui deriva.

---

## Prima di scrivere codice

### Design & Architettura
- [ ] Il design è stato pensato prima di scrivere codice
- [ ] Le responsabilità di ogni classe/modulo sono chiare
- [ ] Le dipendenze sono state identificate e minimizzate
- [ ] Il modello dati è stato progettato
- [ ] Le interfacce tra i componenti sono definite

### Principi
- [ ] Ogni classe/funzione avrà una singola responsabilità (SRP)
- [ ] Il codice sarà aperto all'estensione ma chiuso alla modifica (OCP)
- [ ] Le astrazioni non dipenderanno dai dettagli (DIP)
- [ ] Non ci sarà duplicazione di logica (DRY)
- [ ] Il design è il più semplice possibile (KISS)
- [ ] Non c'è complessità non necessaria (YAGNI)

---

## Durante la scrittura del codice

### Naming
- [ ] I nomi rivelano l'intento
- [ ] I nomi sono pronunciabili e cercabili
- [ ] Non ci sono abbreviazioni oscure
- [ ] I nomi sono consistenti in tutto il progetto
- [ ] I nomi delle classi sono sostantivi
- [ ] I nomi dei metodi sono verbi

### Funzioni
- [ ] Le funzioni sono piccole (idealmente < 20 righe)
- [ ] Ogni funzione fa una sola cosa
- [ ] I parametri sono pochi (idealmente ≤ 3)
- [ ] Non ci sono flag boolean come parametri
- [ ] Le funzioni non hanno side effects nascosti
- [ ] Ogni funzione ha un solo livello di astrazione

### Classi
- [ ] Le classi sono piccole
- [ ] Ogni classe ha una responsabilità singola
- [ ] Le classi sono coese
- [ ] Le dipendenze sono iniettate, non create internamente
- [ ] Le classi dipendono da astrazioni, non da implementazioni

### Commenti
- [ ] Il codice è auto-documentante
- [ ] I commenti spiegano il PERCHÉ, non il COSA
- [ ] Non ci sono commenti ridondanti o ovvi
- [ ] Non ci sono blocchi di codice commentato
- [ ] I TODO hanno una data e un owner

### Formattazione
- [ ] La formattazione è consistente
- [ ] Il codice è organizzato verticalmente (concetti correlati vicini)
- [ ] Le linee non sono troppo lunghe (< 120 caratteri)
- [ ] L'indentazione è corretta e consistente

### Gestione errori
- [ ] Gli errori sono gestiti esplicitamente
- [ ] Non si usano codici di ritorno per errori
- [ ] Le eccezioni sono specifiche e informative
- [ ] Non si catturano eccezioni generiche senza motivo
- [ ] Le risorse vengono sempre rilasciate (finally/try-with-resources)
- [ ] I messaggi di errore sono utili per il debugging

### Sicurezza
- [ ] Tutti gli input esterni sono validati
- [ ] Le query SQL usano parametri bind (no concatenazione)
- [ ] L'output è escapato per il contesto (HTML, JS, SQL, ...)
- [ ] Le password non sono in chiaro nel codice
- [ ] Le operazioni sensibili sono loggate
- [ ] I dati sensibili sono cifrati a riposo e in transito

### Testing
- [ ] Ogni funzione pubblica ha un test
- [ ] I test sono indipendenti tra loro
- [ ] I test sono veloci
- [ ] I test coprono casi di errore e edge case
- [ ] I test sono leggibili e mantenibili
- [ ] I mock sono usati solo per confini esterni

### Performance
- [ ] Non c'è ottimizzazione prematura
- [ ] Le query al database sono efficienti (N+1, indici)
- [ ] Le risorse sono rilasciate tempestivamente
- [ ] Non ci sono loop inefficienti
- [ ] La memoria è usata in modo consapevole

### Logging
- [ ] I log sono strutturati
- [ ] I livelli di log sono appropriati (DEBUG, INFO, WARN, ERROR)
- [ ] Non si loggano dati sensibili
- [ ] I log contengono contesto sufficiente per il debugging

---

## Dopo aver scritto il codice

### Refactoring
- [ ] Il codice è stato riletto e pulito
- [ ] Non c'è codice duplicato
- [ ] I nomi sono ancora appropriati
- [ ] Le funzioni possono essere semplificate
- [ ] I commenti sono ancora accurati

### Review
- [ ] Il codice è stato rivisto da un'altra persona (o da Claude Code)
- [ ] I test passano tutti
- [ ] La copertura dei test è adeguata
- [ ] Non ci sono warning o errori di compilazione/linting
- [ ] La documentazione è aggiornata

### Integrazione
- [ ] Il codice si integra correttamente con il resto del sistema
- [ ] Non ci sono conflitti di merge
- [ ] Le migrazioni del database sono reversibili
- [ ] Le configurazioni per ogni ambiente sono aggiornate

---

## Checklist specifiche per dominio

### API / Backend
- [ ] Gli endpoint sono versionati
- [ ] Le risposte hanno codici HTTP appropriati
- [ ] C'è rate limiting dove necessario
- [ ] Le API sono documentate (OpenAPI/Swagger)
- [ ] C'è validazione degli input lato server

### Frontend
- [ ] L'interfaccia è accessibile (a11y)
- [ ] L'interfaccia è responsive
- [ ] Gli stati di caricamento e errore sono gestiti
- [ ] Non c'è flash of unstyled content (FOUC)
- [ ] Le immagini sono ottimizzate

### Database
- [ ] Le migrazioni sono versionate
- [ ] Gli indici sono appropriati per le query
- [ ] Le chiavi esterne sono definite
- [ ] Non ci sono dati ridondanti
- [ ] Il backup è configurato

---

## Priorità

| Priorità | Simbolo | Significato |
|----------|---------|-------------|
| CRITICAL | 🔴 | Obbligatorio — mai violare |
| HIGH | 🟠 | Altamente raccomandato |
| MEDIUM | 🟡 | Raccomandato nella maggior parte dei casi |
| LOW | 🟢 | Da considerare, ma contestuale |

---

*Checklist generata dalla Knowledge Base. Aggiornata a ogni nuovo libro elaborato.*
