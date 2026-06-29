---
dg-publish: true
graph-id: "rename-method"
category: "refactoring"
tags: [refactoring, refactoring]
created: 2026-06-29
---

# Rename Method

> **Categoria**: refactoring
> **Priorita**: HIGH
> **ID Grafo**: `refactoring-rename-method`

---

## Descrizione

Cambia il nome di un metodo per rivelare meglio il suo scopo. E il refactoring piu comune e fondamentale: se un nome non comunica chiaramente cosa fa il metodo, va rinominato. Un buon nome elimina la necessita di commenti e rende il codice auto-documentante. Gli IDE moderni rendono questa operazione banale con automatic refactoring (rename symbol).

## Quando usarlo

- Quando il nome non descrive adeguatamente cosa fa il metodo
- Quando un commento e necessario per spiegare cosa fa il metodo (il nome dovrebbe bastare)
- Quando il comportamento del metodo e cambiato ma il nome e rimasto quello vecchio
- Quando un collega fraintende cosa fa il metodo basandosi sul nome
- Durante code review, quando il nome e ambiguo, generico o fuorviante

## Quando NON usarlo

- Quando il metodo fa parte di un'API pubblica stabile e il nome e un contratto (valutare deprecation)
- Quando il metodo e sovrascritto in molte sottoclassi (rinominare tutte le sovrascritture)
- Quando si ha un nome accettabile e non c'e confusione (meglio investire tempo altrove)
- Quando il problema e che il metodo fa troppe cose (preferire Extract Method prima)

## Vantaggi

- Migliora immediatamente la leggibilita e la manutenibilita del codice
- Elimina la necessita di commenti esplicativi
- Rende il codice auto-documentante
- Costo bassissimo con IDE moderni (rename refactoring automatico)
- Previene errori di interpretazione da parte di chi manutiene il codice

## Svantaggi

- Modifica la storia del version control (il metodo appare come nuovo se rinominato senza seguire la cronologia)
- Puo rompere i chiamanti esterni se il metodo fa parte di un'interfaccia pubblica
- Richiede coordinazione in team se molti sviluppatori hanno il file aperto
- Puo generare conflitti di merge in branch paralleli

## Regole

1. Il nome deve comunicare COSA fa il metodo, non COME lo fa (dettaglio implementativo)
2. Usare verbi per metodi che eseguono azioni (`calculateTotal()`, `saveToDatabase()`)
3. Usare verbi alla terza persona per query (`isEmpty()`, `containsKey()`)
4. Mantenere la consistenza con la convenzione di naming gia usata nel progetto
5. Se non si riesce a trovare un nome breve e chiaro, il metodo probabilmente fa troppe cose (estrarre)

## Best Practices

- Preferire nomi di metodi che possono essere letti come frasi complete nel contesto del chiamante
- Includere il nome dell'oggetto restituito per i getter (`getEmployeeName()` non `getName()` se ambiguo)
- Usare JavaBeans naming convention per getter/setter (`getX()`, `setX()`, `isX()`)
- Evitare nomi generici come `process()`, `handle()`, `doAction()`: non dicono nulla
- Usare coppie consistenti: `open/close`, `save/load`, `add/remove`, `start/stop`

## Errori comuni

- Rinominare ma non aggiornare JavaDoc o commenti che si riferivano al vecchio nome
- Usare nomi troppo lunghi che violano la leggibilita (meglio di un nome troppo corto, ma estrarre metodo se serve)
- Usare abbreviazioni criptiche (`calcTotAmt()` invece di `calculateTotalAmount()`)
- Non rinominare per paura di rompere il codice (gli IDE moderni lo fanno in modo sicuro)

## Esempi

### ✅ Buon esempio

```java
public class Invoice {
    private List<LineItem> items;

    // Buon nome: descrive esattamente cosa calcola
    public double calculateTotalAmount() {
        return items.stream()
            .mapToDouble(item -> item.getQuantity() * item.getUnitPrice())
            .sum();
    }

    // Buon nome: descrive cosa fa, non come lo fa
    public void applyDiscount(double percentage) {
        items.forEach(item -> item.applyDiscount(percentage));
    }
}

// Uso chiaro
public class BillingService {
    public void processInvoice(Invoice invoice) {
        double total = invoice.calculateTotalAmount();
        invoice.applyDiscount(0.1);
        System.out.println("Total after discount: " + total);
    }
}
```

Spiegazione: `calculateTotalAmount()` dice esattamente cosa calcola. `applyDiscount()` dice cosa fa senza rivelare l'implementazione.

### ❌ Cattivo esempio

```java
public class Invoice {
    private List<LineItem> items;

    // Cattivo nome: non dice cosa calcola, solo che calcola qualcosa
    public double calc() {
        return items.stream()
            .mapToDouble(item -> item.getQuantity() * item.getUnitPrice())
            .sum();
    }

    // Cattivo nome: non dice quale sconto, a cosa, in quali condizioni
    public void dsc() {
        items.forEach(item -> item.applyDiscount(0.1));
    }

    // Cattivo nome: genera (cosa?), info (quale informazione?)
    public String genInfo() {
        return "Total: " + calc() + ", Items: " + items.size();
    }
}
```

Spiegazione: `calc()`, `dsc()`, `genInfo()` non comunicano nulla. Chi legge il codice deve aprire il metodo per capire cosa fa. Le abbreviazioni sono criptiche e ambigue.

## Checklist

- [ ] Identificato il metodo con nome inadeguato
- [ ] Nuovo nome scelto che comunica chiaramente lo scopo
- [ ] IDE rename refactoring usato per aggiornare tutte le referenze
- [ ] Sovrascritture nelle sottoclassi rinominato (se presente)
- [ ] JavaDoc e commenti aggiornati con il nuovo nome
- [ ] Test verificano che tutto funzioni con il nuovo nome
- [ ] Nome verificato contro le convenzioni del progetto
- [ ] Team informato del cambiamento se il metodo e ampiamente usato

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[extract-method|Extract Method]] | prerequisite | Estrarre prima se il metodo fa troppe cose |
| [[separate-query-from-modifier|Separate Query From Modifier]] | related | Spesso rinominare dopo aver separato query e modifier |
| [[rename-variable|Rename Variable]] | related | Lo stesso principio applicato alle variabili |
| [[self-documenting-code|Self-Documenting Code]] | parent | Il naming e il fondamento del codice auto-documentante |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler, 2nd ed.) | 10 | -- | Rename Method |
| Refactoring (Fowler, 1st ed.) | 10 | -- | Rename Method |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
