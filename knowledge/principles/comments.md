---
dg-publish: true
graph-id: "comments"
category: "principle"
tags: [principle, clean-code]
created: 2026-06-29
---

# Commenti

> **Categoria**: principle
> **Priorità**: HIGH
> **ID Grafo**: `comments`

---

## Descrizione

I commenti sono al massimo un male necessario — compensano il fallimento nell'esprimere l'intento direttamente nel codice. I commenti mentono col tempo perché i programmatori non li mantengono aggiornati. Commenti inaccurati sono peggio di nessun commento. I commenti non giustificano codice di bassa qualità — bisogna pulire il codice invece di commentarlo.

## Quando usarlo

- Per documentare API pubbliche con Javadoc
- Per esprimere l'intento di una decisione complessa che il codice da solo non può comunicare
- Per avvertire di conseguenze importanti o effetti collaterali
- Per marcare lavoro in sospeso con TODO
- Per amplificare l'importanza di un blocco di codice altrimenti banale
- Per note legali o di licenza
- Per chiarire standard esterni o riferimenti a specifiche
- Per fornire esempi di utilizzo in Javadoc di API pubbliche

## Quando NON usarlo

- Per spiegare codice che potrebbe essere riscritto per essere più espressivo
- Per commenti ridondanti che ripetono quanto già evidente dal codice
- Per commenti fuorvianti o inaccurati
- Per commenti obbligati da policy aziendali senza valore reale
- Per journal o log delle modifiche (esistono sistemi di version control)
- Per marcatori di posizione rumorosi (es. `// ==== Methods ====`)
- Per commenti su parentesi di chiusura
- Per attribuzioni o note sul proprietario del codice
- Per codice commentato
- Per commenti HTML nel codice sorgente
- Per informazioni non locali (commenti che parlano di codice lontano)
- Per commenti con troppe informazioni irrilevanti
- Per header di funzione per funzioni piccole ed evidenti

## Vantaggi

- Documentano API pubbliche in modo standardizzato (Javadoc)
- Comunicano intento che il codice non può esprimere da solo
- Avvertono su potenziali pericoli che potrebbero non essere ovvi
- Facilitano il mantenimento con note TODO strutturate
- Migliorano la comprensione di decisioni architetturali complesse

## Svantaggi

- Diventano inaccurati col tempo se non mantenuti
- Possono creare falsa confidenza in codice obsoleto
- Richiedono manutenzione aggiuntiva oltre al codice
- Possono essere usati come scusa per scrivere codice di bassa qualità
- Riducono la visibilità delle informazioni veramente importanti se sovrautilizzati

## Regole

1. Un commento deve spiegare PERCHÉ il codice fa qualcosa, non COSA fa — il cosa deve essere evidente dal codice stesso.
2. Se un commento è necessario per capire il codice, il codice deve essere rifattorizzato per essere auto-esplicativo.
3. Ogni commento deve essere mantenuto aggiornato come il codice — un commento obsoleto è peggio di nessun commento.
4. Non commentare mai codice — cancellarlo. Il version control mantiene la cronologia.

## Best Practices

- Preferisci codice espressivo a commenti esplicativi: spiega il *perché*, non il *cosa*
- Scrivi commenti solo quando dicono qualcosa che il codice non può dire
- Usa Javadoc per API pubbliche, non per implementazioni private
- Mantieni i commenti brevi, pertinenti e posizionati vicino al codice che descrivono
- Usa TODO con un formato standard che includa la data e/o l'autore
- Tratta i commenti come codice: falli passare per code review e refactoring
- Verifica periodicamente che i commenti siano ancora accurati

## Errori comuni

- Commentare blocchi di codice "disattivati" invece di cancellarli
- Scrivere commenti che ripetono esattamente ciò che il codice già dice
- Aggiungere commenti a codice che potrebbe essere semplicemente rinominato per chiarezza
- Usare commenti per tenere traccia di chi ha scritto cosa (attribuzioni)
- Aggiungere header di funzione verbosi per funzioni banali
- Lasciare commenti TODO senza mai tornarci sopra

## Esempi

### ✅ Buon esempio

```java
/**
 * Calcola il rateo giornaliero basato sul periodo di validità.
 *
 * IMPORTANT: this method uses 360-day year convention (30/360), 
 * not the actual calendar days. Per ISO 20022, Section 5.3.
 */
public BigDecimal calculateDailyRate(BigDecimal annualRate, int termDays) {
    return annualRate.multiply(BigDecimal.valueOf(termDays))
            .divide(BigDecimal.valueOf(360), RoundingMode.HALF_UP);
}
```

Il commento spiega perché viene usata la convenzione 30/360 invece dei giorni effettivi — un dettaglio che il codice da solo non può comunicare, con riferimento allo standard.

### ❌ Cattivo esempio

```java
// Calcola il rateo giornaliero
// Prende annualRate e termDays come parametri
// Restituisce il rateo giornaliero
public BigDecimal calculateDailyRate(BigDecimal annualRate, int termDays) {
    // Moltiplica annualRate per termDays
    BigDecimal result = annualRate.multiply(BigDecimal.valueOf(termDays));
    // Divide per 360
    result = result.divide(BigDecimal.valueOf(360), RoundingMode.HALF_UP);
    // Ritorna il risultato
    return result;
}
```

Ogni commento è ridondante — ripete esattamente ciò che il codice già comunica chiaramente. I commenti aggiungono rumore senza valore informativo.

## Checklist

- [ ] Il codice è chiaro senza bisogno di commenti? Ho provato a migliorare il codice prima di aggiungere un commento?
- [ ] Ogni commento spiega il *perché* e non il *cosa*?
- [ ] I commenti su API pubbliche sono in Javadoc con parametri e valori di ritorno documentati?
- [ ] Non esiste codice commentato nel repository?
- [ ] I TODO hanno una data assegnata e sono tracciati in un sistema di issue?
- [ ] I commenti sono posizionati vicino al codice che descrivono?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[naming|Nomi Significativi]] | complementare | Nomi espressivi riducono la necessità di commenti |
| [[clean-code|Codice Pulito]] | complementare | Principi generali di codice pulito |
| [[refactoring|Refactoring]] | correlato | Refactoring per rimuovere commenti inutili |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 4 | p. 53-74 | Comments: tutto il capitolo dedicato ai commenti |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
