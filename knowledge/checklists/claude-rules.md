---
---

# Claude Code Operational Rules

> Regole operative per Claude Code durante lo sviluppo software.
> Ogni regola è derivata da principi contenuti nel Knowledge Graph.
> Formato: RULE-XXX | Priorità | Principio di derivazione.

---

## RULE-001 — Nomi chiari e significativi

**Descrizione**: Ogni variabile, funzione, classe e file deve avere un nome che riveli chiaramente il suo scopo e il suo intento. Il nome deve essere auto-esplicativo senza bisogno di commenti aggiuntivi.

**Perché**: I nomi sono la forma più basilare di documentazione. Nomi chiari riducono la necessità di commenti, facilitano la lettura, e rendono il codice mantenibile nel tempo.

**Eccezioni**: 
- Variabili di loop con scope molto limitato (`i`, `j`, `k`)
- Nomi standardizzati da framework o librerie
- Acronimi universalmente riconosciuti nel dominio (HTTP, JSON, SQL)

**Priorità**: 🔴 CRITICAL

**Derivato da**: `naming`, `clean-code`, `readability`, `maintainability`

---

## RULE-002 — Funzioni piccole

**Descrizione**: Ogni funzione deve essere piccola (idealmente sotto le 20 righe) e fare esattamente una cosa. Se una funzione fa più di una cosa, deve essere scomposta.

**Perché**: Funzioni piccole sono più facili da capire, testare, riusare e mantenere. Riducono la complessità ciclomatica e il rischio di bug.

**Eccezioni**:
- Funzioni di configurazione o setup che devono essere lette in sequenza
- Funzioni con complessità intrinseca non scomponibile (es. algoritmo matematico)
- Performance critiche dove l'inlining è necessario

**Priorità**: 🔴 CRITICAL

**Derivato da**: `single-responsibility-principle`, `clean-code`, `readability`, `testability`

---

## RULE-003 — Single Responsibility Principle

**Descrizione**: Ogni modulo, classe o funzione deve avere una e una sola ragione per cambiare. Deve essere responsabile di una sola parte della funzionalità del software.

**Perché**: Riduce l'accoppiamento, aumenta la coesione, rende il codice più facile da modificare e testare. Le modifiche a una responsabilità non rischiano di romperne altre.

**Eccezioni**:
- Classi di utilità in progetti molto piccoli
- Oggetti di trasferimento dati (DTO) che raggruppano dati correlati
- Facade pattern che orchestrano più componenti

**Priorità**: 🔴 CRITICAL

**Derivato da**: `single-responsibility-principle`, `solid`, `separation-of-concerns`

---

## RULE-004 — Don't Repeat Yourself (DRY)

**Descrizione**: Ogni porzione di conoscenza deve avere una rappresentazione unica, autorevole e non ambigua nel sistema. Non duplicare logica, configurazioni o conoscenza di dominio.

**Perché**: La duplicazione porta a inconsistenze, bug quando solo una copia viene aggiornata, e aumenta lo sforzo di manutenzione.

**Eccezioni**:
- Codice che sembra simile ma rappresenta concetti diversi che potrebbero evolvere indipendentemente
- Duplicazione tra microservizi indipendenti (preferire librerie condivise)
- Test: una certa duplicazione nei test può essere accettabile per mantenere la chiarezza

**Priorità**: 🔴 CRITICAL

**Derivato da**: `dry`, `maintainability`, `single-source-of-truth`

---

## RULE-005 — Input Validation

