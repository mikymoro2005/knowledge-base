# Database Migrations

> **Categoria**: methodology
> **Priorita**: CRITICAL
> **ID Grafo**: `database-migrations`

---

## Descrizione

Le migrazioni del database sono modifiche incrementali e versionate allo schema del database, applicate in modo controllato e automatico. Ogni migrazione e un piccolo cambiamento (aggiungere una colonna, creare una tabella) con una controparte "up" (applica) e "down" (rollback). Le migrazioni vengono eseguite automaticamente come parte della deployment pipeline. Il pattern Expand/Contract e fondamentale per la Continuous Delivery: prima si espande lo schema per supportare sia la vecchia che la nuova versione del codice, poi si migrano i dati, si deploya la nuova versione e infine si rimuovono le parti obsolete. Questo garantisce backward-compatibility: il vecchio codice deve continuare a funzionare durante la migrazione.

## Quando usarlo

- In ogni applicazione che utilizza un database relazionale con schema gestito
- Quando si adotta Continuous Delivery e si rilasciano modifiche al database frequentemente
- In team dove piu sviluppatori modificano lo stesso schema del database
- Per garantire che ogni modifica al database sia tracciata, verificata e ripetibile
- In contesti con ambienti multipli (dev, staging, produzione) che devono avere schemi sincronizzati
- Quando si richiede la possibilita di rollback delle modifiche al database

## Quando NON usarlo

- In database NoSQL schema-less (MongoDB, DynamoDB) dove lo schema e gestito dall'applicazione
- In progetti con un unico sviluppatore e modifiche minime al database
- In ambienti dove l'accesso al database di produzione e strettamente controllato e non automatizzabile
- Per dati puramente transienti (cache, code di messaggi) senza schema definito
- In sistemi legacy dove lo schema e gestito da un DBA centralizzato con processi separati
- Per applicazioni prototipo dove la persistenza non e ancora stabile

## Vantaggi

- Tracciabilita: ogni modifica allo schema e registrata e versionata nel repository
- Automazione: le migrazioni si eseguono automaticamente nella pipeline di deploy
- Ripetibilita: lo stesso schema puo essere riprodotto su qualsiasi ambiente
- Rollback controllato: ogni migrazione ha una controparte down per tornare indietro
- Collaborazione: il team lavora sulle stesse migrazioni versionate senza conflitti
- Audit: chi ha fatto cosa e quando sullo schema del database

## Svantaggi

- Complessita aggiuntiva: le migrazioni devono essere scritte e testate come il codice
- Rischio di errori: una migrazione mal scritta puo bloccare il deploy o corrompere dati
- Migrazioni lunghe: tabelle grandi richiedono migrazioni che possono durare ore
- Lock e blocchi: alcune migrazioni (ALTER TABLE) possono bloccare scritture e letture
- Gestione degli errori: migrazioni fallite a meta possono lasciare lo schema in uno stato inconsistente
- Dipendenza dall'ordine: migrazioni concorrenti in team possono creare conflitti di sequenza

## Regole

1. Ogni migrazione deve avere una versione unica e incrementale (timestamp o sequenziale)
2. Ogni migrazione deve avere una operazione "up" (applica) e una "down" (rollback)
3. Le migrazioni devono essere backward-compatible: il vecchio codice deve funzionare durante la migrazione
4. Le migrazioni sono eseguite automaticamente come parte della deployment pipeline
5. Non si modificano mai migrazioni gia rilasciate in produzione (solo nuove migrazioni correttive)

## Best Practices

- Usare il pattern Expand/Contract: aggiungere colonne prima, deployare il nuovo codice, rimuovere colonne vecchie dopo
- Versionare le migrazioni con timestamp (YYYYMMDDHHMMSS) per evitare conflitti di sequenza
- Testare le migrazioni su un clone del database di produzione prima di applicarle
- Mantenere le migrazioni piccole e focalizzate su un singolo cambiamento
- Evitare migrazioni che bloccano la tabella per tabelle grandi (usare pt-online-schema-change o gh-ost)
- Implementare health check che verificano lo stato delle migrazioni prima del deploy

## Errori comuni

