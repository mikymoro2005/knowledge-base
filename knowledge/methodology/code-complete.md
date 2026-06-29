# Code Complete 2

> **Categoria**: methodology
> **Priorità**: CRITICAL
> **ID Grafo**: `code-complete-2`

---

## Descrizione

Code Complete 2 di Steve McConnell (2004) e un'enciclopedia della costruzione del software basata su evidenze empiriche. Copre l'intero spettro delle attivita di costruzione: progettazione (design), codifica, testing e debugging. La costruzione e l'attivita centrale dello sviluppo software, comprendente la progettazione dettagliata, la codifica, il debugging e i test unitari. Tipicamente occupa dal 30% all'80% del tempo totale di un progetto.

## Quando usarlo

- Come riferimento principale durante la fase di costruzione di qualsiasi progetto software
- Quando si vogliono applicare pratiche basate su evidenze empiriche (non mode o opinioni)
- Per guidare decisioni su design, codifica, testing e debugging con dati concreti
- Quando si forma un team sulle migliori pratiche di ingegneria del software

## Quando NON usarlo

- Come sostituto di un'analisi dei requisiti approfondita (il libro presume requisiti stabili)
- Per guidare decisioni architetturali ad alto livello (il focus e sulla costruzione)
- Quando si cercano ricette rapide senza comprendere i trade-off (il libro enfatizza il giudizio)

## Vantaggi

- Copertura enciclopedica: unica risorsa che copre design, codifica, testing e debugging in modo integrato
- Evidenze empiriche: ogni raccomandazione e supportata da studi e dati, non da opinioni
- Linguaggio-agnostico: i principi si applicano a qualsiasi linguaggio (qui esemplificati in Java)
- Maturita: sintetizza decenni di ricerca ingegneristica in pratiche concrete

## Svantaggi

- Dimensione: oltre 900 pagine, richiede tempo per essere assimilato completamente
- Data di pubblicazione (2004): alcuni riferimenti tecnologici sono datati (es. linguaggi come Visual Basic)
- Non approfondisce pratiche moderne come CI/CD, DevOps o containerizzazione
- Alcuni studi citati potrebbero non riflettere il panorama attuale dello sviluppo

## Regole

1. La costruzione non e solo codifica: include design dettagliato, debugging e test unitari -- pianificare il tempo per tutte queste attivita.
2. La qualita deve essere costruita nel software, non aggiunta dopo -- investire nella prevenzione dei difetti.
3. Misurare sempre prima di ottimizzare: la profilazione (profiling) guida le decisioni di performance.
4. Leggere il codice piu volte di quante lo si scrive -- ottimizzare per la leggibilita umana.
5. Adattare le pratiche al contesto del progetto: nessuna tecnica e universalmente applicabile.

## Best Practices

- Usare la costruzione iterativa: cicli brevi di design-codifica-test-debug
- Praticare il refactoring continuo per mantenere la qualita del codice
- Applicare la verifica del codice (ispezioni, walkthrough) prima del testing formale
- Mantenere un ritmo sostenibile: la qualita cala con straordinari prolungati
- Documentare le decisioni di design mentre si costruisce, non dopo

## Errori comuni

- Sottovalutare il tempo necessario per la costruzione (tipicamente 30-80% del progetto)
- Separare rigidamente design e codifica (molto design avviene durante la codifica)
- Ottimizzare senza profilare, basandosi su intuizioni
- Ignorare il debugging come attivita strutturata da pianificare
- Scrivere codice senza considerare la manutenibilita futura

## Esempi

### Buon esempio

```java
/**
 * Calcola lo sconto applicabile a un ordine.
 * La logica e incapsulata in un metodo con un solo scopo,
 * parametri chiari e valore di ritorno prevedibile.
 */
public BigDecimal calcolaSconto(BigDecimal totaleOrdine, CategoriaCliente categoria) {
    if (totaleOrdine == null || totaleOrdine.compareTo(BigDecimal.ZERO) <= 0) {
        return BigDecimal.ZERO;
    }
    BigDecimal scontoBase = switch (categoria) {
        case STANDARD -> new BigDecimal("0.05");
        case PREMIUM -> new BigDecimal("0.10");
        case VIP -> new BigDecimal("0.15");
    };
    BigDecimal scontoProgressivo = BigDecimal.ZERO;
    if (totaleOrdine.compareTo(new BigDecimal("1000")) > 0) {
        scontoProgressivo = new BigDecimal("0.02");
    }
    return scontoBase.add(scontoProgressivo);
}
```

Il metodo ha un singolo scopo chiaro, gestisce i casi limite (input nullo/zero), usa un'enumerazione per la categoria, e il flusso e lineare e leggibile.

### Cattivo esempio

```java
public double calc(double t, int c) {
    double s = 0;
    if (c == 1) s = 0.05; else if (c == 2) s = 0.1; else if (c == 3) s = 0.15;
    if (t > 1000) s += 0.02;
    return s;
}
```

Nomi criptici, nessuna gestione errori, logica di sconto hard-coded e non estensibile, tipo `double` per valori monetari (perdita di precisione), nessuna documentazione.

## Checklist

- [ ] Le attivita di costruzione sono stimate separatamente (non solo "codifica")
- [ ] Il team comprende che design e codifica sono attivita interconnesse
- [ ] Le decisioni di performance sono guidate da profilazione, non da intuizione
- [ ] Il codice e scritto per essere letto dagli esseri umani, non solo dalla macchina
- [ ] Le pratiche di costruzione sono adattate al contesto specifico del progetto
- [ ] Il team ha un ritmo di lavoro sostenibile

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Software Construction](software-construction.md) | estende | La costruzione come attivita centrale dello sviluppo |
| [Design in Construction](design-in-construction.md) | approfondisce | Il design iterativo durante la costruzione |
| [Code Tuning](../performance/code-tuning.md) | approfondisce | Ottimizzazione sistematica delle performance |
| [Defensive Programming](defensive-programming.md) | complementare | Proteggere il codice da errori imprevisti |
| [Code Reviews](code-reviews.md) | complementare | Verifica del codice tramite revisione tra pari |
| [Software Quality](software-quality.md) | complementare | Qualita come responsabilita di tutti |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Code Complete 2 | 1 (Welcome to Software Construction) | 3-14 | Definizione e importanza della costruzione |
| Code Complete 2 | 3 (Measure Twice, Code Once) | 37-68 | Prerequisiti per la costruzione |
| Code Complete 2 | 4 (Key Construction Decisions) | 69-86 | Decisioni chiave nella costruzione |
| Code Complete 2 | 25 (Code-Tuning Strategies) | 681-702 | Quando e come ottimizzare |
| Code Complete 2 | 31 (Layout and Style) | 739-770 | Stile e formattazione del codice |
| Code Complete 2 | 34 (Themes in Software Craftsmanship) | 831-848 | Temi e filosofia della costruzione |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