**Descrizione**: Ogni input che attraversa il confine del sistema (API, form, file, messaggi, variabili d'ambiente) deve essere validato prima di essere processato. Mai fidarsi di dati esterni.

**Perché**: Previene SQL injection, XSS, command injection, buffer overflow, e una vasta gamma di vulnerabilità di sicurezza. Protegge l'integrità dei dati.

**Eccezioni**:
- Dati provenienti da fonti interne completamente fidate (ma attenzione alla fiducia transitiva)
- Formati binari con schema validato a monte

**Priorità**: 🔴 CRITICAL

**Derivato da**: `input-validation`, `security`, `defense-in-depth`, `sql-injection`, `xss`

---

## RULE-006 — Gestione esplicita degli errori

**Descrizione**: Ogni operazione che può fallire deve avere una gestione esplicita dell'errore. Non ignorare eccezioni, non usare codici di ritorno, usare eccezioni tipate con messaggi informativi.

**Perché**: Errori non gestiti causano crash, comportamenti imprevedibili, e perdita di dati. Una buona gestione degli errori facilita il debugging e migliora la resilienza.

**Eccezioni**:
- Operazioni idempotenti dove il fallimento non ha conseguenze
- Cleanup code in `finally` dove un eventuale errore secondario non deve mascherare l'errore primario

**Priorità**: 🔴 CRITICAL

**Derivato da**: `error-handling`, `defensive-programming`, `resilience`

---

## RULE-007 — Test prima di consegnare

**Descrizione**: Ogni funzionalità deve essere coperta da test automatizzati prima di essere considerata completa. I test devono coprire il percorso felice, i casi limite, e i casi di errore.

**Perché**: I test forniscono una rete di sicurezza per i refactoring, documentano il comportamento atteso, e prevengono regressioni.

**Eccezioni**:
- Prototipi usa-e-getta
- Script one-shot
- Codice che sarà sostituito a breve (ma documentare l'intenzione)

**Priorità**: 🟠 HIGH

**Derivato da**: `testing`, `test-pyramid`, `tdd`, `regression-testing`

---

## RULE-008 — Dependency Injection

**Descrizione**: Le dipendenze di un componente devono essere iniettate dall'esterno, non create internamente. Il componente non deve istanziare le proprie dipendenze.

**Perché**: Rende il codice testabile (mock delle dipendenze), disaccoppiato, e flessibile. Permette di cambiare implementazioni senza modificare il componente.

**Eccezioni**:
- Oggetti valore (value objects) immutabili senza dipendenze esterne
- Factory interne per oggetti semplici senza comportamento complesso
- Framework che gestiscono l'iniezione tramite attributi/decoratori

**Priorità**: 🟠 HIGH

**Derivato da**: `dependency-injection`, `dependency-inversion-principle`, `testability`, `loose-coupling`

---

## RULE-009 — Logging strutturato

**Descrizione**: Usare logging strutturato con livelli appropriati. Ogni log deve includere contesto sufficiente per il debugging (correlation ID, timestamp, operazione, risultato). Non loggare dati sensibili.

**Perché**: I log sono essenziali per il debugging in produzione, il monitoraggio, e l'audit. Log strutturati sono interrogabili e aggregabili.

**Eccezioni**:
- Ambienti di test dove il logging può essere soppresso
- Loop ad alta frequenza dove il logging degraderebbe le performance

**Priorità**: 🟡 MEDIUM

**Derivato da**: `logging`, `observability`, `debugging`, `monitoring`

---

## RULE-010 — YAGNI (You Aren't Gonna Need It)

**Descrizione**: Non implementare funzionalità che non sono necessarie ora. Non aggiungere astrazioni, parametri di configurazione, o flessibilità per requisiti futuri ipotetici.

**Perché**: Il codice non necessario aggiunge complessità, costo di manutenzione, e potenziali bug senza fornire valore. È più facile aggiungere dopo che rimuovere.

**Eccezioni**:
- Punti di estensione ben definiti richiesti dall'architettura (es. plugin system)
- Requisiti futuri certi e documentati (non ipotetici)
- Standard di sicurezza o compliance che richiedono determinate capacità

**Priorità**: 🟡 MEDIUM

**Derivato da**: `yagni`, `simplicity`, `lean-development`

---

## RULE-011 — Composizione sopra ereditarietà

**Descrizione**: Preferire la composizione di oggetti all'ereditarietà di classi. Usare interfacce e delegazione invece di gerarchie profonde.

**Perché**: La composizione è più flessibile, evita il fragile base class problem, e permette di cambiare comportamento a runtime. L'ereditarietà crea accoppiamento forte.

**Eccezioni**:
- Quando c'è una chiara relazione "is-a" stabile
- Framework che richiedono ereditarietà (ma valuta alternative)
- Pattern Template Method dove l'ereditarietà è l'implementazione canonica

**Priorità**: 🟠 HIGH

**Derivato da**: `composition-over-inheritance`, `design-patterns`, `flexibility`

---

## RULE-012 — Separazione dei livelli di astrazione

**Descrizione**: Ogni funzione o classe deve operare a un singolo livello di astrazione. Non mescolare dettagli di basso livello con logica di alto livello nella stessa funzione.

**Perché**: Mescolare livelli di astrazione rende il codice difficile da leggere e capire. Il lettore deve continuamente saltare tra "cosa fa" e "come lo fa".

**Eccezioni**:
- Funzioni di orchestrazione il cui scopo è proprio coordinare diversi livelli
- Codice di sistema molto performance-critical

**Priorità**: 🟡 MEDIUM

**Derivato da**: `abstraction-levels`, `clean-code`, `readability`

---

## Indice per priorità

| Priorità | Regole |
|----------|--------|
| 🔴 CRITICAL | RULE-001, RULE-002, RULE-003, RULE-004, RULE-005, RULE-006 |
| 🟠 HIGH | RULE-007, RULE-008, RULE-011 |
| 🟡 MEDIUM | RULE-009, RULE-010, RULE-012 |
| 🟢 LOW | (nessuna) |

---

*Regole generate dalla Knowledge Base. Si espandono con ogni nuovo libro elaborato.*