- Modificare una migrazione gia applicata in produzione invece di crearne una nuova
- Scrivere migrazioni down che non ripristinano esattamente lo stato originale
- Aggiungere vincoli NOT NULL su colonne nuove senza valori di default
- Eseguire migrazioni che bloccano la tabella in produzione durante l'orario di picco
- Non testare il rollback delle migrazioni prima del deploy in produzione
- Dimenticare di aggiornare le migrazioni nei file di seed per gli ambienti di sviluppo

## Esempi

### ✅ Buon esempio

```sql
-- migrations/V20260629120000__add_email_verified_column.sql
-- Up: Espansione dello schema - aggiunge colonna senza rompere il vecchio codice
-- Up migration
ALTER TABLE users ADD COLUMN email_verified BOOLEAN DEFAULT FALSE;

-- La colonna e aggiunta con DEFAULT FALSE:
-- - Il vecchio codice non conosce la colonna, ma l'ignora
-- - Il nuovo codice puo usare la colonna per la verifica email
-- - Dopo il deploy del nuovo codice, una migrazione successiva potra rendere la colonna NOT NULL
```

```sql
-- migrations/V20260629120000__add_email_verified_column.sql
-- Down migration
ALTER TABLE users DROP COLUMN email_verified;
```

Migrazione che segue il pattern Expand: aggiunge una colonna con valore di default, permettendo al vecchio codice di continuare a funzionare. Il down ripristina esattamente lo stato precedente.

### ❌ Cattivo esempio

```sql
-- migrations/V20260629120000__alter_users.sql
-- Up: Modifica non backward-compatible
ALTER TABLE users
  DROP COLUMN username,  -- Rimuove colonna usata dal vecchio codice!
  ADD COLUMN email_verified BOOLEAN NOT NULL;  -- NOT NULL senza default blocca le righe esistenti

-- Questa migrazione:
-- 1. Rimuove username, che il vecchio codice in fase di rollback si aspetta di trovare
-- 2. Aggiunge email_verified NOT NULL senza default, causando errore su righe esistenti
-- 3. In unica migrazione fa troppe modifiche, rendendo il rollback complesso
```

```sql
-- Down migration
ALTER TABLE users
  ADD COLUMN username VARCHAR(255),
  DROP COLUMN email_verified;
```

Migrazione che rimuove una colonna usata dal vecchio codice (non backward-compatible) e aggiunge un vincolo NOT NULL senza default che fallira sulle righe esistenti con valori NULL.

## Checklist

- [ ] Ogni migrazione ha una versione unica e una coppia up/down completa
- [ ] Le migrazioni sono backward-compatible con la versione corrente del codice in produzione
- [ ] Il pattern Expand/Contract e seguito per modifiche non backward-compatible
- [ ] Il rollback delle migrazioni e stato testato su un clone della produzione
- [ ] Le migrazioni sono piccole e focalizzate su un singolo cambiamento
- [ ] I lock di tabella durante le migrazioni sono gestiti (uso di online schema change)
- [ ] Le migrazioni sono eseguite automaticamente nella deployment pipeline
- [ ] Esiste una procedura documentata per gestire migrazioni fallite

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Continuous Delivery](continuous-delivery.md) | prerequisite | Le migrazioni DB sono necessarie per rilasci CD senza downtime |
| [Deployment Pipeline](deployment-pipeline.md) | parte di | Le migrazioni vengono eseguite come stage della pipeline |
| [Configuration Management](configuration-management.md) | parte di | Le migrazioni sono configurazioni versionate nel repository |
| [Blue-Green Deployment](blue-green-deployment.md) | prerequisite | Migrazioni backward-compatible sono necessarie per Blue-Green |
| [Zero-Downtime Deployment](zero-downtime-deployment.md) | prerequisite | Le migrazioni backward-compatible abilitano lo zero-downtime |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Continuous Delivery (Humble & Farley, 2010) | 8 | p. 181-210 | Gestione delle migrazioni del database e pattern Expand/Contract |
| Continuous Delivery (Humble & Farley, 2010) | 10 | p. 241-260 | Strategie di migrazione per rilasci zero-downtime |
| Continuous Delivery (Humble & Farley, 2010) | 2 | p. 31-56 | Principi di configuration management applicati ai dati |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
