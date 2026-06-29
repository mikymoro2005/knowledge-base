# Configuration Management

> **Categoria**: methodology
> **Priorita**: CRITICAL
> **ID Grafo**: `configuration-management`

---

## Descrizione

Configuration Management e la pratica di tenere tutto sotto controllo di versione: codice, configurazioni, script di database, definizioni di infrastruttura, test, documentazione. Il repository e la singola fonte di verita (single source of truth). I binari non devono mai essere ricostruiti tra ambienti diversi: lo stesso artefatto compilato una volta viaggia da sviluppo a produzione. Le configurazioni specifiche dell'ambiente sono esterne all'artefatto e iniettate al momento del deploy. "You should be able to completely recreate your production environment from scratch."

## Quando usarlo

- In ogni progetto software dove la riproducibilita degli ambienti e importante
- Quando si vuole eliminare il "funziona sulla mia macchina" come scusa
- In contesti con piu ambienti (dev, staging, QA, produzione) da mantenere allineati
- Per soddisfare requisiti di audit e compliance (tracciabilita delle modifiche)
- Come fondamento per Continuous Delivery e Infrastructure as Code

## Quando NON usarlo

- In progetti sperimentali con vita breve dove il costo di versionare tutto supera il beneficio
- In ambienti dove non esiste controllo di versione e la migrazione sarebbe troppo costosa
- Per configurazioni che contengono segreti e credenziali (usare vault separati)
- In contesti dove il team non ha la disciplina per mantenere il repository sincronizzato con la realta
- Per progetti legacy dove la produzione non puo essere ricreata fedelmente

## Vantaggi

- Riproducibilita completa: qualsiasi ambiente puo essere ricostruito dal repository
- Tracciabilita: ogni modifica e attribuibile a un commit con autore e data
- Audit trail completo: chi ha cambiato cosa, quando e perche
- Rollback semplificato: tornare a una versione precedente della configurazione
- Collaborazione: il team lavora sullo stesso set di configurazioni versionate
- Riduzione degli errori umani: niente modifiche manuali sui server

## Svantaggi

- Curva di apprendimento per strumenti di configuration management (Ansible, Terraform, etc.)
- Complessita nella gestione dei segreti (password, chiavi API) che non possono essere nel repository
- Overhead iniziale per versionare tutto e strutturare correttamente il repository
- Necessita di review delle modifiche alle configurazioni come per il codice
- Possibile duplicazione tra configurazioni di ambiente diversi

## Regole

1. Tutto nel repository: codice, configurazioni, script DB, definizioni infrastruttura, documentazione
2. Mai ricostruire un binario: lo stesso artefatto viaggia dalla build alla produzione
3. Le configurazioni ambiente-specifiche devono essere esterne all'artefatto
4. I segreti non devono mai essere committati nel repository
5. L'ambiente di produzione deve essere ricreabile da zero partendo dal repository

## Best Practices

- Usare un repository monolitico (monorepo) o multi-repo con dipendenze ben gestite
- Separare il codice dalle configurazioni usando variabili d'ambiente o file esterni
- Versionare i tool e le loro versioni (es. .tool-versions, .nvmrc)
- Implementare code review per ogni modifica alla configurazione
- Etichettare ogni rilascio con un tag nel repository
- Automatizzare la generazione degli ambienti con script versionati
- Mantenere un inventario di tutte le dipendenze e le loro versioni

## Errori comuni

- Tenere le configurazioni di produzione solo nella mente degli amministratori di sistema
- Avere differenze non documentate tra ambienti (dev vs produzione)
- Modificare manualmente la configurazione su un server senza aggiornare il repository
- Committare password, chiavi API o certificati nel repository
- Ricostruire i binari per ogni ambiente introducendo inconsistenze
- Non versionare gli script di migrazione del database

## Esempi

### ✅ Buon esempio

```yaml
# config/application.yml - Configurazione esterna all'artefatto
server:
  port: ${PORT:8080}

database:
  url: ${DB_URL}
  username: ${DB_USERNAME}
  password: ${DB_PASSWORD}

logging:
  level: ${LOG_LEVEL:info}
```

Configurazione che usa variabili d'ambiente per valori specifici dell'ambiente. Lo stesso artefatto binario viene distribuito ovunque; l'ambiente fornisce i valori corretti.

### ❌ Cattivo esempio

```yaml
# config/application.yml - Configurazione hard-coded per ambiente
server:
  port: 8080

database:
  url: "jdbc:postgresql://localhost:5432/mydb"
  username: "dev_user"
  password: "dev_password"

---
spring:
  profiles: production
database:
  url: "jdbc:postgresql://prod-db:5432/mydb"
  username: "prod_user"
  password: "super_secret_password"
```

Configurazione che contiene credenziali e valori ambiente-specifici hard-coded nel binario. Ogni ambiente richiede una build diversa, violando il principio "build once, deploy many times". Le password sono esposte nel repository.

## Checklist

- [ ] L'intero sistema e ricostruibile dal repository (codice + configurazioni + infrastruttura)
- [ ] Le credenziali e i segreti sono gestiti tramite vault esterno
- [ ] Lo stesso artefatto binario viene usato in tutti gli ambienti
- [ ] Le configurazioni ambiente-specifiche sono iniettate al deploy
- [ ] Ogni modifica alle configurazioni passa attraverso code review
- [ ] I tag di versione corrispondono ai rilasci in produzione
- [ ] Gli script di migrazione database sono versionati con il codice
- [ ] Le dipendenze sono bloccate in file di lock (package-lock.json, requirements.txt, etc.)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Continuous Delivery](continuous-delivery.md) | prerequisite | CM e prerequisito fondamentale per la CD |
| [Deployment Pipeline](deployment-pipeline.md) | prerequisite | CM fornisce artefatti e configurazioni alla pipeline |
| [Infrastructure as Code](infrastructure-as-code.md) | estende | IaC e un'applicazione specifica del CM |
| [Database Migrations](database-migrations.md) | parte di | Le migrazioni DB sono parte del CM |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Continuous Delivery (Humble & Farley, 2010) | 2 | p. 31-56 | Principi di configuration management |
| Continuous Delivery (Humble & Farley, 2010) | 8 | p. 181-210 | Gestione delle configurazioni e degli ambienti |
| Continuous Delivery (Humble & Farley, 2010) | 9 | p. 211-240 | Gestione dei dati e delle configurazioni |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
