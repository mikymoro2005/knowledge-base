# Continuous Delivery

> **Categoria**: methodology
> **Priorità**: CRITICAL
> **ID Grafo**: `continuous-delivery`

---

## Descrizione

Continuous Delivery (CD) e la pratica di mantenere il software sempre in uno stato rilasciabile. Ogni modifica viene convalidata attraverso una pipeline automatizzata che verifica la qualita del prodotto. L'artefatto viene costruito una sola volta e distribuito attraverso tutti gli ambienti. "The pattern through which we achieve this is called the deployment pipeline." A differenza del Continuous Deployment, la Continuous Delivery richiede solo un click per rilasciare in produzione, mentre il Continuous Deployment automatizza anche il rilascio finale.

## Quando usarlo

- In progetti software che richiedono rilasci frequenti e affidabili
- Quando si lavora con team di sviluppo che integrano il codice piu volte al giorno
- In contesti dove il time-to-market e un fattore critico
- Quando si vuole ridurre il rischio associato ai rilasci in produzione
- In organizzazioni che adottano pratiche agili e DevOps
- Quando il feedback rapido sulle modifiche e essenziale per la qualita

## Quando NON usarlo

- In progetti con requisiti normativi che impongono freeze periodici e approvazioni manuali obbligatorie
- In ambienti dove il costo dell'infrastruttura di automazione supera i benefici (es. prototipi monouso)
- Quando il team non ha la maturita tecnica per mantenere una pipeline automatizzata
- In sistemi legacy monolithic con processi di deploy manuali e lunghi, senza un piano di refactoring graduale
- Quando il prodotto e in fase di definizione e i requisiti cambiano radicalmente ogni giorno

## Vantaggi

- Riduzione del rischio di rilascio: ogni modifica e piccola e testata
- Time-to-market ridotto: rilascio a richiesta, non a date prestabilite
- Feedback rapido: problemi rilevati subito dopo il commit
- Qualita del software migliorata: pipeline automatizzata impone standard
- Morale del team piu alto: rilasci meno dolorosi e piu frequenti
- Tracciabilita completa: ogni modifica e collegata al suo impatto

## Svantaggi

- Investimento iniziale significativo in automazione e infrastruttura
- Curva di apprendimento per il team (strumenti, pipeline, automazione)
- Costo di manutenzione della pipeline e dei test automatizzati
- Resistenza culturale in organizzazioni abituate a rilasci manuali
- Complessita aggiuntiva per gestire configurazioni multi-ambiente

## Regole

1. Il software deve essere sempre in uno stato rilasciabile, indipendentemente dal giorno o dall'ora
2. Ogni commit deve innescare la pipeline automatizzata completa
3. Un build rotto ha la massima priorita e deve essere riparato immediatamente
4. Lo stesso artefatto binario deve viaggiare dalla build fino alla produzione
5. Le configurazioni specifiche dell'ambiente devono essere esterne all'artefatto

## Best Practices

- Automatizzare tutto cio che puo essere automatizzato nella pipeline di delivery
- Mantenere la pipeline veloce: la fase di commit deve durare meno di 10 minuti
- Versionare ogni cosa: codice, configurazioni, script di database, definizioni di infrastruttura
- Usare feature toggles per disaccoppiare deploy da rilascio di funzionalita
- Implementare ambienti identici tra sviluppo, staging e produzione
- Eseguire test di accettazione automatici in parallelo per ridurre i tempi

## Errori comuni

- Mantenere ambienti diversi tra loro, causando bug che appaiono solo in produzione
- Ricostruire i binari per ogni ambiente, invalidando la ripetibilita dei test
- Avere una pipeline troppo lenta che scoraggia i commit frequenti
- Confondere Continuous Delivery con Continuous Deployment e implementare rilasci automatici senza preparazione
- Saltare la fase di capacity testing e scoprire problemi di performance solo in produzione

## Esempi

### &#x2705; Buon esempio

```yaml
# pipeline/.gitlab-ci.yml - Pipeline CD che costruisce una volta e deploya su piu ambienti
stages:
  - commit
  - acceptance
  - capacity
  - release

variables:
  ARTIFACT_NAME: "myapp-${CI_COMMIT_SHA}.jar"

build:
  stage: commit
  script:
    - mvn clean package
    - cp target/*.jar ${ARTIFACT_NAME}
  artifacts:
    paths:
      - ${ARTIFACT_NAME}

deploy-staging:
  stage: acceptance
  script:
    - scp ${ARTIFACT_NAME} user@staging:/opt/app/app.jar
    - ssh user@staging "sudo systemctl restart myapp"
  needs: [build]

deploy-production:
  stage: release
  script:
    - scp ${ARTIFACT_NAME} user@prod:/opt/app/app.jar
    - ssh user@prod "sudo systemctl restart myapp"
  needs: [acceptance, capacity]
  when: manual
```

Pipeline che costruisce una volta sola e promuove lo stesso artefatto attraverso gli ambienti, con approvazione manuale per la produzione.

### &#x274C; Cattivo esempio

```yaml
# pipeline/.gitlab-ci.yml - Pipeline che ricostruisce per ogni ambiente
stages:
  - build-dev
  - build-staging
  - build-prod

build-dev:
  stage: build-dev
  script:
    - mvn clean package -Denv=dev

build-staging:
  stage: build-staging
  script:
    - mvn clean package -Denv=staging

build-prod:
  stage: build-prod
  script:
    - mvn clean package -Denv=production
```

Pipeline che ricostruisce i binari per ogni ambiente, violando il principio "build once, deploy many times". I test eseguiti su staging non convalidano lo stesso artefatto che andrà in produzione.

## Checklist

- [ ] La pipeline automatizzata copre tutti gli stage necessari (commit, acceptance, capacity, release)
- [ ] Lo stesso artefatto binario viene usato dalla build fino alla produzione
- [ ] Le configurazioni ambiente-specifiche sono esterne al binario
- [ ] I test automatizzati sono affidabili e non flaky
- [ ] Il team ha definito chi puo approvare il rilascio in produzione (four-eyes principle)
- [ ] Esiste un meccanismo di rollback rapido
- [ ] La pipeline completa puo essere eseguita in meno di un'ora
- [ ] Le metriche di cycle time sono monitorate e migliorate attivamente

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Deployment Pipeline](deployment-pipeline.md) | parte di | La CD si realizza attraverso la deployment pipeline |
| [Continuous Integration](continuous-integration.md) | prerequisite | La CI e prerequisito fondamentale per la CD |
| [Configuration Management](configuration-management.md) | prerequisite | La gestione della configurazione abilita la CD |
| [Blue-Green Deployment](blue-green-deployment.md) | implementa | Pattern di deploy che supporta la CD |
| [Zero-Downtime Deployment](zero-downtime-deployment.md) | estende | La CD abilita deploy senza interruzione di servizio |
| [Continuous Deployment](/root/knowledge-base/knowledge/methodology/continuous-deployment.md) | distinto da | CD e readiness al rilascio, Continuous Deployment e rilascio automatico |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Continuous Delivery (Humble & Farley, 2010) | 1 | p. 1-30 | Introduzione alla Continuous Delivery e deployment pipeline |
| Continuous Delivery (Humble & Farley, 2010) | 2 | p. 31-56 | Il principio di automazione del rilascio |
| Continuous Delivery (Humble & Farley, 2010) | 3 | p. 57-80 | Differenza tra CD e Continuous Deployment |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
