---
dg-publish: true
graph-id: "formatting"
category: "principle"
tags: [principle, clean-code]
created: 2026-06-29
---

# Formattazione

> **Categoria**: principle
> **Priorità**: HIGH
> **ID Grafo**: `formatting`

---

## Descrizione

La formattazione del codice è una questione di comunicazione — il primo ordine di business per uno sviluppatore professionista. Una formattazione coerente e curata migliora la leggibilità, la manutenibilità e trasmette professionalità. Include sia la formattazione verticale (struttura delle righe, spaziatura tra concetti) che orizzontale (lunghezza delle righe, spaziatura degli operatori).

## Quando usarlo

- Sempre: ogni file di codice deve seguire una formattazione coerente
- Quando si inizia un nuovo progetto: stabilire subito le convenzioni
- Quando si unisce un team esistente: adottare immediatamente lo stile del team
- Durante code review: verificare la conformità alle regole di formattazione
- In progetti open source: seguire le convenzioni del maintainer

## Quando NON usarlo

- Non personalizzare la formattazione in progetti di team: conta la regola del team, non la preferenza individuale
- Non usare formattatori automatici che confliggono con le regole del progetto
- Non applicare riformattazioni massive dello stile su progetti esistenti senza coordinamento

## Vantaggi

- Migliora la leggibilità e la comprensione immediata del codice
- Riduce il carico cognitivo durante la lettura
- Trasmette professionalità e disciplina
- Facilita la collaborazione in team con uno standard condiviso
- Rende le code review più efficienti (focus sul merito, non sulla forma)
- Abilita l'uso di strumenti di formattazione automatica

## Svantaggi

- Richiede disciplina iniziale e allineamento del team
- Può causare conflitti in fase di integrazione se applicata in modo non uniforme
- Strumenti automatici a volte producono formattazione non ottimale per l'espressione del significato
- Può portare a discussioni su preferenze personali se non si stabilisce una regola chiara

## Regole

1. **Metafora del giornale**: i file devono essere strutturati come un articolo di giornale — nome in alto (concetto di alto livello), dettagli via via più in basso.
2. **Apertura verticale**: separa con righe vuote i concetti distinti (metodi, blocchi logici).
3. **Densità verticale**: tieni vicino il codice strettamente correlato.
4. **Distanza verticale**: le variabili vanno dichiarate vicino al loro utilizzo, le variabili d'istanza in cima alla classe, le funzioni dipendenti vicine tra loro (chiamante sopra il chiamato).
5. **Affinità concettuale**: funzioni con lo stesso compito vicine tra loro.
6. **Righe orizzontali corte**: massimo 120 caratteri per riga.
7. **Apertura orizzontale**: spazi attorno agli operatori, nessuno spazio tra nome funzione e parentesi.
8. **Nessun allineamento orizzontale**: non allineare assegnamenti o dichiarazioni su colonne.
9. **Indentazione**: riflette la gerarchia degli scope (2 o 4 spazi, deciso dal team).
10. **Regola del team**: il team si accorda su uno stile e tutti si conformano, senza eccezioni individuali.

## Best Practices

- Usa un formattatore automatico integrato nel build system (es. Spotless per Java, Prettier per JS/TS)
- Configura il salvataggio automatico con formattazione nell'IDE
- Non mescolare diversi stili di indentazione o lunghezza di riga nello stesso progetto
- Organizza i membri della classe in ordine logico: costanti, variabili d'istanza, costruttori, metodi pubblici, metodi privati
- Mantieni le funzioni piccole — questo migliora naturalmente la formattazione verticale
- Aggiorna la configurazione del formattatore quando il team decide un cambiamento

## Errori comuni

- Righe troppo lunghe che richiedono scrolling orizzontale
- Assenza di righe vuote tra metodi o blocchi logici diversi
- Dichiarare tutte le variabili in cima al metodo invece che vicino all'utilizzo
- Allineare orizzontalmente dichiarazioni o assegnamenti (crea rumore e problemi di manutenzione)
- Posizionare il chiamato prima del chiamante
- Ignorare le regole di formattazione del progetto per preferenze personali
- Non usare un formattatore automatico per mancanza di configurazione

## Esempi

### ✅ Buon esempio

```java
public class InvoiceCalculator {
    
    private static final BigDecimal TAX_RATE = new BigDecimal("0.22");
    private final BigDecimal discountRate;
    
    public InvoiceCalculator(BigDecimal discountRate) {
        this.discountRate = discountRate;
    }
    
    public BigDecimal calculateTotal(List<InvoiceLine> lines) {
        BigDecimal subtotal = calculateSubtotal(lines);
        BigDecimal discounted = applyDiscount(subtotal);
        return applyTax(discounted);
    }
    
    private BigDecimal calculateSubtotal(List<InvoiceLine> lines) {
        return lines.stream()
                .map(InvoiceLine::getAmount)
                .reduce(BigDecimal.ZERO, BigDecimal::add);
    }
    
    private BigDecimal applyDiscount(BigDecimal amount) {
        return amount.multiply(BigDecimal.ONE.subtract(discountRate));
    }
    
    private BigDecimal applyTax(BigDecimal amount) {
        return amount.multiply(TAX_RATE.add(BigDecimal.ONE));
    }
}
```

Righe vuote tra metodi, variabile d'istanza in cima, chiamante sopra chiamato, lunghezza righe contenuta, indentazione coerente.

### ❌ Cattivo esempio

```java
public class InvoiceCalculator {
    private static final BigDecimal TAX_RATE = new BigDecimal("0.22");
    private final BigDecimal discountRate;
    public InvoiceCalculator(BigDecimal discountRate) {
        this.discountRate = discountRate;
    }
    public BigDecimal calculateTotal(List<InvoiceLine> lines) {
        BigDecimal subtotal = lines.stream().map(InvoiceLine::getAmount).reduce(BigDecimal.ZERO, BigDecimal::add);
        BigDecimal discounted = subtotal.multiply(BigDecimal.ONE.subtract(discountRate));
        return discounted.multiply(TAX_RATE.add(BigDecimal.ONE));
    }
}
```

Nessuna riga vuota tra metodi, righe troppo lunghe, nessuna separazione verticale dei concetti, tutto compresso.

## Checklist

- [ ] Il file segue la metafora del giornale (alto livello in alto, dettagli sotto)?
- [ ] Ci sono righe vuote tra concetti distinti (metodi, costruttori, blocchi)?
- [ ] Le variabili sono dichiarate vicino al loro utilizzo?
- [ ] Le variabili d'istanza sono in cima alla classe?
- [ ] Il chiamante è sempre sopra il chiamato?
- [ ] Le righe non superano i 120 caratteri?
- [ ] C'è indentazione coerente in tutto il file?
- [ ] Il formattatore automatico è configurato ed eseguito?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[naming|Nomi Significativi]] | complementare | Nomi chiari migliorano la leggibilità come la formattazione |
| [[small-functions|Funzioni]] | correlato | Funzioni piccole migliorano la formattazione verticale |
| [[refactoring-definition|Refactoring]] | correlato | Il refactoring mantiene la formattazione pulita |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 5 | p. 75-92 | Formatting: verticale, orizzontale, regole del team |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
