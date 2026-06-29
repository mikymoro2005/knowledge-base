---
dg-publish: true
graph-id: "replace-inheritance-with-delegation"
category: "refactoring"
tags: [refactoring, refactoring]
created: 2026-06-29
---

# Replace Inheritance With Delegation

> **Categoria**: refactoring
> **Priorita**: MEDIUM
> **ID Grafo**: `refactoring-replace-inheritance-with-delegation`

---

## Descrizione

Sostituisce una relazione di ereditarieta (extends) con composizione e delega: la classe che prima era sottoclasse riceve un campo del tipo dell'ex-superclasse e delega a quel campo le chiamate desiderate. Applica il principio "composizione sopra ereditarieta" (composition over inheritance) nella pratica, risolvendo casi in cui la sottoclasse usa solo una parte dell'interfaccia della superclasse o rifiuta dati/comportamento ereditati.

## Quando usarlo

- Quando una sottoclasse usa solo una parte dell'interfaccia della superclasse
- Quando una sottoclasse viola il Principio di Sostituzione di Liskov (LSP): non puo essere usata ovunque la superclasse sia attesa
- Quando la sottoclasse sovrascrive metodi solo per lanciare eccezioni (UnsupportedOperationException)
- Quando l'ereditarieta e stata usata solo per riutilizzare codice (implementation inheritance), non per modeling
- Quando la superclasse ha stato che la sottoclasse non dovrebbe avere

## Quando NON usarlo

- Quando esiste una vera relazione IS-A (es. `Manager extends Employee`)
- Quando la sottoclasse usa tutta l'interfaccia della superclasse senza rifiutare nulla
- Quando la sostituzione violerebbe il Principio di Sostituzione di Liskov (LSP)
- Quando la delega renderebbe il codice piu complesso dell'ereditarieta (troppi metodi deleganti)
- Quando la superclasse e progettata specificamente per essere estesa (framework, classi astratte)

## Vantaggi

- Elimina dipendenze non necessarie dall'implementazione della superclasse
- Previene l'ereditarieta di comportamenti indesiderati
- Rende esplicita la relazione Has-A invece di una relazione IS-A fittizia
- Riduce l'accoppiamento: la classe delegante e accoppiata solo all'interfaccia, non all'implementazione
- Permette di cambiare la classe delegata a runtime (se si usa un'interfaccia)

## Svantaggi

- Aumenta la quantita di codice boilerplate (metodi deleganti)
- Richiede di mantenere manualmente la corrispondenza dei metodi delegati
- Perde i benefici del polimorfismo per sostituzione (non e piu un subtype)
- Puo rendere la navigazione del codice meno immediata (bisogna seguire la delega)

## Regole

1. Creare un campo privato nella sottoclasse del tipo della superclasse
2. Inizializzare il campo con `this` nel costruttore (fase intermedia: doppia relazione)
3. Aggiungere metodi deleganti per i metodi della superclasse che servono
4. Rimuovere la relazione extends dalla dichiarazione di classe
5. Rimuovere le chiamate a super.xxx() sostituendole con calls al campo delegato
6. Modificare i chiamanti che usano il tipo della superclasse (se necessario)

## Best Practices

- Iniziare con i metodi piu usati della superclasse, delegare gradualmente
- Valutare se introdurre un'interfaccia che la classe delegante e il delegato condividono
- Usare l'IDE per generare i metodi deleganti automaticamente
- Considerare se il pattern State o Strategy si applica meglio dopo la trasformazione
- Documentare perche l'ereditarieta non era appropriata

## Errori comuni

- Lasciare residui di ereditarieta (extends dimenticato, chiamate a super residue)
- Dimenticare di delegare metodi critici della superclasse, alterando il comportamento
- Creare una classe delegante che e piu accoppiata all'implementazione di prima
- Non aggiornare i chiamanti esterni che si aspettano il tipo della superclasse

## Esempi

### ✅ Buon esempio

```java
// Invece di estendere java.util.Stack (che estende Vector),
// usiamo composizione per esporre solo il comportamento stack

import java.util.ArrayDeque;
import java.util.Deque;

public class Stack<T> {
    private final Deque<T> delegate = new ArrayDeque<>();

    public void push(T element) {
        delegate.addLast(element);
    }

    public T pop() {
        return delegate.removeLast();
    }

    public T peek() {
        return delegate.getLast();
    }

    public boolean isEmpty() {
        return delegate.isEmpty();
    }

    public int size() {
        return delegate.size();
    }
}
```

Spiegazione: Invece di estendere `Stack extends Vector` (che espone metodi non pertinenti come `insertElementAt()`, `removeElementAt()`), la nuova classe `Stack` delega a un `Deque` interno, esponendo solo l'interfaccia stack desiderata.

### ❌ Cattivo esempio

```java
// Ereditarietà inappropriata: Stack eredita tutto il comportamento di Vector
import java.util.Stack;

public void misuseStack() {
    Stack<String> stack = new Stack<>();
    stack.push("first");
    stack.push("second");

    // Violazione dell'invariante stack: posso inserire in mezzo!
    stack.insertElementAt("third", 0); // Ereditato da Vector

    // L'ordine LIFO e' rotto
    System.out.println(stack.pop()); // Stampa "second", non "third" come ci si aspetterebbe
    System.out.println(stack.pop()); // Stampa "first"
}
```

Spiegazione: Estendendo `Vector`, `Stack` eredita metodi che violano il contratto LIFO (es. `insertElementAt()`). La sottoclasse non puo essere usata come un puro `Stack` pur essendo un `Vector`. L'ereditarieta e usata solo per riutilizzo di codice, non per modellamento.

## Checklist

- [ ] Identificata relazione di ereditarieta inappropriata (violazione LSP o uso parziale)
- [ ] Creato campo privato del tipo della superclasse
- [ ] Aggiunti metodi deleganti per i metodi necessari
- [ ] Rimossa la dichiarazione extends
- [ ] Chiamate a super.xxx() sostituite con calls al campo delegato
- [ ] Chiamanti esterni aggiornati se usavano il tipo della superclasse
- [ ] Test verificano che il comportamento sia equivalente
- [ ] Nessun metodo della superclasse indesiderato e esposto pubblicamente

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[replace-subclass-with-delegate|Replace Subclass with Delegate]] | related | Variante che usa Strategy/State invece di semplice delega |
| [[extract-interface|Extract Interface]] | complements | Creare interfaccia condivisa tra delegante e delegato |
| [[composition-over-inheritance|Composition Over Inheritance]] | parent | Principio fondamentale alla base di questo refactoring |
| [[liskov-substitution-principle|Liskov Substitution Principle]] | related | Principio violato quando l'ereditarieta e inappropriata |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler, 2nd ed.) | 11 | -- | Replace Inheritance with Delegation |
| Refactoring (Fowler, 1st ed.) | 11 | -- | Replace Inheritance with Delegation |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
