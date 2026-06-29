---
dg-publish: true
graph-id: "readability"
category: "principle"
tags: [principle, clean-code]
created: 2026-06-29
---

# Readability

> **Categoria**: principle
> **Priorità**: CRITICAL
> **ID Grafo**: `readability`

---

## Descrizione

Il codice viene letto molto più spesso di quanto viene scritto (rapporto superiore a 10:1). Rendere il codice facile da leggere lo rende automaticamente più facile da scrivere, mantenere e debuggare. La leggibilità è la qualità più importante del codice — scrivere per lettori umani, non per la macchina. Il compilatore/interprete accetterà qualsiasi codice sintatticamente valido, ma solo il codice leggibile è manutenibile.

## Quando usarlo

- In ogni riga di codice scritta per un codebase condiviso
- Durante le code review: il criterio principale dovrebbe essere "questo codice è chiaro?"
- Nel refactoring di codice legacy: migliorare la leggibilità è spesso il primo passo
- Quando si scrivono API pubbliche e librerie
- Nella documentazione e negli esempi di codice

## Quando NON usarlo

- In codice generato automaticamente (non destinato a lettura umana)
- In script temporanei monouso che verranno eliminati dopo l'uso
- In contesti dove la performance è critica e l'ottimizzazione richiede codice meno leggibile (con commenti esplicativi)
- In codice di configurazione minimale dove la struttura è auto-evidente

## Vantaggi

- Riduzione del costo di manutenzione: il codice leggibile è più economico da mantenere
- Onboarding più rapido: nuovi sviluppatori comprendono il codice più velocemente
- Meno bug: codice chiaro riduce le misinterpretazioni
- Code review più veloci: i reviewer comprendono le modifiche in meno tempo
- Auto-documentazione: la leggibilità riduce la necessità di commenti
- Facilità di refactoring: è più sicuro modificare codice che si capisce

## Svantaggi

- Richiede più tempo iniziale per scrivere codice leggibile
- Può entrare in conflitto con ottimizzazioni di performance
- Soggettività: ciò che è leggibile per uno può non esserlo per un altro
- Richiede disciplina e standard di team condivisi

## Regole

1. Il codice deve essere scritto per essere letto da esseri umani, non solo per essere eseguito dalla macchina
2. Usare nomi significativi per variabili, funzioni, classi (vedi Meaningful Names)
3. Mantenere le funzioni piccole (vedi Small Functions)
4. Una funzione deve fare una cosa sola (vedi Do One Thing)
5. Rispettare un livello di astrazione per funzione (vedi One Level of Abstraction)
6. Il codice deve raccontare una storia, non elencare istruzioni
7. La struttura del codice deve riflettere la struttura del problema
8. Eliminare commenti superflui: se il codice ha bisogno di un commento per essere capito, non è abbastanza leggibile

## Best Practices

- Formattare il codice in modo consistente (usare formattatori automatici)
- Usare spaziatura verticale per separare concetti diversi
- Raggruppare codice correlato in blocchi logici
- Preferire espressioni chiare a espressioni compatte e criptiche
- Usare costanti nominate invece di numeri magici
- Mantenere le righe entro limiti di lunghezza ragionevoli (80-120 caratteri)
- Preferire chiarezza a brevità: `if (isEmpty(str))` meglio di `if (str == null || str.isEmpty())`

## Errori comuni

- Scrivere codice "intelligente" difficile da capire (one-liner che richiedono decodifica)
- Usare abbreviazioni criptiche solo per risparmiare battute
- Annidare condizioni e cicli oltre 2-3 livelli
- Mischiare lingue nel codice (es. inglese per i nomi e italiano per i commenti)
- Omettere casi limite perché "tanto non succedono mai"
- Non separare responsabilità, creando funzioni che fanno troppe cose

## Esempi

### ✅ Buon esempio

```java
public class ShoppingCart {
    private List<Item> items = new ArrayList<>();

    public void addItem(Item item) {
        if (item == null) {
            throw new IllegalArgumentException("Item must not be null");
        }
        if (isItemAlreadyInCart(item)) {
            increaseQuantity(item);
        } else {
            items.add(item);
        }
    }

    public BigDecimal calculateTotal() {
        return items.stream()
                .map(Item::getPrice)
                .reduce(BigDecimal.ZERO, BigDecimal::add);
    }

    public boolean hasItems() {
        return !items.isEmpty();
    }

    private boolean isItemAlreadyInCart(Item item) {
        return items.stream()
                .anyMatch(i -> i.getId().equals(item.getId()));
    }

    private void increaseQuantity(Item item) {
        items.stream()
                .filter(i -> i.getId().equals(item.getId()))
                .findFirst()
                .ifPresent(Item::incrementQuantity);
    }
}
```

Il codice racconta una storia chiara: aggiunta di item al carrello, calcolo totale, verifica presenza. Ogni metodo ha un nome descrittivo. Il flusso è lineare. Un lettore capisce lo scopo di ogni parte senza sforzo.

### ❌ Cattivo esempio

```java
public class Cart {
    private List<I> is = new ArrayList<>(); // Nomi criptici

    public void a(I i) {                     // "add"? "append"?
        if (i != null) {
            boolean f = false;               // Cosa significa "f"?
            for (I x : is) {
                if (x.id().equals(i.id())) {
                    x.q();                   // "q"? "quantify"? "query"?
                    f = true;
                    break;
                }
            }
            if (!f) {
                is.add(i);
            }
        }
    }

    public BigDecimal c() {                  // "calculate"? "cost"?
        BigDecimal t = BigDecimal.ZERO;
        for (I i : is) {
            t = t.add(i.p());                // "p" = price?
        }
        return t;
    }
}
```

Nomi di una lettera, nessuna indicazione di scopo, la logica è sepolta in un loop annidato. Il lettore deve decodificare ogni riga mentalmente. Anche se funziona, è impossibile da mantenere.

## Checklist

- [ ] Il codice può essere letto come una storia lineare
- [ ] Variabili, funzioni e classi hanno nomi che rivelano l'intenzione
- [ ] Non ci sono abbreviazioni criptiche o nomi di una lettera
- [ ] Le funzioni sono sufficientemente piccole da essere lette in un colpo d'occhio
- [ ] La formattazione è consistente (spaziatura, indentazione, lunghezza righe)
- [ ] Non ci sono commenti che spiegano codice non chiaro
- [ ] Un altro sviluppatore può capire il codice senza parlare con l'autore

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[naming|Naming]] | prerequisite | Nomi significativi sono il fondamento della leggibilità |
| [[small-functions|Small Functions]] | complementary | Funzioni piccole migliorano la leggibilità |
| [[one-level-of-abstraction|One Level of Abstraction]] | complementary | Astrazione uniforme rende il codice narrativo |
| [[boy-scout-rule|Boy Scout Rule]] | practice | Migliorare la leggibilità è un atto continuo |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | Ch. 1 | p. 1-16 | Clean Code — il rapporto lettura/scrittura e l'importanza della leggibilità |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
