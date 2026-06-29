# Continuous Integration

> **Categoria**: methodology
> **Priorita**: CRITICAL
> **ID Grafo**: `continuous-integration`

---

## Descrizione

Continuous Integration (CI) e la pratica secondo cui ogni membro del team integra il proprio codice nel trunk principale almeno una volta al giorno. Ogni commit innesca un build automatizzato con test auto-verificanti. I fallimenti vengono riparati immediatamente, entro 10 minuti dalla scoperta. La mentalita e "stop the line": un build rotto e la priorita piu alta del team. La CI e prerequisito essenziale per la Continuous Delivery. I feature branch devono essere short-lived (meno di un giorno) per minimizzare il rischio di integrazione.

## Quando usarlo

- In ogni team di sviluppo software che lavora sullo stesso codebase
- Quando si vuole ridurre il rischio di conflitti di integrazione tra sviluppatori
- Come prerequisito per implementare la Continuous Delivery
- In progetti con piu sviluppatori che modificano aree sovrapposte del codice
- Quando la qualita del software e una priorita e il feedback rapido e essenziale
- In ambienti DevOps dove l'automazione e centrale nel processo di sviluppo

## Quando NON usarlo

- In progetti con un unico sviluppatore e modifiche poco frequenti (beneficio marginale)
- In ambienti dove non e possibile avere un build veloce e automatizzato
- Quando il team non ha la disciplina per fissare i build rotti immediatamente
- In progetti legacy senza test automatizzati, dove la CI richiederebbe un refactoring massiccio preliminare
- Quando il processo di build richiede ore e non puo essere ottimizzato

## Vantaggi

- Rilevamento immediato di errori di integrazione e conflitti
- Feedback rapido su modifiche che rompono il build o i test
- Riduzione drastica dei conflitti di merge e dei problemi di integrazione tardiva
- Visibilita continua sullo stato del progetto e della codebase
- Disciplina di commit frequenti che mantiene le modifiche piccole e gestibili
- Aumento della fiducia del team nella stabilita del codice

## Svantaggi

- Costo iniziale per configurare il server di CI e gli automated test
- Necessita di test automatizzati di qualita (test flaky minano la fiducia)
- Disciplina richiesta per fissare immediatamente i build rotti
- Possibile resistenza culturale da parte di sviluppatori abituati a branch lunghi
- Complessita nella gestione delle dipendenze e degli ambienti di build

## Regole

1. Ogni sviluppatore deve integrare nel trunk almeno una volta al giorno
2. Ogni commit deve attivare un build automatizzato con test auto-verificanti
3. Un build rotto deve essere riparato entro 10 minuti ed e la priorita massima del team
4. I feature branch devono durare meno di un giorno
5. Lo stage di commit (compile + test unitari) deve durare meno di 10 minuti

## Best Practices

- Mantenere un repository centralizzato con un unico trunk main
- Automatizzare il build in modo che sia eseguibile con un singolo comando
- Eseguire tutti i test in copie dell'ambiente di produzione
- Rendere il build autoverificante: output chiaro di successo o fallimento
- Nascondere le funzionalita incomplete dietro feature toggles invece di usare branch
- Monitorare la build dashboard e rispondere immediatamente ai fallimenti
- Celebrare i build verdi e investigare i rossi collettivamente

## Errori comuni

- Avere un build lento (oltre 10 minuti) che scoraggia i commit frequenti
- Feature branch che durano giorni o settimane, creando conflitti massicci al merge
- Ignorare build rotti o rimandarne la riparazione ("lo fixo dopo")
- Commitare codice che non compila o che rompe i test esistenti
- Non avere test automatizzati, riducendo la CI a una semplice compilazione
- Avere test flaky che vengono ignorati dal team, minando la fiducia nella CI

## Esempi

### ✅ Buon esempio

```bash
# Hook pre-commit che esegue compile e test rapidi prima del push
#!/bin/bash
echo "Esecuzione test rapidi prima del commit..."

mvn compile -q || { echo "Compilazione fallita"; exit 1; }
mvn test -q -DskipITs=true || { echo "Test unitari falliti"; exit 1; }

echo "Build locale superato. Commit autorizzato."
```

Hook pre-commit che verifica compile e test unitari prima di permettere il commit, riducendo la probabilita di rompere il build CI.

### ❌ Cattivo esempio

```bash
# Hook pre-commit che non esegue alcuna verifica
#!/bin/bash
# Non faccio nulla - tanto la CI lo trovera
echo "Commit autorizzato senza verifiche..."
exit 0
```

Hook di commit che non esegue verifiche locali. Lo sviluppatore scoprira solo dopo il push che il build e rotto, e nel frattempo altri sviluppatori potrebbero aver fatto pull del codice danneggiato.

## Checklist

- [ ] Ogni sviluppatore integra nel trunk almeno una volta al giorno
- [ ] Il build automatizzato dura meno di 10 minuti
- [ ] I build rotti vengono riparati entro 10 minuti
- [ ] I feature branch durano meno di un giorno
- [ ] Il team ha visibilita sullo stato della CI (dashboard, notifiche)
- [ ] I test automatizzati sono stabili e non flaky
- [ ] Esiste un pre-commit hook che esegue verifiche rapide
- [ ] La CI e integrata con la deployment pipeline per la CD

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Continuous Delivery](continuous-delivery.md) | prerequisite | La CI e prerequisito fondamentale per la CD |
| [Deployment Pipeline](deployment-pipeline.md) | parte di | La CI alimenta il primo stage (commit) della pipeline |
| [Configuration Management](configuration-management.md) | prerequisite | CM fornisce il setup riproducibile per i build CI |
| [Trunk-Based Development](/root/knowledge-base/knowledge/methodology/trunk-based-development.md) | implementa | La CI richiede commit frequenti sul trunk |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Continuous Delivery (Humble & Farley, 2010) | 3 | p. 57-80 | CI come prerequisito per la deployment pipeline |
| Continuous Delivery (Humble & Farley, 2010) | 12 | p. 301-320 | Pratiche dettagliate di CI e gestione dei build |
| Continuous Delivery (Humble & Farley, 2010) | 13 | p. 321-340 | Gestione dei branch e trunk-based development |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
