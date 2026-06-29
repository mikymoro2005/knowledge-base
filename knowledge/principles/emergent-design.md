---
dg-publish: true
graph-id: "emergent-design"
category: "principle"
tags: [principle, clean-code]
created: 2026-06-29
---

# Emergent Design

> **Categoria**: principle
> **Priorità**: HIGH
> **ID Grafo**: `emergent-design`

---

## Descrizione

Le 4 regole di Kent Beck per il Simple Design: 1) Tutti i test passano, 2) Nessuna duplicazione, 3) Esprime tutte le idee di design, 4) Minimizza classi e metodi. Queste regole sono in ordine di priorità. Il codice pulito emerge dall'applicazione di queste regole attraverso refactoring continuo. Il design non è pianificato dall'alto ma emerge organicamente dal rispetto disciplinato di queste regole.

## Quando usarlo

- In ogni fase dello sviluppo, come guida per decisioni di design
- Durante il refactoring: come bussola per stabilire cosa migliorare e in che ordine
- In sessioni di TDD: ogni ciclo red-green-refinement deve verificare le 4 regole
- Quando si valuta la qualità del codice: usare le regole come checklist di review
- In progetti che praticano sviluppo agile e refactoring continuo
- Per team che vogliono un framework semplice e condiviso per giudicare il design

## Quando NON usarlo

- In contesti dove il design upfront è richiesto da contratti o specifiche rigide
- Quando il team non ha ancora padronanza del refactoring (le regole richiedono capacità di refactoring)
- In fasi di prototipazione rapida dove l'evoluzione del design non è prioritaria
- Non come scusa per non pensare al design — le regole guidano, non sostituiscono la riflessione
- Per sistemi dove la conformità a standard architetturali esterni è prioritaria

## Vantaggi

- Framework semplice e oggettivo per valutare la qualità del design
- Priorità chiara: la correttezza funzionale viene prima di tutto (regola 1)
- Promuove il refactoring continuo come pratica naturale
- Riduce il sovra-design: minimizza le classi e i metodi (regola 4)
- Migliora la leggibilità e la manutenibilità (regola 3)
- Elimina la duplicazione sistematicamente (regola 2)
- Sostituisce discussioni soggettive con criteri oggettivi

## Svantaggi

- Richiede disciplina e pratica costante per essere applicata correttamente
- La regola 4 può essere interpretata come "meno codice è meglio" senza considerare l'espressività
- Può portare a design troppo minimalisti se la regola 4 viene applicata rigidamente
- Non affronta direttamente preoccupazioni di performance o scalabilità
- Dipende dalla capacità del team di fare refactoring sicuro (test coverage adeguata)

## Regole

1. **Tutti i test passano**: Un sistema che non funziona non ha un buon design, per definizione. I test verificano che il sistema faccia ciò che deve. I test abilitano il refactoring sicuro.
2. **Nessuna duplicazione**: Ogni duplicazione è un rischio di manutenzione e un'opportunità di astrazione. DRY a tutti i livelli: codice, logica, concetti.
3. **Esprime tutte le idee di design**: Il codice deve comunicare chiaramente il proprio intento. Nomi significativi, struttura chiara, commenti solo quando necessari.
4. **Minimizza classi e metodi**: Non aggiungere classi o metodi "per sicurezza" o "perché potrebbero servire". Meno elementi da mantenere, meno complessità.

## Best Practices

- Applica le 4 regole in ordine di priorità — non sacrificare la regola 1 per ottimizzare la regola 2, 3 o 4
- Usa TDD per garantire la regola 1 — test prima del codice
- Cerca la duplicazione a più livelli: codice identico, strutture simili, logica condizionale ripetuta, dati duplicati
- Per la regola 3: preferisci nomi espressivi, classi coese, metodi piccoli
- Per la regola 4: chiediti "questa astrazione è necessaria ORA?" prima di introdurla
- Il refactoring è il meccanismo con cui l'emergent design si realizza
- Usa code review come opportunità per verificare le 4 regole

## Errori comuni

- Saltare la regola 1 (test) e concentrarsi sulle altre — il design senza test non è emergente, è speculativo
- Applicare DRY in modo eccessivo creando accoppiamenti innaturali tra concetti simili ma diversi
- Minimizzare classi e metodi a scapito dell'espressività (regola 4 prima della 3)
- Aggiungere astrazioni "perché potrebbero servire in futuro" violando YAGNI e la regola 4
- Non rifattorizzare quando si introduce duplicazione "perché non c'è tempo"
- Confondere duplicazione accidentale con duplicazione concettuale

## Esempi

### ✅ Buon esempio

```java
// Regola 1: testabile — dipendenze iniettate
// Regola 2: nessuna duplicazione — logica di calcolo in un unico punto
// Regola 3: espressivo — nomi chiari, struttura ovvia
// Regola 4: minimo — classi e metodi essenziali

public class OrderDiscountCalculator {
    
    private static final BigDecimal VIP_THRESHOLD = new BigDecimal("1000");
    private static final BigDecimal VIP_DISCOUNT = new BigDecimal("0.10");
    private static final BigDecimal STANDARD_DISCOUNT = new BigDecimal("0.05");
    
    public BigDecimal calculate(Order order) {
        if (order.isVip()) {
            return order.total().multiply(VIP_DISCOUNT);
        }
        return order.total().multiply(STANDARD_DISCOUNT);
    }
}
```

Tutte e 4 le regole sono soddisfatte: testabile, nessuna duplicazione, espressivo, dimensioni minime.

### ❌ Cattivo esempio

```java
// Regola 1 violata: difficile da testare (logica di sconto in DiscountManager)
// Regola 2 violata: logica duplicata tra Order e Invoice
// Regola 3 violata: nomi poco espressivi, logica non ovvia
// Regola 4 violata: classi e metodi non necessari

public class DiscountManager {
    public BigDecimal calc(Order o) {
        // ... logica
    }
}

public class DiscountHelper {
    public BigDecimal getDisc(Invoice i) {
        // Stessa logica di DiscountManager.calc() — duplicata!
    }
}

public class DiscountUtil {
    // Utility class vuota — non serve
}
```

Duplicazione logica tra `DiscountManager` e `DiscountHelper`, nomi non espressivi (`calc`, `getDisc`), classi non necessarie (`DiscountUtil`).

## Checklist

- [ ] Tutti i test passano? (Regola 1 — priorità assoluta)
- [ ] Esiste duplicazione di codice? (Regola 2 — refactoring necessario)
- [ ] Esiste duplicazione concettuale/logica? (Regola 2 — astrazione necessaria)
- [ ] Il codice esprime chiaramente il suo intento? (Regola 3 — nomi, struttura, commenti)
- [ ] Ogni classe e metodo ha una ragione chiara per esistere? (Regola 4)
- [ ] Ci sono classi/metodi introdotti "per sicurezza" o "per il futuro"? (Regola 4 — rimuovere)
- [ ] Il design è stato semplificato dopo l'ultima iterazione di refactoring?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[tdd|TDD]] | prerequisite | I test sono il fondamento dell'emergent design |
| [[dry|DRY]] | correlato | Regola 2 — nessuna duplicazione |
| [[kiss|KISS]] | correlato | Regola 4 — minimizzare complessità |
| [[refactoring-definition|Refactoring]] | prerequisite | Meccanismo per far emergere il design |
| YAGNI | correlato | Non aggiungere ciò che non serve ora |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 12 | p. 197-204 | Emergent Design: le 4 regole di Kent Beck |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
