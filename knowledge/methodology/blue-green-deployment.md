# Blue-Green Deployment

> **Categoria**: methodology
> **Priorita**: HIGH
> **ID Grafo**: `blue-green-deployment`

---

## Descrizione

Blue-Green Deployment e un pattern di rilascio che utilizza due ambienti di produzione identici: Blue (quello attualmente live) e Green (quello con la nuova versione). La nuova versione viene deployata nell'ambiente Green e testata. Una volta verificata, il router viene commutato per puntare a Green, rendendolo il nuovo ambiente live. Il rollback e istantaneo: basta riconfigurare il router per puntare di nuovo a Blue. Il pattern richiede hardware duplicato e migrazioni del database backward-compatible per garantire zero downtime.

## Quando usarlo

- In applicazioni criticali dove il downtime non e accettabile
- Quando si vuole minimizzare il rischio di rilascio con rollback immediato
- In contesti dove e necessario testare la nuova versione in un ambiente di produzione-like prima del go-live
- Per servizi web che devono garantire alta disponibilita (SLA stringenti)
- In combinazione con Continuous Delivery per rilasci frequenti e sicuri

## Quando NON usarlo

- Quando il costo di mantenere due ambienti di produzione identici e proibitivo
- In applicazioni con database monolitici non backward-compatible (schema locking)
- In servizi stateful dove lo stato dell'applicazione non puo essere facilmente replicato
- Per sistemi embedded o IoT dove non esiste il concetto di routing del traffico
- Quando il processo di migrazione dei dati e lungo e non puo essere eseguito offline
- In architetture con dipendenze forti non backward-compatible tra le versioni

## Vantaggi

- Zero downtime durante il rilascio: nessuna interruzione del servizio
- Rollback istantaneo: basta un cambio di routing per tornare alla versione precedente
- Ambiente di staging identico alla produzione per test finali
- Rilasci piu frequenti e meno rischiosi grazie al safety net del rollback
- Separazione netta tra le due versioni senza interferenze

## Svantaggi

- Costo doppio dell'infrastruttura: due ambienti di produzione completi
- Complessita nella gestione delle migrazioni DB backward-compatible
- Gestione dello stato delle sessioni utente durante lo switch
- Necessita di sincronizzazione dei dati tra Blue e Green per ambienti stateful
- Il rollback potrebbe causare perdita di dati se ci sono state scritture sul DB dal nuovo ambiente
- Non tutte le applicazioni possono essere facilmente duplicate

## Regole

1. I due ambienti devono essere identici nella configurazione e capacita
2. Le migrazioni del database devono essere backward-compatible (Expand/Contract)
3. Il routing del traffico deve essere gestito da un load balancer configurabile
4. Lo switch deve essere istantaneo o quasi (few secondi)
5. L'ambiente inattivo deve rimanere disponibile per il rollback per un periodo definito

## Best Practices

- Automatizzare lo switch del router come parte della deployment pipeline
- Eseguire smoke test sull'ambiente Green prima di commutare il traffico
- Mantenere l'ambiente Blue attivo per almeno qualche ora dopo lo switch per rollback rapido
- Usare session store esternalizzato (Redis) per preservare le sessioni durante lo switch
- Implementare health check che il load balancer usa per determinare la prontezza dell'ambiente
- Testare regolarmente la procedura di rollback per garantirne l'efficacia

## Errori comuni

- Non avere il database backward-compatible, causando errori quando il vecchio codice accede allo schema
- Mantenere gli ambienti asimmetrici (configurazioni diverse tra Blue e Green)
- Non testare il rollback prima del go-live e scoprire che non funziona
- Fare lo switch durante il picco di carico senza aver testato la capacita del nuovo ambiente
- Dimenticare di sincronizzare dati volatili (sessioni, cache) tra i due ambienti

## Esempi

### ✅ Buon esempio

```bash
# deploy-blue-green.sh - Script di Blue-Green Deployment automatizzato
#!/bin/bash

COLOR=$(curl -s http://router.example.com/health | jq -r '.active_color')

if [ "$COLOR" == "blue" ]; then
  NEW_COLOR="green"
else
  NEW_COLOR="blue"
fi

echo "Deploying to $NEW_COLOR environment..."

# Deploy della nuova versione sull'ambiente inattivo
scp app.jar ${NEW_COLOR}-server:/opt/app/
ssh ${NEW_COLOR}-server "sudo systemctl restart myapp"

# Smoke test sull'ambiente inattivo
curl -f http://${NEW_COLOR}-server:8080/health || { echo "Smoke test fallito"; exit 1; }

# Switch del router
curl -X POST http://router.example.com/switch -d "color=${NEW_COLOR}" -H "Authorization: Bearer ${TOKEN}"

echo "Switch to ${NEW_COLOR} completato. Blue (/green) rimane come rollback."
```

Script che deploya la nuova versione sull'ambiente inattivo, esegue smoke test e commuta il router automaticamente.

### ❌ Cattivo esempio

```bash
# deploy-blue-green.sh - Script che NON gestisce il DB
#!/bin/bash

# Deploy senza considerare la backward compatibility del DB
echo "Deploying to green..."
kubectl apply -f k8s/green-deployment.yaml

# Switch immediato del traffico
kubectl patch service myapp -p '{"spec":{"selector":{"color":"green"}}}'

echo "Deploy completato!"
# Il vecchio Blue non ha route DB backward-compatibili:
# Se la nuova versione ha modificato lo schema, il rollback a Blue rompe tutto
```

Script che non gestisce la backward compatibility del database. Se la nuova versione modifica lo schema, un rollback a Blue causerebbe errori perche il vecchio codice non riconosce le nuove colonne/strutture.

## Checklist

- [ ] Due ambienti di produzione identici sono disponibili e sincronizzati
- [ ] Le migrazioni del database seguono il pattern Expand/Contract
- [ ] Il meccanismo di switch del router e automatizzato e testato
- [ ] La procedura di rollback e stata testata e funziona entro secondi
- [ ] Le sessioni utente sono esternalizzate (Redis, database)
- [ ] Gli health check sono configurati per il load balancer
- [ ] L'ambiente inattivo viene mantenuto per almeno 1 ora dopo lo switch
- [ ] I team operativi conoscono la procedura di rollback manuale di emergenza

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Continuous Delivery](continuous-delivery.md) | implementa | Pattern di deploy che realizza la CD |
| [Deployment Pipeline](deployment-pipeline.md) | parte di | Usato nello stage di release della pipeline |
| [Zero-Downtime Deployment](zero-downtime-deployment.md) | parte di | Blue-Green e una tecnica di zero-downtime deployment |
| [Database Migrations](database-migrations.md) | prerequisite | Le migrazioni backward-compatible sono necessarie per Blue-Green |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Continuous Delivery (Humble & Farley, 2010) | 8 | p. 181-210 | Blue-Green deployment pattern |
| Continuous Delivery (Humble & Farley, 2010) | 10 | p. 241-260 | Strategie di rilascio e gestione degli ambienti |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
