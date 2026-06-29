---
dg-publish: true
graph-id: "extract-method"
category: "refactoring"
tags: [refactoring, clean-code, refactoring-(fowler)]
created: 2026-06-29
---

# Extract Method

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `refactoring-extract-method`

---

## Descrizione

Trasforma un frammento di codice in un metodo il cui nome ne spiega lo scopo. È il refactoring piu fondamentale: estrarre blocchi di codice in metodi separati con nomi descrittivi migliora la leggibilita, elimina la necessita di commenti e rende il codice auto-documentante. L'estrazione deve preservare il comportamento originale; il frammento estratto viene sostituito da una chiamata al nuovo metodo.

## Quando usarlo

- Un metodo e troppo lungo e supera la soglia di complessita visiva (tipicamente 10-15 righe).
- Un blocco di codice richiede un commento per spiegare cosa fa.
- Lo stesso frammento di codice appare in piu punti (candidato per riuso).
- Un metodo contiene piu di un livello di astrazione.
- Si vuole preparare il terreno per altri refactoring come Replace Temp with Query o Move Method.

## Quando NON usarlo

- Il frammento di codice e gia piccolo e autoesplicativo (meglio Inline Method).
- Estrarre il frammento richiederebbe troppi parametri di contesto, peggiorando la leggibilita.
- Il frammento viene eseguito in un hot-path critico per le performance e l'estrazione introduce overhead di chiamata (raro nella pratica ma da considerare in Java con metodi molto piccoli chiamati milioni di volte).
- Si sta lavorando su codice legacy senza test di copertura sufficienti.

## Vantaggi

- Migliora la leggibilita: il nome del metodo sostituisce il commento.
- Riduce la duplicazione: il codice estratto puo essere riutilizzato.
- Facilita il testing: i metodi piccoli sono piu facili da testare individualmente.
- Aumenta il livello di astrazione del metodo chiamante.
- Favorisce il riuso e la composizione.

## Svantaggi

- Un uso eccessivo puo frammentare la logica in troppi metodi microscopici.
- Puo introdurre overhead di chiamata in contesti estremamente performance-sensitive.
- Se il metodo estratto accetta troppi parametri, potrebbe segnalare che il raggruppamento non e corretto.

## Regole

1. Il nome del metodo estratto DEVE descrivere cosa fa il codice, non come lo fa.
2. Il metodo estratto NON DEVE essere piu lungo del metodo originale dopo l'estrazione.
3. Ogni variabile temporanea usata solo nel blocco estratto DEVE diventare una variabile locale del nuovo metodo.
4. Se una variabile viene modificata dal blocco estratto, valutare se restituirla come valore di ritorno o passarla come parametro (preferire il ritorno).
5. Il metodo estratto DEVE compilare e superare i test prima di procedere al passo successivo.

## Best Practices

- Dare la priorita all'estrazione di blocchi che rappresentano un concetto logico unitario.
- Usare gli strumenti di refactoring dell'IDE per l'estrazione automatica e la gestione delle variabili.
- Dopo l'estrazione, verificare che il metodo chiamante mantenga lo stesso livello di astrazione.
- Considerare l'estrazione anche quando il blocco appare una sola volta, se migliora la leggibilita.
- Preferire metodi `private` statici se non dipendono dallo stato dell'istanza.

## Errori comuni

- Estrarre un metodo con troppi parametri (odore di Feature Envy o mancanza di una classe appropriata).
- Dare nomi generici come `processData()` o `doSomething()` che non spiegano lo scopo.
- Estrarre codice che modifica variabili in piu punti dello scope esterno, creando dipendenze nascoste.
- Non aggiornare i riferimenti alle variabili locali dopo l'estrazione, causando errori di compilazione.

## Esempi

### ✅ Buon esempio

```java
public class InvoiceService {

    public void printInvoice(Order order) {
        double total = calculateTotal(order);
        printHeader(order.getCustomer());
        System.out.printf("Totale: %.2f%n", total);
    }

    private double calculateTotal(Order order) {
        double subtotal = calculateSubtotal(order);
        double afterDiscount = applyDiscount(subtotal, order.getCustomer());
        return applyTax(afterDiscount, order.getCustomer().getAddress());
    }

    private double calculateSubtotal(Order order) {
        double subtotal = 0.0;
        for (Item item : order.getItems()) {
            subtotal += item.getPrice() * item.getQuantity();
        }
        return subtotal;
    }

    private double applyDiscount(double amount, Customer customer) {
        return customer.isPremium() ? amount * 0.90 : amount * 0.95;
    }

    private double applyTax(double amount, Address address) {
        return "CA".equals(address.getState()) ? amount * 1.08 : amount * 1.05;
    }

    private void printHeader(Customer customer) {
        System.out.printf("Fattura per: %s%n", customer.getName());
        System.out.printf("Data: %s%n", LocalDate.now());
    }
}
```

Il metodo `printInvoice` opera a un singolo livello di astrazione e ogni sotto-calcolo e stato estratto in un metodo separato con nome descrittivo. Ogni metodo e testabile individualmente e riutilizzabile.

### ❌ Cattivo esempio

```java
public class InvoiceService {

    public void printInvoice(Order order) {
        double basePrice = 0.0;
        for (Item item : order.getItems()) {
            basePrice += item.getPrice() * item.getQuantity();
        }
        double discount;
        if (order.getCustomer().isPremium()) {
            discount = basePrice * 0.10;
        } else {
            discount = basePrice * 0.05;
        }
        double tax;
        if (order.getCustomer().getAddress().getState().equals("CA")) {
            tax = (basePrice - discount) * 0.08;
        } else {
            tax = (basePrice - discount) * 0.05;
        }
        double total = basePrice - discount + tax;
        System.out.printf("Fattura per: %s%n", order.getCustomer().getName());
        System.out.printf("Totale: %.2f%n", total);
        System.out.printf("Data: %s%n", LocalDate.now());
    }
}
```

Il metodo mescola piu livelli di astrazione: calcolo del prezzo base, logica di sconto, logica di tassa e formattazione dell'output. Il codice e difficile da leggere, testare e riutilizzare. Qualsiasi modifica a sconti o tasse richiede di intervenire su questo metodo.

## Checklist

- [ ] Il nome del metodo estratto descrive lo scopo, non l'implementazione.
- [ ] Il metodo chiamante mantiene un livello di astrazione coerente.
- [ ] Le variabili temporanee sono state correttamente migrate o rimosse.
- [ ] Il metodo estratto compila e supera tutti i test.
- [ ] Il numero di parametri e contenuto (idealmente <= 3).
- [ ] Il metodo estratto fa una sola cosa (Single Responsibility a livello di metodo).

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[inline-method|Inline Method]] | opposto | Quando un metodo e trasparente, Inline Method e l'alternativa a Extract Method |
| [[replace-temp-with-query|Replace Temp with Query]] | propedeutico | Spesso usato prima di Extract Method per eliminare variabili temporanee |
| [[move-method|Move Method]] | complementare | Dopo l'estrazione, il metodo puo essere spostato in una classe piu appropriata |
| [[extract-class|Extract Class]] | estende | Stessa logica applicata a livello di classe |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler, 2nd ed.) | 6 | p.150 | Composing Methods -- Extract Method |
| Clean Code (Martin) | 3 | p.35 | Regole per metodi piccoli e con un solo livello di astrazione |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
