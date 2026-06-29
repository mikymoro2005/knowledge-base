# Deployment Pipeline

> **Categoria**: methodology
> **Priorita**: CRITICAL
> **ID Grafo**: `deployment-pipeline`

---

## Descrizione

La Deployment Pipeline e la manifestazione automatizzata del processo di delivery del software. Ogni commit attraversa una serie di stage, ciascuno dei quali funge da gate di qualita. Gli stage principali sono: Commit (compilazione, test unitari, analisi del codice), Acceptance Test (test funzionali automatizzati), Capacity Test (test di performance), Manual Approval (revisione e approvazione) e Release (deploy in produzione). Gli artefatti passano da uno stage all'altro solo se superano i controlli. Le metriche chiave includono il cycle time e il lead time.

## Quando usarlo

- In ogni team che adotta Continuous Delivery o Continuous Deployment
- Quando si vuole garantire che ogni modifica superi controlli di qualita standardizzati
- In contesti dove la tracciabilita delle modifiche e dei test e richiesta (audit, compliance)
- Quando il team ha bisogno di feedback rapido sull'impatto delle modifiche
- Per progetti con piu ambienti (dev, staging, produzione) tra cui promuovere artefatti

## Quando NON usarlo

- In progetti sperimentali o prototipi dove la velocita di esecuzione supera la necessita di qualita
- Quando il team non ha risorse per creare e mantenere l'automazione della pipeline
- In ambienti con processi normativi che richiedono bypass manuali non automatizzabili
- Quando la pipeline diventa un collo di bottiglia piu lungo del ciclo di sviluppo stesso
- Per software embedded con processi di deploy hardware-specifici non standardizzabili

## Vantaggi

- Qualita consistente: ogni modifica segue lo stesso processo di validazione
- Feedback immediato: problemi identificati nello stage di commit prima di procedere
- Visibilita dello stato: dashboard mostra la salute della pipeline e dei rilasci
- Riduzione del rischio: modifiche piccole e validate progressivamente
- Ripetibilita: la pipeline e definita come codice, eliminando errori umani
- Cycle time ridotto: automazione accelera le fasi di test e rilascio

## Svantaggi

- Complessita di implementazione: richiede competenze in automazione e infrastruttura
- Costi di infrastruttura: agenti di build, ambienti di test, storage per artefatti
- Manutenzione continua: test flaky, dipendenze obsolete, aggiornamenti degli strumenti
- Falso senso di sicurezza: test insufficienti o mal scritti possono passare inosservati
- Rigidita: pipeline troppo rigide possono ostacolare l'innovazione

## Regole

1. Ogni stage deve produrre un superamento o fallimento chiaro e deterministico
2. Un fallimento in qualsiasi stage blocca la promozione dell'artefatto allo stage successivo
3. Il cycle time deve essere misurato e ottimizzato continuamente
4. Gli stage veloci devono essere eseguiti prima degli stage lenti
5. L'artefatto promosso deve essere sempre lo stesso, dalla build iniziale al rilascio

## Best Practices

- Mantenere lo stage di commit veloce (meno di 10 minuti) per feedback immediato
- Parallelizzare gli acceptance test per ridurre il tempo complessivo
- Implementare test indipendenti e non flaky per evitare falsi positivi
- Usare artefatti immutabili e versionati per garantire la riproducibilita
- Monitorare le metriche della pipeline: durata, tasso di fallimento, cycle time
- Avere un approccio "stop the line": build rotta = priorita massima

## Errori comuni

- Avere stage di test troppo lenti che scoraggiano i commit frequenti
- Test flaky che minano la fiducia nella pipeline e vengono ignorati
- Mescolare stage che modificano lo stato condiviso, causando interferenze
- Promuovere artefatti ricostruiti invece dello stesso binario passato tra gli stage
- Non avere un modo rapido per rollare un rilascio in caso di problemi in produzione

## Esempi

### ✅ Buon esempio

```yaml
# deployment-pipeline.yml - Pipeline ben strutturata
stages:
  - commit:
      tasks:
        - compile
        - unit-test
        - code-analysis
      timeout: 10m
      gate: blocking
  - acceptance:
      tasks:
        - functional-test
        - integration-test
      timeout: 30m
      gate: blocking
      parallel: 4
  - capacity:
      tasks:
        - load-test
        - stress-test
      timeout: 45m
      gate: non-blocking
  - manual:
      tasks:
        - approval
      approvers: ["tech-lead", "qa-lead"]
      gate: blocking
  - release:
      tasks:
        - deploy-production
      rollback: automated
```

Pipeline con stage progressivi, timeout definiti, parallelizzazione e gate di qualita.

### ❌ Cattivo esempio

```yaml
# deployment-pipeline.yml - Pipeline monolitica
stages:
  - everything:
      tasks:
        - compile
        - unit-test
        - code-analysis
        - functional-test
        - integration-test
        - load-test
        - deploy-production
      timeout: 120m
      gate: blocking
```

Pipeline monolitica senza separazione degli stage. Se un test unitario fallisce dopo 30 minuti di test funzionali, tutto il tempo e sprecato. Non c'e visibilita su quale fase ha fallito e non e possibile promuovere artefatti in modo selettivo.

## Checklist

- [ ] Ogni stage della pipeline ha un gate di qualita chiaro e deterministico
- [ ] Lo stage di commit dura meno di 10 minuti
- [ ] I test sono indipendenti e parallellizzabili
- [ ] Gli artefatti sono immutabili e versionati
- [ ] Esiste un meccanismo di rollback automatizzato per ogni rilascio
- [ ] Le metriche di cycle time e lead time sono monitorate
- [ ] La pipeline e definita come codice (pipeline-as-code)
- [ ] I fallimenti generano alert immediati al team responsabile

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Continuous Delivery](continuous-delivery.md) | parte di | La pipeline e lo strumento per realizzare la CD |
| [Continuous Integration](continuous-integration.md) | prerequisite | La CI alimenta il primo stage della pipeline |
| [Configuration Management](configuration-management.md) | prerequisite | CM fornisce gli artefatti e le configurazioni alla pipeline |
| [Infrastructure as Code](infrastructure-as-code.md) | prerequisite | IaC definisce gli ambienti in cui la pipeline deploya |
| [Blue-Green Deployment](blue-green-deployment.md) | implementa | Pattern di rilascio usato nello stage finale della pipeline |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Continuous Delivery (Humble & Farley, 2010) | 3 | p. 57-80 | Definizione e architettura della deployment pipeline |
| Continuous Delivery (Humble & Farley, 2010) | 4 | p. 81-110 | Stage della pipeline e strategie di implementazione |
| Continuous Delivery (Humble & Farley, 2010) | 5 | p. 111-140 | Gestione degli artefatti e promozione tra stage |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
