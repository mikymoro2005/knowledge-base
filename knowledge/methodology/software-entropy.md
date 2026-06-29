# Software Entropy

> **Categoria**: methodology
> **Priorità**: CRITICAL
> **ID Grafo**: `software-entropy`

---

## Descrizione

La teoria delle "finestre rotte" applicata al software: un singolo problema lasciato irrisolto (cattivo design, decisione sbagliata, codice scadente) segnala che nessuno si preoccupa della qualità, innescando un degrado accelerato dell'intero sistema. Per combattere l'entropia del software, ogni problema va riparato immediatamente non appena scoperto.

## Quando usarlo

- Durante la fase di sviluppo iniziale per mantenere alta la qualità
- Dopo aver identificato un bug, un design scadente o una decisione errata
- Quando si lavora su codebase legacy che già mostra segni di degrado
- Durante le code review quando si individua un problema
- In progetti con più sviluppatori per mantenere standard coerenti
- Quando si refactoring di codice esistente

## Quando NON usarlo

- Quando riparare una "finestra rotta" richiederebbe una riarchitettura completa senza tempo/budget adeguati — in tal caso, documentare il debito e pianificarlo
- In situazioni di emergenza critica dove la priorità assoluta è ripristinare il servizio (ma tornare a riparare appena possibile)
- Quando il team non ha l'autorità o le risorse per effettuare la riparazione — in questo caso, isolare e documentare

## Vantaggi

- Previene il degrado sistemico del codice
- Mantiene alta la moralità del team (ambiente di lavoro pulito)
- Riduce il debito tecnico accumulato
- Facilita la manutenzione a lungo termine
- Crea una cultura di qualità e responsabilità

## Svantaggi

- Può rallentare momentaneamente il delivery di nuove feature
- Richiede disciplina costante da tutto il team
- Può essere difficile da giustificare a stakeholder non tecnici
- A volte l'effort per una piccola riparazione è sproporzionato se il sistema verrà comunque sostituito

## Regole

1. Non lasciare "finestre rotte" (cattivi design, decisioni sbagliate o codice scadente) non riparate. Ripara ciascuna non appena scoperta.
2. Se non puoi riparare la finestra rotta immediatamente, isola l'area e documenta il problema visibilmente.
3. Non introdurre nuove finestre rotte — il codice nuovo deve rispettare gli standard.
4. La responsabilità della qualità è di ogni membro del team, non solo dei senior o del QA.

## Best Practices

- Stabilire standard di codice chiari e condivisi all'inizio del progetto
- Eseguire code review sistematiche per catturare le "finestre rotte" prima che si diffondano
- Automatizzare la rilevazione di problemi (linting, static analysis, test)
- Avere un processo chiaro per gestire il debito tecnico quando non può essere riparato subito
- Coltivare una cultura in cui segnalare un problema è apprezzato, non punito
- Dedicare una percentuale fissa di ogni sprint al refactoring e alla pulizia

## Errori comuni

- Pensare "lo ripareremo dopo" — questo è l'inizio del degrado sistemico
- Concentrarsi solo sulle nuove feature ignorando piccoli problemi esistenti
- Non distinguere tra una "finestra rotta" e una decisione architetturale ponderata
- Applicare la teoria in modo dogmatico senza considerare il contesto e le priorità
- Credere che un singolo problema minore non abbia impatto

## Esempi

### ✅ Buon esempio

```python
# Una funzione con un bug di naming e una piccola inefficienza viene riparata subito
def calculate_total(prices):
    # Vecchio: nome poco chiaro e variabile non usata
    # def calc(p, tax=None):
    #     result = 0
    #     tax_rate = tax or 0.2  # tax=None non gestito, cancella variabile
    #     for i in p:
    #         result += i
    #     return result
    total = sum(prices)
    return total
```

Refactoring immediato non appena il codice viene revisionato. Il nome è chiaro, la logica è semplificata, il bug potenziale eliminato.

### ❌ Cattivo esempio

```python
# Piccolo bug lasciato nel codice - presto nessuno lo noterà
def get_user_name(user_id):
    # TODO: fix this - not handling None user_id
    # Ma ora non abbiamo tempo, lo sistemiamo dopo
    return users_db[user_id]
```

Un TODO lasciato nel codice diventa presto invisibile. Altri sviluppatori aggiungeranno codice intorno, il bug si radica e nessuno lo sistemerà mai. La prossima "finestra rotta" sarà ancora più facile da ignorare.

## Checklist

- [ ] Ogni bug scoperto viene riparato immediatamente o isolato e documentato
- [ ] Il codice nuovo rispetta gli standard definiti
- [ ] Le code review includono una verifica esplicita delle "finestre rotte"
- [ ] Il team dedica tempo regolare al refactoring
- [ ] Esiste un sistema di tracciamento per il debito tecnico
- [ ] I problemi sono visibili a tutto il team (non nascosti)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Good-Enough Software](good-enough-software.md) | complementare | Bilanciare qualità e pragmatismo |
| [Stone Soup](stone-soup.md) | correlato | Iniziare piccolo per dimostrare valore |
| [Boiled Frogs](stone-soup.md) | correlato | Il degrado graduale è pericoloso |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| The Pragmatic Programmer | 2 | 4 | Software Entropy: Don't Live with Broken Windows |
| The Pragmatic Programmer | 2 | 5 | "Don't leave 'broken windows' (bad designs, wrong decisions, or poor code) unrepaired. Fix each one as soon as it is discovered." |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
