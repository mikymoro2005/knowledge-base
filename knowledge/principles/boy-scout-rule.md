---
dg-publish: true
graph-id: "boy-scout-rule"
category: "principle"
tags: [principle, clean-code]
created: 2026-06-29
---

# Boy Scout Rule

> **Categoria**: principle
> **Priorità**: HIGH
> **ID Grafo**: `boy-scout-rule`

---

## Descrizione

Lascia il campeggio più pulito di come l'hai trovato. Ogni commit deve lasciare il codice un po' migliore di prima. Le modifiche possono essere piccole: rinominare una variabile, dividere una funzione, eliminare duplicazione, pulire un `if` composito. Il miglioramento incrementale e continuo è più sostenibile dei grandi refactoring.

## Quando usarlo

- In ogni commit, indipendentemente dalla dimensione del task principale
- Durante la lettura di codice esistente: se noti qualcosa di migliorabile, miglioralo
- Nel refactoring di codice legacy: piccoli passi graduali sono più sicuri
- Nelle code review: suggerire piccoli miglioramenti del codice circostante
- A fine giornata/sprint: lasciare il codice in condizioni migliori di come era

## Quando NON usarlo

- In hotfix critici dove qualsiasi modifica non correlata aumenta il rischio di regressione
- Quando il miglioramento cambierebbe API pubbliche senza un motivo stretto
- In codebase dove non ci sono test e il miglioramento non può essere verificato
- Quando il miglioramento è soggettivo e rischia di introdurre conflitti con lo stile del team senza accordo

## Vantaggi

- Degrado del codice zero: il codebase migliora costantemente senza grandi interventi
- Refactoring continuo: non serve "trovare il tempo per rifattorizzare"
- Impatto psicologico: sviluppatori si sentono responsabili della qualità del codice
- Riduzione del debito tecnico: ogni piccolo miglioramento riduce il debito complessivo
- Onboarding facilitato: il codice è sempre in miglioramento, non in degrado
- La qualità diventa parte del flusso di lavoro, non un'attività separata

## Svantaggi

- Rischio di introdurre bug in aree non correlate alla modifica principale
- Può rallentare le revisioni se i miglioramenti sono molti e sparsi
- Difficile da applicare in team che non condividono gli stessi standard di qualità
- Può portare a "bike-shedding" su questioni di stilo minori
- Senza disciplina, il "miglioramento" può peggiorare la consistenza del codebase

## Regole

1. Modifica sempre almeno una piccola cosa che migliora il codice in ogni commit
2. Il miglioramento non deve essere grande — anche rinomare una variabile conta
3. Non mescolare miglioramenti cosmetici con cambiamenti funzionali critici senza separazione
4. I miglioramenti devono basarsi su standard oggettivi del team, non su preferenze personali
5. Se una sezione di codice è troppo degradata, programmare un refactoring separato

## Best Practices

- Applicare la regola sistematicamente: ogni file che tocchi, lascialo un po' meglio
- Iniziare con piccole vittorie: nomi migliori, costanti invece di magic number
- Durante il debugging, lasciare il codice più chiaro di come era
- Combinare con TDD: il refactoring è parte del ciclo Red-Green-Refactor
- Segnalare nel commit sia il cambiamento funzionale che quello di miglioramento

## Errori comuni

- Fare grandi refactoring non richiesti in commit di bug fix — viola il principio di minima sorpresa
- Giustificare "non ho tempo per pulire" — la regola dice di pulire SEMPRE un po'
- Migliorare codice senza test, rischiando di rompere funzionalità
- Applicare gusti personali invece di standard condivisi
- Introdurre cambiamenti di stilo che generano conflitti di merge

## Esempi

### ✅ Buon esempio

```java
// PRIMA: nome poco chiaro, magic number, if complesso
public double calc(double p, double r, int y) {
    if (p > 0 && r > 0 && y > 0 && r < 1) {
        return p * r * y;
    }
    return 0;
}

// DOPO: nomi chiari, costante, condizione estratta
public double calculateSimpleInterest(double principal, double rate, int years) {
    if (isValidInput(principal, rate, years)) {
        return principal * rate * years;
    }
    return 0;
}

private boolean isValidInput(double principal, double rate, int years) {
    return principal > 0
            && rate > 0
            && rate < MAX_INTEREST_RATE
            && years > 0;
}

private static final double MAX_INTEREST_RATE = 1.0;
```

La funzione è stata migliorata in nomi, è stata estratta una condizione in un metodo con nome descrittivo, e una costante ha sostituito il magic number `1`. Il miglioramento è stato fatto durante una modifica funzionale al codice circostante.

### ❌ Cattivo esempio

```java
// Non applicare la regola = degrado lento ma inesorabile
public class DataProcessor {
    public void prc() {
        List<Map<String, Object>> d = db.q("SELECT * FROM data");
        for (Map<String, Object> r : d) {
            String n = (String) r.get("name");
            String e = (String) r.get("email");
            if (n != null && e != null && e.contains("@")) {
                // process...
            }
        }
    }
}
```

Ogni sviluppatore che tocca questa classe la trova peggiore di come l'ha lasciata il precedente. Nessuno applica il Boy Scout Rule. Il codice peggiora progressivamente fino a diventare incomprensibile.

## Checklist

- [ ] Ogni file modificato è in condizioni uguali o migliori rispetto a prima
- [ ] Almeno un piccolo miglioramento (nome, estrazione, costante) è stato applicato
- [ ] Il miglioramento è separato dal cambiamento funzionale se necessario
- [ ] I miglioramenti sono basati su standard condivisi, non su gusti personali
- [ ] I test continuano a passare dopo il miglioramento

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[professionalism|Professionalism]] | related | Il Boy Scout Rule è un aspetto del professionalismo |
| [[readability|Readability]] | prerequisite | La leggibilità è il primo obiettivo del miglioramento continuo |
| [[dry|DRY]] | practice | Eliminare duplicazione è un miglioramento Boy Scout tipico |
| [[naming|Naming]] | practice | Migliorare i nomi è il miglioramento più semplice e frequente |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | Ch. 1 | p. 1-16 | Clean Code — The Boy Scout Rule |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
