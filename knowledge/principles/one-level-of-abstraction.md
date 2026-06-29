---
dg-publish: true
graph-id: "one-level-of-abstraction"
category: "principle"
tags: [principle, clean-code]
created: 2026-06-29
---

# One Level of Abstraction per Function

> **Categoria**: principle
> **Priorità**: HIGH
> **ID Grafo**: `one-level-of-abstraction`

---

## Descrizione

Tutte le istruzioni all'interno di una funzione devono essere allo stesso livello di astrazione. La Stepdown Rule (Regola della Discesa) stabilisce che il codice deve leggersi come una narrazione dall'alto verso il basso, dove ogni funzione è seguita dalle funzioni al livello di astrazione immediatamente inferiore. Questo crea un racconto che si svela gradualmente.

## Quando usarlo

- In ogni funzione di un codebase, specialmente in funzioni di orchestrazione
- Durante il refactoring di funzioni che mescolano chiamate di alto livello con dettagli di implementazione
- Quando una funzione alterna chiamate a servizi astratti con manipolazioni di stringhe o array
- Nella lettura del codice: se devi saltare tra livelli di astrazione, il codice va rifattorizzato

## Quando NON usarlo

- In funzioni molto brevi (2-3 righe) dove il livello di astrazione è già omogeneo per definizione
- In funzioni che rappresentano transformation pipeline dove ogni passo è naturalmente allo stesso livello
- In script monouso o prototipi dove la struttura a lungo termine non è rilevante

## Vantaggi

- Il codice si legge come una narrazione, riducendo il carico cognitivo
- Ogni funzione nasconde i dettagli irrilevanti del livello sottostante
- Facilita la comprensione del flusso principale prima di approfondire i dettagli
- Migliora la manutenibilità isolando ogni livello di astrazione in funzioni separate
- Rende le funzioni naturalmente piccole (vedi Small Functions)

## Svantaggi

- Richiede disciplina nell'identificare i livelli di astrazione
- Può portare a una gerarchia di funzioni molto profonda
- Difficile da applicare in linguaggi con supporto limitato all'astrazione funzionale
- Può rendere il tracciamento del flusso complesso se mal applicato

## Regole

1. Tutte le istruzioni in una funzione devono essere allo stesso livello di astrazione
2. La Stepdown Rule: ogni funzione deve essere seguita dalle funzioni al livello inferiore successivo
3. Il codice deve leggersi dall'alto verso il basso: prima il concetto generale, poi i dettagli
4. Non mescolare chiamate di alto livello (es. `saveReport()`) con dettagli di basso livello (es. `String.join(",", items)`)
5. Se una funzione contiene sia dettagli di alto che di basso livello, va scomposta

## Best Practices

- Leggere la funzione ad alta voce: se ci sono "salti" di astrazione, si sentono
- Estrarre dettagli di basso livello in funzioni private con nomi descrittivi
- Mantenere le funzioni pubbliche come punti di ingresso ad alto livello
- Usare commenti come segnali d'allarme: se serve un commento per separare sezioni, i livelli di astrazione sono mescolati
- Ogni livello di astrazione dovrebbe aggiungere un layer di significato

## Errori comuni

- Mescolare chiamate API astratte con manipolazioni dirette di dati nella stessa funzione
- Avere funzioni che iniziano con una logica di alto livello e finiscono con dettagli di implementazione
- Commenti come "// Setup" / "// Process" / "// Cleanup" — indicatori di livelli misti
- Funzioni di 30+ righe che naturalmente mescolano più livelli
- Mettere eccezioni e logging (dettagli di basso livello) nella stessa funzione della logica di business (alto livello)

## Esempi

### ✅ Buon esempio

```java
// Alto livello: orchestrazione
public void processReport(Report report) {
    validateReport(report);
    generateHtml(report);
    sendReport(report);
}

// Livello intermedio: dettagli della generazione HTML
private void generateHtml(Report report) {
    String header = buildHeader(report);
    String body = buildBody(report);
    String footer = buildFooter(report);
    report.setHtmlContent(header + body + footer);
}

// Basso livello: dettagli di costruzione stringhe
private String buildHeader(Report report) {
    return String.format("<h1>%s</h1>", escapeHtml(report.getTitle()));
}

private String escapeHtml(String text) {
    return text.replace("&", "&amp;")
               .replace("<", "&lt;")
               .replace(">", "&gt;");
}
```

Ogni funzione opera a un singolo livello di astrazione. `processReport` orchestra ad alto livello. `generateHtml` lavora a livello di componenti del report. `buildHeader` e `escapeHtml` gestiscono dettagli concreti di formattazione. La lettura segue la Stepdown Rule.

### ❌ Cattivo esempio

```java
// Livelli di astrazione mescolati
public void processReport(Report report) {
    if (report == null || report.getTitle() == null) {
        throw new IllegalArgumentException("Invalid report");
    }
    String header = String.format("<h1>%s</h1>", report.getTitle());
    String body = "<p>" + report.getContent().replace("&", "&amp;") + "</p>";
    String footer = "<footer>" + report.getAuthor() + "</footer>";
    report.setHtmlContent(header + body + footer);
    EmailService email = new EmailService();
    email.send(report.getAuthor(), "Done", report.getHtmlContent());
    logger.info("Report processed: " + report.getId());
}
```

La funzione mescola livelli di astrazione: validazione (alto livello), manipolazione di stringhe HTML (basso livello), invio email (livello intermedio), logging (basso livello). Il flusso non si legge come narrazione ma come una lista confusa di operazioni.

## Checklist

- [ ] Ogni funzione ha un singolo livello di astrazione
- [ ] Il codice si legge dall'alto verso il basso come una narrazione
- [ ] Le funzioni pubbliche contengono solo chiamate a funzioni di livello inferiore
- [ ] Non ci sono dettagli di implementazione mescolati con logica di orchestrazione
- [ ] Ogni funzione ha senso da sola senza conoscere i dettagli interni delle funzioni che chiama

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[do-one-thing|Do One Thing]] | complementary | Livelli di astrazione uniformi sono necessari per funzioni che fanno una cosa sola |
| [[small-functions|Small Functions]] | related | Funzioni piccole nascono naturalmente rispettando i livelli di astrazione |
| [[readability|Readability]] | related | La narrazione top-down migliora la leggibilità complessiva |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | Ch. 3 | p. 43-74 | Functions — One Level of Abstraction per Function e Stepdown Rule |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
