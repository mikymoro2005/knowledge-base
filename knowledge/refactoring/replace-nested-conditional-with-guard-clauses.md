---
dg-publish: true
graph-id: "replace-nested-conditional-with-guard-clauses"
category: "refactoring"
tags: [refactoring, refactoring]
created: 2026-06-29
---

# Replace Nested Conditional With Guard Clauses

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `refactoring-replace-nested-conditional-with-guard-clauses`

---

## Descrizione

Sostituisce condizioni annidate profondamente (if-then-else) con guard clause, ovvero return anticipati che gestiscono i casi eccezionali o anomali. Ogni guard clause verifica una condizione e, se vera, esce immediatamente dal metodo. Il risultato è un codice piatto, leggibile, dove il percorso normale (happy path) rimane chiaramente visibile senza indentazione eccessiva.

## Quando usarlo

- Quando un metodo ha if-else annidati su più livelli (profondita maggiore di 2-3)
- Quando alcuni rami del condizionale rappresentano casi eccezionali, pre-condizioni, o condizioni di uscita anticipata
- Quando il flusso normale del metodo e` difficile da seguire a causa dell'annidamento
- Quando si ha una sequenza di pre-condizioni da verificare prima di procedere

## Quando NON usarlo

- Quando tutti i rami del condizionale hanno la stessa importanza (sono scelte alternative equivalenti)
- Quando il condizionale e` corto e leggibile (1 livello di annidamento)
- Quando il metodo ha piu` punti di uscita che potrebbero confondere (non piu` di 2-3 guard clause)
- Quando si lavora in codebase con standard che impongono un singolo punto di uscita (single-exit)

## Vantaggi

- Leggibilita` radicalmente migliorata: il flusso normale non e` interrotto da eccezioni
- Riduce la complessita` ciclomatica percepita del metodo
- Ogni condizione eccezionale e` chiaramente separata come guard clause
- Facilita la comprensione del contratto del metodo (pre-condizioni esplicite)

## Svantaggi

- Piu` punti di uscita possono rendere difficile tracciare il flusso in metodi lunghi
- Non adatto a condizionali dove tutti i rami sono scenari principali
- Alcuni sviluppatori preferiscono il single-exit pattern per disciplinare i metodi
- Puo` nascondere logiche complesse se le guard clause diventano troppe

## Regole

1. Identificare il condizionale piu` esterno verifica una condizione anomala/eccezionale
2. Invertire la condizione: invece di "if (ok) { ... } else { errore }" fare "if (!ok) return errore; ..."
3. Applicare dall'esterno verso l'interno, una guard clause alla volta
4. Ogni guard clause deve gestire ESATTAMENTE un caso eccezionale
5. Dopo ogni trasformazione, eseguire i test per verificare che non si sia alterato il comportamento

## Best Practices

- Iniziare sempre dalla condizione piu` esterna e procedere verso l'interno
- Scrivere la guard clause per il caso negativo (eccezionale), non per quello normale
- Mantenere le guard clause semplici: se sono complesse, estrarle in metodi separati
- Dopo ogni guard clause, rieseguire i test per confermare che il comportamento e` invariato
- Documentare con un commento la condizione eccezionale se non e` immediatamente ovvia

## Errori comuni

- Applicare guard clause anche ai rami principali, distruggendo la leggibilita`
- Introdurre side-effect nelle guard clause (dovrebbero solo controllare e uscire)
- Lasciare condizionali annidati residui all'interno del metodo
- Creare troppe guard clause (5+) che rendono il metodo frammentato

## Esempi

### ✅ Buon esempio

```java
public double calculateAdjustedSalary(Employee employee) {
    // Guard clause: dipendente nullo
    if (employee == null) {
        throw new IllegalArgumentException("Employee must not be null");
    }

    // Guard clause: dipendente inattivo
    if (!employee.isActive()) {
        return 0.0;
    }

    // Guard clause: stipendio base non valido
    if (employee.getBaseSalary() < 0) {
        throw new IllegalStateException("Base salary cannot be negative");
    }

    // Happy path: calcolo normale senza annidamenti
    double salary = employee.getBaseSalary();
    salary += employee.getYearsOfService() * 1000;
    salary *= employee.getPerformanceFactor();
    return salary;
}
```

Spiegazione: Tre guard clause gestiscono i casi eccezionali (null, inattivo, stipendio negativo). Il percorso normale e` lineare e leggibile senza annidamenti.

### ❌ Cattivo esempio

```java
public double calculateAdjustedSalary(Employee employee) {
    if (employee != null) {
        if (employee.isActive()) {
            if (employee.getBaseSalary() >= 0) {
                double salary = employee.getBaseSalary();
                salary += employee.getYearsOfService() * 1000;
                salary *= employee.getPerformanceFactor();
                return salary;
            } else {
                throw new IllegalStateException("Base salary cannot be negative");
            }
        } else {
            return 0.0;
        }
    } else {
        throw new IllegalArgumentException("Employee must not be null");
    }
}
```

Spiegazione: Il flusso normale e` sepolto sotto tre livelli di annidamento. La lettura richiede di tracciare mentalmente tutti i rami else. Ogni caso eccezionale interrompe il flusso visivo del codice.

## Checklist

- [ ] Identificati i casi eccezionali o anomali nel condizionale annidato
- [ ] Invertite le condizioni per creare guard clause con return anticipati
- [ ] Trasformazioni applicate dall'esterno verso l'interno
- [ ] Happy path e` ora lineare e non annidato
- [ ] Ogni guard clause gestisce esattamente un caso
- [ ] Test eseguiti dopo ogni trasformazione
- [ ] Nessuna logica duplicata o alterata

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[replace-conditional-with-polymorphism|Replace Conditional with Polymorphism]] | alternative | Alternativa quando i rami rappresentano varianti di tipo |
| [[decompose-conditional|Decompose Conditional]] | related | Estrarre parti del condizionale in metodi separati |
| [[introduce-assertion|Introduce Assertion]] | complements | Usare asserzioni per documentare pre-condizioni dopo le guard clause |
| [[separate-query-from-modifier|Separate Query From Modifier]] | related | Separare metodi che mescolano query e comandi |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler, 2nd ed.) | 9 | -- | Replace Nested Conditional with Guard Clauses |
| Refactoring (Fowler, 1st ed.) | 9 | -- | Replace Nested Conditional with Guard Clauses |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
