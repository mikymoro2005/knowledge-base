# Zero-Downtime Deployment

> **Categoria**: methodology
> **Priorita**: HIGH
> **ID Grafo**: `zero-downtime-deployment`

---

## Descrizione

Zero-Downtime Deployment e l'insieme di tecniche e pattern che permettono di deployare una nuova versione del software senza interrompere il servizio per gli utenti. Le tecniche principali includono: Blue-Green Deployment (due ambienti di produzione con switch del router), Canary Releases (rilascio progressivo a una percentuale di utenti), Rolling Updates (sostituzione graduale delle istanze) e Feature Toggles (attivazione delle funzionalita senza deploy). I prerequisiti fondamentali sono: migrazioni del database backward-compatible, API backward-compatible, sessioni esternalizzate e capacita di rollback istantaneo. L'obiettivo e eliminare la finestra di manutenzione e rendere il deploy un evento non disruptivo.

## Quando usarlo

- In applicazioni web e servizi con requisiti di alta disponibilita (SLA > 99.9%)
- Quando il downtime comporta perdita di revenue, fiducia degli utenti o violazione di contratti
- In contesti Continuous Delivery con rilasci frequenti (piu volte al giorno/settimana)
- Per servizi critici dove qualsiasi interruzione ha impatto sul business
- In architetture a microservizi dove diversi servizi vengono deployati indipendentemente
- Quando il team opera in fusi orari diversi e non puo coordinare finestre di manutenzione

## Quando NON usarlo

- In applicazioni monolitiche senza sessioni esternalizzate e senza backward compatibility delle API
- In sistemi con database che richiedono migrazioni breaking non separabili
- Per servizi batch notturni o job schedulati che non servono utenti in tempo reale
- In ambienti con risorse limitate che non permettono di mantenere istanze ridondanti
- Per applicazioni embedded o firmware dove lo swap richiede riavvio hardware
- Quando il costo dell'infrastruttura necessaria (duplicazione, load balancer) supera il costo del downtime

## Vantaggi

- Nessuna interruzione del servizio durante il deploy: utenti non impattati
- Rilasci frequenti senza bisogno di finestre di manutenzione (rilascio in orario di lavoro)
- Rollback rapido e sicuro in caso di problemi post-deploy
- Riduzione dell'ansia del team: il deploy non e piu un evento rischioso
- Possibilita di testare la nuova versione in produzione con traffico limitato (canary)
- Migliore esperienza utente: nessun downtime, nessuna schermata di manutenzione

## Svantaggi

- Complessita architetturale: richiede API backward-compatibili, sessioni esternalizzate, DB backward-compatibili
- Costo infrastrutturale: ambienti duplicati (Blue-Green) o buffer di capacita (rolling update)
- Complessita di debugging: traffico su due versioni diverse complica la diagnosi dei problemi
- Gestione dello stato: dati transazionali, sessioni e cache devono essere gestiti durante lo switch
- Necessita di monitoraggio avanzato: health check, metriche di errore, alerting in tempo reale
- Testing piu complesso: le interazioni tra versioni diverse durante la migrazione vanno testate

## Regole

1. Le migrazioni del database devono essere backward-compatible (Expand/Contract pattern)
2. Le API devono essere backward-compatible per tutta la durata della migrazione
3. Le sessioni utente devono essere esternalizzate dal processo applicativo (es. Redis)
4. Ogni rilascio deve avere un meccanismo di rollback immediato
5. Il traffico deve poter essere gradualmente trasferito e monitorato

## Best Practices

- Preferire Blue-Green per deployment semplici e Canary per deployment ad alto rischio
- Implementare health check sofisticati che verificano non solo l'avvio ma la funzionalita dell'app
- Usare feature toggles per disaccoppiare il deploy dal rilascio delle funzionalita
- Monitorare error rate, latenza e throughput durante e dopo il deploy
- Automatizzare il rollback in base a soglie di errore predefinite
- Testare regolarmente la procedura di rollback per garantirne l'efficacia
- Mantenere il database backward-compatible per almeno un ciclo di rilascio

## Errori comuni

