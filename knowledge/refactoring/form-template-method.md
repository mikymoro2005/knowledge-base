---
dg-publish: true
graph-id: "form-template-method"
category: "refactoring"
tags: [refactoring, refactoring]
created: 2026-06-29
---

# Form Template Method

> **Categoria**: refactoring
> **Priorita**: MEDIUM
> **ID Grafo**: `refactoring-form-template-method`

---

## Descrizione

Unifica due metodi in sottoclassi diverse che eseguono passi simili nello stesso ordine, ma con dettagli implementativi differenti. L'algoritmo scheletro (skeleton) viene spostato in un metodo nella superclasse, mentre le sottoclassi sovrascrivono passi specifici. Implementa il Template Method design pattern, separando la struttura invariante dell'algoritmo dai dettagli variabili.

## Quando usarlo

- Quando due metodi in sottoclassi diverse eseguono la stessa sequenza di operazioni ma con implementazioni diverse per ogni passo
- Quando si identifica duplicazione nell'ordine dei passi tra metodi di classi sorelle
- Quando si vuole garantire che tutte le sottoclassi eseguano un algoritmo nella stessa sequenza
- Quando l'algoritmo e stabile ma i singoli passi possono variare

## Quando NON usarlo

- Quando i metodi nelle sottoclassi hanno struttura troppo diversa (pochi passi in comune)
- Quando l'ordine dei passi varia tra sottoclassi (Template Method richiede ordine fisso)
- Quando si ha una sola sottoclasse (non c'e ancora bisogno di astrarre)
- Quando i passi comuni sono banali e non giustificano l'introduzione del pattern

## Vantaggi

- Elimina la duplicazione della struttura algoritmica tra sottoclassi
- Rende esplicito l'algoritmo a livello di superclasse (contratto visibile)
- Le sottoclassi si concentrano solo sui dettagli che variano
- Applica il principio Hollywood: "Don't call us, we'll call you"

## Svantaggi

- Aumento del numero di metodi astratti nella superclasse
- L'ereditarieta puo diventare rigida: difficile cambiare l'ordine dei passi per una sola sottoclasse
- Puo portare a gerarchie profonde se si combinano piu Template Method
- Richiede familiarita con il pattern per essere compreso dai manutentori

## Regole

1. Identificare i due metodi simili nelle sottoclassi
2. Scomporre ogni metodo in passi distinti usando Extract Method
3. Assicurarsi che i passi abbiano la stessa firma in entrambe le sottoclassi
4. Applicare Pull Up Method per spostare il metodo scheletro nella superclasse
5. Dichiarare i passi variabili come metodi astratti (o con default) nella superclasse
6. Rimuovere i metodi duplicati dalle sottoclassi, lasciando solo le implementazioni dei singoli passi

## Best Practices

- Identificare i passi invarianti (uguali in tutte le sottoclassi) e implementarli nella superclasse
- Identificare i passi varianti e dichiararli astratti o con implementazione di default
- Mantenere il template method final (o non sovrascrivibile) per preservare la struttura dell'algoritmo
- Documentare il contratto del template method: quali passi sono obbligatori, quali opzionali
- Preferire hook methods (metodi con default vuoto) per passi opzionali invece di astratti

## Errori comuni

- Dichiarare il template method sovrascrivibile, permettendo alle sottoclassi di alterare la struttura
- Non estrarre tutti i passi, lasciando logica mista nel template method
- Creare un template method troppo lungo con troppi passi astratti
- Usare Template Method quando Strategy sarebbe piu appropriato (variazione di un singolo passo)

## Esempi

### ✅ Buon esempio

```java
public abstract class RecordProcessor {

    // Template method: algoritmo scheletro (final per preservare la struttura)
    public final void processRecord(Record record) {
        Record validated = validate(record);
        Record enriched = enrich(validated);
        if (isEligible(enriched)) {
            save(enriched);
            notify(enriched);
        } else {
            handleRejection(enriched);
        }
    }

    // Passi concreti (invarianti tra sottoclassi)
    private Record validate(Record record) {
        if (record == null || !record.isValid()) {
            throw new IllegalArgumentException("Invalid record");
        }
        return record;
    }

    // Passi astratti (variano per sottoclasse)
    protected abstract Record enrich(Record record);
    protected abstract boolean isEligible(Record record);
    protected abstract void save(Record record);
    protected abstract void notify(Record record);

    // Hook method (opzionale, default vuoto)
    protected void handleRejection(Record record) {
        // Default: nessuna azione per record non idonei
    }
}

public class InvoiceProcessor extends RecordProcessor {
    @Override
    protected Record enrich(Record record) {
        record.setField("type", "INVOICE");
        record.setField("currency", "EUR");
        return record;
    }

    @Override
    protected boolean isEligible(Record record) {
        return "APPROVED".equals(record.getField("status"));
    }

    @Override
    protected void save(Record record) {
        invoiceRepository.save(new Invoice(record));
    }

    @Override
    protected void notify(Record record) {
        notificationService.sendInvoiceNotification(record);
    }
}
```

Spiegazione: `processRecord()` e il template method nella superclasse. Definisce l'algoritmo in 5 passi. `InvoiceProcessor` fornisce solo le implementazioni dei passi variabili. La struttura dell'algoritmo e preservata e non duplicata.

### ❌ Cattivo esempio

```java
public class InvoiceProcessor {
    public void processRecord(Record record) {
        // Validazione
        if (record == null || !record.isValid()) {
            throw new IllegalArgumentException("Invalid record");
        }
        // Arricchimento
        record.setField("type", "INVOICE");
        record.setField("currency", "EUR");
        // Verifica eleggibilita
        if ("APPROVED".equals(record.getField("status"))) {
            // Salvataggio
            invoiceRepository.save(new Invoice(record));
            // Notifica
            notificationService.sendInvoiceNotification(record);
        }
    }
}

public class PaymentProcessor {
    public void processRecord(Record record) {
        // Validazione
        if (record == null || !record.isValid()) {
            throw new IllegalArgumentException("Invalid record");
        }
        // Arricchimento
        record.setField("type", "PAYMENT");
        record.setField("method", "CREDIT_CARD");
        // Verifica eleggibilita
        if ("COMPLETED".equals(record.getField("status"))) {
            // Salvataggio
            paymentRepository.save(new Payment(record));
            // Notifica
            notificationService.sendPaymentNotification(record);
        }
    }
}
```

Spiegazione: La struttura dell'algoritmo (validazione -> arricchimento -> verifica -> salvataggio -> notifica) e duplicata in entrambe le classi. Ogni modifica all'ordine dei passi richiede aggiornamenti in tutte le classi. Il codice viola DRY palesemente.

## Checklist

- [ ] Identificati due metodi simili in sottoclassi diverse
- [ ] Metodi scomposti in passi con stessa firma tramite Extract Method
- [ ] Passi invarianti implementati nella superclasse (concreti/privati)
- [ ] Passi varianti dichiarati come astratti nella superclasse
- [ ] Template method creato nella superclasse (final se possibile)
- [ ] Metodi duplicati rimossi dalle sottoclassi
- [ ] Ogni sottoclasse implementa solo i passi che varia
- [ ] Test verificano l'algoritmo completo in ogni sottoclasse

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[template-method-pattern|Template Method Pattern]] | parent | Design pattern implementato da questo refactoring |
| [[pull-up-method|Pull Up Method]] | prerequisite | Usato per spostare il metodo nella superclasse |
| [[extract-method|Extract Method]] | prerequisite | Usato per isolare i singoli passi |
| [[replace-conditional-with-polymorphism|Replace Conditional with Polymorphism]] | complements | Spesso usato insieme per eliminare condizionali |
| [[strategy-pattern|Strategy Pattern]] | alternative | Alternativa basata su composizione invece di ereditarieta |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler, 2nd ed.) | 11 | -- | Form Template Method |
| Refactoring (Fowler, 1st ed.) | 11 | -- | Form Template Method |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
