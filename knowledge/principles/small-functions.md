---
dg-publish: true
graph-id: "small-functions"
category: "principle"
tags: [principle, clean-code]
created: 2026-06-29
---

# Small Functions

> **Categoria**: principle
> **Priorità**: HIGH
> **ID Grafo**: `small-functions`

---

## Descrizione

Le funzioni devono essere molto piccole, idealmente meno di 20 righe, spesso solo 2-4 righe. I blocchi all'interno di `if`, `else`, `while` devono essere lunghi una riga (una chiamata a funzione). Il livello di indentazione non deve superare 1-2 livelli. Funzioni piccole sono più facili da leggere, testare e mantenere.

## Quando usarlo

- Sempre, per ogni funzione scritta in un codebase mantenuto
- Durante il refactoring di funzioni monolitiche (spaghetti code)
- Quando una funzione supera le 20-30 righe: è un segnale d'allarme
- In code review, quando si incontrano funzioni che richiedono scrolling per essere lette

## Quando NON usarlo

- In funzioni che implementano algoritmi matematici complessi e lineari che perderebbero leggibilità se spezzati
- In funzioni di utility che eseguono operazioni sequenziali su dati con performance critica (dove ogni chiamata di funzione ha overhead misurabile)
- In hot path di sistemi embedded o real-time con stack limitato

## Vantaggi

- Leggibilità radicalmente migliore: una funzione piccola si legge in un colpo d'occhio
- Facilità di test: funzioni piccole hanno pochi percorsi da testare
- Riutilizzo: funzioni piccole e focalizzate sono naturalmente riutilizzabili
- Isolamento dei bug: un errore è più facile da localizzare
- Incoraggia la composizione: funzioni piccole si combinano per creare comportamenti complessi

## Svantaggi

- Rischio di proliferazione di funzioni: troppe funzioni tiny possono frammentare la logica
- Può rendere il flusso meno lineare se la scomposizione è eccessiva
- Overhead di chiamata in contesti dove le performance sono critiche
- Richiede disciplina e pratica per trovare il giusto livello di granularità

## Regole

1. Una funzione non dovrebbe superare le 20 righe (idealmente 2-4 righe)
2. I blocchi `if`, `else`, `while`, `for` devono contenere una sola riga (una chiamata a funzione)
3. Il livello di indentazione non deve superare 1 (massimo 2)
4. Ogni funzione deve avere esattamente uno scopo (vedi Do One Thing)
5. Una funzione troppo lunga è quasi sempre prova che fa troppe cose

## Best Practices

- Estrarre blocchi interni in funzioni nominate con nomi descrittivi
- Se una funzione ha bisogno di commenti per spiegare sezioni, estrarla in funzioni più piccole
- Usare funzioni di estrazione per eliminare i livelli di indentazione profondi
- Preferire funzioni che si leggono come una narrazione dall'alto verso il basso
- Non aver paura di funzioni di 2-3 righe: sono il gold standard

## Errori comuni

- Scrivere funzioni di 40-50 righe "perché fa tutto correlato"
- Annidare if/else per più di 2 livelli
- Avere funzioni con blocchi lunghi dentro condizioni
- Giustificare funzioni lunghe con "tanto c'è un commento che spiega le sezioni"
- Tenere funzioni lunghe per paura dell'overhead delle chiamate

## Esempi

### ✅ Buon esempio

```java
public class OrderProcessor {

    public void process(List<Order> orders) {
        for (Order order : orders) {
            if (order.isValid()) {
                processValidOrder(order);
            }
        }
    }

    private void processValidOrder(Order order) {
        BigDecimal total = calculateTotal(order);
        applyDiscount(order, total);
        sendConfirmation(order);
    }

    private BigDecimal calculateTotal(Order order) {
        return order.getItems().stream()
                .map(Item::getPrice)
                .reduce(BigDecimal.ZERO, BigDecimal::add);
    }

    private void applyDiscount(Order order, BigDecimal total) {
        if (total.compareTo(new BigDecimal("100")) > 0) {
            order.applyDiscount(new BigDecimal("0.1"));
        }
    }

    private void sendConfirmation(Order order) {
        // ...
    }
}
```

Ogni funzione è piccola (2-5 righe), ha un solo livello di indentazione e fa una cosa sola. Il flusso si legge dall'alto verso il basso come una narrazione.

### ❌ Cattivo esempio

```java
public class OrderProcessor {

    public void process(List<Order> orders) {
        BigDecimal grandTotal = BigDecimal.ZERO;
        for (Order order : orders) {
            if (order.isValid()) {
                // Calculate total
                BigDecimal total = BigDecimal.ZERO;
                for (Item item : order.getItems()) {
                    total = total.add(item.getPrice());
                }
                // Apply discount if total > 100
                if (total.compareTo(new BigDecimal("100")) > 0) {
                    total = total.multiply(new BigDecimal("0.9"));
                    System.out.println("Discount applied to order " + order.getId());
                }
                order.setTotal(total);
                // Send email confirmation
                EmailService email = new EmailService();
                email.send(order.getCustomerEmail(), "Confirmation", "Your order: " + total);
                grandTotal = grandTotal.add(total);
            }
        }
        System.out.println("Grand total: " + grandTotal);
    }
}
```

La funzione `process` è troppo lunga, mescola diversi livelli di astrazione, ha blocchi annidati e commenti che segnalano la necessità di estrarre funzioni. Non si capisce il flusso senza leggere l'intero metodo.

## Checklist

- [ ] La funzione non supera le 20 righe
- [ ] Il livello di indentazione massimo è 1 (al massimo 2)
- [ ] I blocchi if/else/while/for contengono singole chiamate a funzione
- [ ] Non ci sono commenti che dividono la funzione in sezioni
- [ ] Ogni funzione ha esattamente uno scopo ben definito

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[do-one-thing|Do One Thing]] | prerequisite | Funzioni piccole sono possibili solo se fanno una cosa sola |
| [[one-level-of-abstraction|One Level of Abstraction]] | complementary | Funzioni piccole richiedono un livello di astrazione per funzione |
| [[readability|Readability]] | related | Funzioni piccole migliorano drasticamente la leggibilità |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | Ch. 3 | p. 43-74 | Functions — la regola delle funzioni piccole e indentazione ridotta |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