- Deployare con migrazioni del database non backward-compatible che rompono il vecchio codice
- Non esternalizzare le sessioni, causando perdita di sessione durante lo switch di ambiente
- Non testare il rollback e scoprire che non funziona quando serve
- Avere health check superficiali che non rilevano problemi reali dell'applicazione
- Cambiare contratti API tra versioni senza versionamento o compatibilita
- Eseguire modifiche al database che richiedono lock di tabella bloccando le operazioni correnti

## Esempi

### ✅ Buon esempio

```yaml
# deploy-zero-downtime.yml - Pipeline di zero-downtime deployment
stages:
  - migrate-db:
      script:
        - liquibase update --changelog-file=db/changelog.sql
      # Migrazione backward-compatible: solo aggiunta di colonne/tabelle
      # Nessuna modifica breaking durante il deploy
      rollback: liquibase rollback --count=1

  - deploy-green:
      script:
        - kubectl apply -f k8s/green-deployment.yaml
        - kubectl rollout status deployment/myapp-green
      # Health check approfondito prima di switchare il traffico
      - curl -f http://green-svc:8080/health/readiness
      - curl -f http://green-svc:8080/health/dependencies

  - switch-traffic:
      script:
        - kubectl patch service myapp -p '{"spec":{"selector":{"version":"green"}}}'
      # Rollback: basta commutare il selettore su blue
      rollback: kubectl patch service myapp -p '{"spec":{"selector":{"version":"blue"}}}'

  - smoke-tests:
      script:
        - curl -f http://myapp.example.com/health
        - echo "Deploy zero-downtime completato"
```

Pipeline che esegue migrazioni backward-compatible, deploya il nuovo ambiente, commuta il traffico con rollback immediato e verifica con smoke test.

### ❌ Cattivo esempio

```bash
# deploy-downtime.sh - Deploy che causa downtime
#!/bin/bash

echo "Inizio deploy con downtime..."

# 1. Ferma il servizio corrente
systemctl stop myapp                          # <-- Downtime inizia qui

# 2. Esegue migrazione del database non backward-compatible
psql -d myapp -f "ALTER TABLE users RENAME username TO user_login;"  # <-- Breaking change!

# 3. Deploya la nuova versione
cp /tmp/new-app.jar /opt/myapp/app.jar
systemctl start myapp                         # <-- Se fallisce, servizio fermo

# 4. Se il deploy fallisce, il servizio e fermo e il rollback e complesso
echo "Deploy completato"
```

Script di deploy che ferma il servizio, esegue migrazioni breaking che rendono impossibile il rollback senza perdita di dati e non ha alcuna ridondanza per mantenere il servizio attivo durante il deploy.

## Checklist

- [ ] Le migrazioni del database seguono il pattern Expand/Contract
- [ ] Le API sono backward-compatible con la versione corrente
- [ ] Le sessioni utente sono esternalizzate (Redis, database esterno)
- [ ] Esiste un meccanismo di rollback testato e funzionante
- [ ] Health check approfonditi verificano prontezza e dipendenze
- [ ] Il monitoring e configurato con alert su error rate e latenza
- [ ] La procedura di rollback e automatizzata (non manuale)
- [ ] Il team ha testato l'intero processo (deploy + rollback) su staging

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Blue-Green Deployment](blue-green-deployment.md) | implementa | Tecnica principale per zero-downtime deployment |
| [Continuous Delivery](continuous-delivery.md) | prerequisite | La CD abilita rilasci frequenti che richiedono zero-downtime |
| [Deployment Pipeline](deployment-pipeline.md) | parte di | La pipeline automatizza il processo di zero-downtime deployment |
| [Database Migrations](database-migrations.md) | prerequisite | Migrazioni backward-compatible sono necessarie per zero-downtime |
| [Infrastructure as Code](infrastructure-as-code.md) | prerequisite | IaC permette di gestire gli ambienti per deploy senza downtime |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Continuous Delivery (Humble & Farley, 2010) | 8 | p. 181-210 | Strategie di zero-downtime deployment e Blue-Green |
| Continuous Delivery (Humble & Farley, 2010) | 10 | p. 241-260 | Canary releases, rolling updates e gestione del traffico |
| Continuous Delivery (Humble & Farley, 2010) | 11 | p. 261-280 | Feature toggles e strategie di attivazione |
| Continuous Delivery (Humble & Farley, 2010) | 5 | p. 111-140 | Gestione degli artefatti e release management |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
