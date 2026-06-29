# Iterator

> **Categoria**: pattern
> **Priorita**: HIGH
> **ID Grafo**: `iterator`

---

## Descrizione

Iterator e un pattern comportamentale che fornisce un modo per accedere sequenzialmente agli elementi di un aggregato senza esporre la rappresentazione interna. L'interfaccia Iterator definisce first(), next(), isDone(), e currentItem(). Il ConcreteIterator mantiene la posizione corrente nella traversata. Il pattern separa la logica di iterazione dall'implementazione dell'aggregato, permettendo diverse strategie di traversata sullo stesso aggregato.

## Quando usarlo

- Quando si vuole accedere agli elementi di un aggregato senza esporre la struttura interna
- Quando si vogliono supportare multiple traversate simultanee sullo stesso aggregato
- Quando si vogliono fornire diverse strategie di iterazione (diretta, inversa, filtrata) sullo stesso aggregato
- Quando si vuole unificare l'interfaccia di iterazione per diversi tipi di aggregati
- Quando il codice client deve essere indipendente dalla struttura interna dell'aggregato

## Quando NON usarlo

- Quando si lavora con semplici array o liste dove un semplice for-loop e sufficiente e non cambiera
- Quando il sovraccarico di creare oggetti Iterator per ogni iterazione e significativo in contesti critici
- Quando si usa gia un linguaggio che fornisce iteratori built-in (Java Iterable/Iterator, C# IEnumerable, etc.)
- Quando la struttura dell'aggregato non cambiera mai e l'accesso diretto e semplice

## Vantaggi

- Rispetta il Single Responsibility Principle separando la logica di iterazione dall'aggregato
- Permite di iterare lo stesso aggregato in modi diversi usando diversi ConcreteIterator
- Semplifica l'interfaccia dell'aggregato eliminando i metodi di navigazione
- Permette iterazioni multiple simultanee sullo stesso aggregato (ogni Iterator mantiene il proprio stato)
- Supporta l'iterazione lazy e la generazione degli elementi on-demand

## Svantaggi

- Puo essere eccessivo per aggregati semplici come array o ArrayList
- Aggiunge una classe aggiuntiva per ogni tipo di iterazione, aumentando la complessita
- Gli aggregati devono fornire un metodo factory per creare Iterator (createIterator())
- In linguaggi con supporto nativo (Java, C#), il pattern e gia integrato e non serve reimplementarlo

## Regole

1. L'aggregato deve dichiarare createIterator() che restituisce un Iterator per quell'aggregato
2. L'interfaccia Iterator deve dichiarare almeno first(), next(), isDone(), currentItem()
3. Il ConcreteIterator deve mantenere lo stato corrente della traversata (posizione nell'aggregato)
4. Piu Iterator possono operare sullo stesso aggregato indipendentemente

## Best Practices

- Utilizzare generics (Java) o template (C++) per rendere l'Iterator type-safe
- Implementare Iterable (Java) o IEnumerable (C#) per supportare il for-each loop
- Considerare l'uso di iteratori interni (con callback) per operazioni funzionali come filter, map, reduce
- Preferire iteratori fail-fast che lanciano ConcurrentModificationException se l'aggregato viene modificato durante l'iterazione
- Implementare iteratori che supportano la rimozione sicura degli elementi durante l'iterazione (remove())

## Errori comuni

- Modificare l'aggregato mentre si sta iterando senza usare meccanismi fail-fast, causando risultati inconsistenti
- Non resettare correttamente lo stato dell'iteratore, causando comportamenti imprevedibili su iterazioni successive
- Esporre la struttura interna dell'aggregato attraverso l'iteratore (es. restituire l'array sottostante)
- Creare iteratori che dipendono dall'implementazione specifica dell'aggregato invece che dall'interfaccia

## Esempi

### Buon esempio

```java
// Interfaccia Iterator generica
public interface Iterator<T> {
    void first();
    void next();
    boolean isDone();
    T currentItem();
}

// Interfaccia Aggregate
public interface Aggregate<T> {
    Iterator<T> createIterator();
}

// Aggregate concreto: List
public class List<T> implements Aggregate<T> {
    private T[] items;
    private int size;

    @SuppressWarnings("unchecked")
    public List(int capacity) {
        items = (T[]) new Object[capacity];
        size = 0;
    }

    public void add(T item) {
        if (size < items.length) {
            items[size++] = item;
        }
    }

    public T get(int index) {
        if (index >= 0 && index < size) {
            return items[index];
        }
        throw new IndexOutOfBoundsException();
    }

    public int size() {
        return size;
    }

    @Override
    public Iterator<T> createIterator() {
        return new ListIterator<>(this);
    }
}

// ConcreteIterator: ListIterator
public class ListIterator<T> implements Iterator<T> {
    private List<T> list;
    private int current;

    public ListIterator(List<T> list) {
        this.list = list;
        this.current = 0;
    }

    @Override
    public void first() {
        current = 0;
    }

    @Override
    public void next() {
        if (!isDone()) {
            current++;
        }
    }

    @Override
    public boolean isDone() {
        return current >= list.size();
    }

    @Override
    public T currentItem() {
        if (isDone()) {
            throw new IllegalStateException("No current item");
        }
        return list.get(current);
    }
}

// Aggregate concreto: Tree
public class Tree<T> implements Aggregate<T> {
    private TreeNode<T> root;

    public Tree(TreeNode<T> root) {
        this.root = root;
    }

    public TreeNode<T> getRoot() {
        return root;
    }

    @Override
    public Iterator<T> createIterator() {
        return new TreeInOrderIterator<>(this);
    }

    public Iterator<T> createPreOrderIterator() {
        return new TreePreOrderIterator<>(this);
    }

    // TreeNode interno
    public static class TreeNode<T> {
        private T value;
        private TreeNode<T> left;
        private TreeNode<T> right;

        public TreeNode(T value) {
            this.value = value;
        }

        public T getValue() { return value; }
        public TreeNode<T> getLeft() { return left; }
        public TreeNode<T> getRight() { return right; }
        public void setLeft(TreeNode<T> left) { this.left = left; }
        public void setRight(TreeNode<T> right) { this.right = right; }
    }
}

// ConcreteIterator: InOrder traversal
public class TreeInOrderIterator<T> implements Iterator<T> {
    private Tree<T> tree;
    private Stack<Tree.TreeNode<T>> stack = new Stack<>();
    private Tree.TreeNode<T> current;

    public TreeInOrderIterator(Tree<T> tree) {
        this.tree = tree;
        this.current = tree.getRoot();
        first();
    }

    @Override
    public void first() {
        stack.clear();
        current = tree.getRoot();
        // Naviga al nodo piu a sinistra
        while (current != null) {
            stack.push(current);
            current = current.getLeft();
        }
        if (!stack.isEmpty()) {
            current = stack.pop();
        }
    }

    @Override
    public void next() {
        if (!isDone()) {
            current = current.getRight();
            while (current != null) {
                stack.push(current);
                current = current.getLeft();
            }
            if (!stack.isEmpty()) {
                current = stack.pop();
            } else {
                current = null;
            }
        }
    }

    @Override
    public boolean isDone() {
        return current == null && stack.isEmpty();
    }

    @Override
    public T currentItem() {
        if (isDone()) {
            throw new IllegalStateException("No current item");
        }
        return current.getValue();
    }
}

// Utilizzo
public class IteratorDemo {
    public static void main(String[] args) {
        // Iterazione su List
        List<String> list = new List<>(5);
        list.add("A");
        list.add("B");
        list.add("C");

        Iterator<String> listIt = list.createIterator();
        for (listIt.first(); !listIt.isDone(); listIt.next()) {
            System.out.println("List item: " + listIt.currentItem());
        }

        // Iterazione su Tree (in-order)
        Tree.TreeNode<Integer> root = new Tree.TreeNode<>(10);
        Tree.TreeNode<Integer> left = new Tree.TreeNode<>(5);
        Tree.TreeNode<Integer> right = new Tree.TreeNode<>(15);
        root.setLeft(left);
        root.setRight(right);

        Tree<Integer> tree = new Tree<>(root);
        Iterator<Integer> treeIt = tree.createIterator();
        for (treeIt.first(); !treeIt.isDone(); treeIt.next()) {
            System.out.println("Tree item: " + treeIt.currentItem());
        }

        // Iteratori multipli simultanei
        Iterator<Integer> it1 = tree.createIterator();
        Iterator<Integer> it2 = tree.createPreOrderIterator();
        // it1 e it2 possono operare indipendentemente sullo stesso albero
    }
}
```

Buon esempio: L'aggregato (List, Tree) non espone la struttura interna. L'Iterator mantiene lo stato di traversata separato, permettendo iterazioni multiple simultanee. ListIterator traccia solo un indice, TreeInOrderIterator usa uno stack per navigare ad albero. Il client usa un'interfaccia uniforme indipendentemente dal tipo di aggregato. Nuove strategie di iterazione possono essere aggiunte come nuove classi ConcreteIterator.

### Cattivo esempio

```java
// Cattivo esempio: iterazione esposta che viola l'incapsulamento
public class BadList<T> {
    public T[] items; // Array pubblico - viola incapsulamento!
    public int size;

    @SuppressWarnings("unchecked")
    public BadList(int capacity) {
        items = (T[]) new Object[capacity];
        size = 0;
    }

    public void add(T item) {
        if (size < items.length) {
            items[size++] = item;
        }
    }

    // Il client deve gestire l'iterazione direttamente
    // Conoscendo i dettagli interni dell'implementazione
}

// Utilizzo del cattivo esempio
public class BadIteratorDemo {
    public static void main(String[] args) {
        BadList<String> list = new BadList<>(5);
        list.add("A");
        list.add("B");
        list.add("C");

        // Il client conosce la struttura interna (array)
        for (int i = 0; i < list.size; i++) {
            System.out.println("Item: " + list.items[i]);
        }

        // Problemi:
        // 1. Se l'implementazione cambia (es. array -> lista concatenata),
        //    TUTTI i client devono cambiare
        // 2. Non si possono avere iteratori multipli simultanei
        // 3. Non si possono avere strategie di iterazione diverse
        // 4. L'array esposto puo essere modificato dall'esterno
        // 5. Non c'e un'interfaccia uniforme per iterare diversi aggregati
    }
}
```

Cattivo esempio: L'array items e pubblico e la logica di iterazione e duplicata in ogni client. Se la struttura interna di BadList cambia (es. da array a lista concatenata), ogni client deve essere modificato. Non si possono avere iteratori multipli simultanei ne strategie di iterazione diverse. L'incapsulamento e completamente violato, esponendo i dettagli interni dell'aggregato.

## Checklist

- [ ] L'interfaccia Iterator definisce first(), next(), isDone(), currentItem()
- [ ] L'aggregato definisce createIterator() o implementa Iterable
- [ ] Ogni ConcreteIterator mantiene il proprio stato di traversata separato
- [ ] Iteratori multipli possono operare simultaneamente sullo stesso aggregato
- [ ] La struttura interna dell'aggregato non e esposta all'esterno
- [ ] L'iteratore supporta la rimozione sicura se applicabile
- [ ] L'iteratore e fail-fast per modifiche concorrenti
- [ ] Diverse strategie di iterazione sono implementabili come iteratori separati

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | iterator separa un aspetto specifico del comportamento in una classe dedicata |
| [[composite|Composite]] | RELATED_TO | Iterator è spesso usato per attraversare strutture Composite |
| [Composite](../structural/composite.md) | si combina | Composite si usa spesso con Iterator per traversare strutture ad albero |
| [Factory Method](../creational/factory-method.md) | si combina | Factory Method e usato dall'aggregato per creare l'Iterator appropriato |
| [Visitor](visitor.md) | alternativa | Visitor puo sostituire Iterator quando si vogliono applicare operazioni complesse durante la traversata |
| [Memento](memento.md) | si combina | Memento puo salvare lo stato dell'iteratore per checkpoint |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | 5.4 | 257-271 | Pattern description, structure, and consequences |
| Design Patterns (GoF) | 5.4 | 268-271 | Sample code: ListIterator, SkipIterator |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
