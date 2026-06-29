# Memento

> **Categoria**: pattern
> **Priorita**: HIGH
> **ID Grafo**: `memento`

---

## Descrizione

Memento e un pattern comportamentale che cattura e esternalizza lo stato interno di un oggetto (Originator) senza violare l'incapsulamento, permettendo di ripristinare l'oggetto a uno stato precedente in un secondo momento. L'Originator crea un Memento che ne salva lo stato interno. Il Caretaker memorizza il Memento ma non puo leggerne o modificarne il contenuto. Solo l'Originator che ha creato il Memento puo accedere al suo stato interno.

## Quando usarlo

- Quando si vuole implementare undo/redo salvando snapshot dello stato di un oggetto
- Quando si vuole preservare il confine di incapsulamento e non esporre dettagli interni dell'oggetto
- Quando si vuole implementare checkpoint per long-running operations o transazioni
- Quando si vuole salvare e ripristinare stato per funzionalita di history o rollback

## Quando NON usarlo

- Quando l'oggetto Originator ha uno stato semplice e poco costoso da salvare/ripristinare (meglio clonazione diretta)
- Quando si creano troppi Memento e si consuma troppa memoria (considerare Memento compressi o differenziali)
- Quando l'Originator espone gia metodi getter/setter pubblici per tutto il suo stato (in questo caso non serve proteggere l'incapsulamento)
- Quando la frequenza di salvataggio e molto alta e ogni snapshot e costoso

## Vantaggi

- Preserva i confini di incapsulamento, non esponendo lo stato interno dell'Originator
- Semplifica l'Originator delegando la gestione degli snapshot al Caretaker
- Fornisce un meccanismo di ripristino robusto per undo/redo e rollback
- Mantiene la responsabilita della gestione dello stato all'Originator (solo lui puo leggere il Memento)

## Svantaggi

- Consumo di memoria elevato se si salvano molti Memento o se lo stato dell'Originator e grande
- I linguaggi senza accesso friend (package-private in Java) richiedono interfacce wide/narrow per proteggere il Memento
- La creazione e la gestione dei Memento aggiunge complessita e overhead
- Il Caretaker deve gestire il ciclo di vita dei Memento (eliminazione, archiviazione)

## Regole

1. Solo l'Originator che ha creato un Memento puo accedere al suo stato interno (wide interface)
2. Il Caretaker puo memorizzare Memento ma non deve mai leggerne o modificarne il contenuto (narrow interface)
3. Il Memento deve essere immutabile dall'esterno dell'Originator
4. L'Originator deve creare un Memento prima di ogni operazione che potrebbe richiedere undo

## Best Practices

- Usare Memento insieme a Command per implementare undo/redo completo
- Implementare narrow interface (vuota o con metodi minimi) per il Caretaker e wide interface (con accesso allo stato) per l'Originator
- Considerare Memento differenziali (salvare solo le differenze) per risparmiare memoria quando lo stato e grande
- Limitare il numero di Memento nello storico per evitare problemi di memoria (es. max 100 undo)
- Per stati complessi, considerare la serializzazione del Memento per salvataggio persistente

## Errori comuni

- Esporre lo stato interno dell'Originator attraverso il Memento, violando l'incapsulamento che il pattern intende proteggere
- Salvare Memento troppo frequentemente, consumando memoria inutilmente
- Non gestire correttamente il ciclo di vita dei Memento, causando memory leak
- Permettere al Caretaker di modificare il Memento, corrompendo lo stato salvato
- Creare Memento che contengono riferimenti a oggetti mutabili condivisi invece di copie profonde

## Esempi

### Buon esempio

```java
// Originator: Editor di grafica
public class GraphicEditor {
    private String drawing;  // Stato interno: contenuto del disegno
    private int penColor;
    private int penWidth;
    private int positionX;
    private int positionY;

    public GraphicEditor() {
        this.drawing = "";
        this.penColor = 0x000000;
        this.penWidth = 1;
        this.positionX = 0;
        this.positionY = 0;
    }

    public void drawLine(int x1, int y1, int x2, int y2) {
        drawing += "LINE(" + x1 + "," + y1 + ")-(" + x2 + "," + y2 + ") ";
    }

    public void drawCircle(int x, int y, int radius) {
        drawing += "CIRCLE(" + x + "," + y + "," + radius + ") ";
    }

    public void setPenColor(int color) {
        this.penColor = color;
    }

    public void setPenWidth(int width) {
        this.penWidth = width;
    }

    // Crea un Memento che salva lo stato corrente
    public Memento createMemento() {
        return new Memento(drawing, penColor, penWidth);
    }

    // Ripristina lo stato da un Memento
    public void restoreMemento(Memento memento) {
        this.drawing = memento.getDrawing();
        this.penColor = memento.getPenColor();
        this.penWidth = memento.getPenWidth();
        System.out.println("Restored to: drawing='" + drawing + "', color=" + penColor + ", width=" + penWidth);
    }

    public String getDrawing() {
        return drawing;
    }

    // Memento: classe interna privata - solo GraphicEditor puo accedere ai suoi metodi
    public static class Memento {
        private final String drawing;
        private final int penColor;
        private final int penWidth;
        private final long timestamp;

        private Memento(String drawing, int penColor, int penWidth) {
            // Copia difensiva: lo String e immutabile, ma in genere fare deep copy
            this.drawing = drawing;
            this.penColor = penColor;
            this.penWidth = penWidth;
            this.timestamp = System.currentTimeMillis();
        }

        // Metodi accessibili solo all'Originator (classe interna)
        private String getDrawing() {
            return drawing;
        }

        private int getPenColor() {
            return penColor;
        }

        private int getPenWidth() {
            return penWidth;
        }

        private long getTimestamp() {
            return timestamp;
        }
    }
}

// Caretaker: gestisce lo storico dei Memento
public class Caretaker {
    private Stack<GraphicEditor.Memento> undoStack = new Stack<>();
    private Stack<GraphicEditor.Memento> redoStack = new Stack<>();
    private int maxHistory = 50;

    public void saveState(GraphicEditor editor) {
        GraphicEditor.Memento memento = editor.createMemento();
        undoStack.push(memento);
        redoStack.clear(); // Nuova azione invalida il redo
        if (undoStack.size() > maxHistory) {
            undoStack.remove(0); // Rimuove il piu vecchio
        }
        System.out.println("State saved. History size: " + undoStack.size());
    }

    public boolean undo(GraphicEditor editor) {
        if (!undoStack.isEmpty()) {
            GraphicEditor.Memento current = editor.createMemento();
            redoStack.push(current);

            GraphicEditor.Memento previous = undoStack.pop();
            editor.restoreMemento(previous);
            return true;
        }
        return false;
    }

    public boolean redo(GraphicEditor editor) {
        if (!redoStack.isEmpty()) {
            GraphicEditor.Memento current = editor.createMemento();
            undoStack.push(current);

            GraphicEditor.Memento next = redoStack.pop();
            editor.restoreMemento(next);
            return true;
        }
        return false;
    }
}

// Utilizzo
public class MementoDemo {
    public static void main(String[] args) {
        GraphicEditor editor = new GraphicEditor();
        Caretaker caretaker = new Caretaker();

        // Operazioni di disegno con salvataggio stato prima di ogni modifica
        caretaker.saveState(editor);
        editor.drawLine(0, 0, 100, 100);

        caretaker.saveState(editor);
        editor.drawCircle(50, 50, 25);

        caretaker.saveState(editor);
        editor.setPenColor(0xFF0000);
        editor.drawLine(100, 0, 0, 100);

        System.out.println("Current drawing: " + editor.getDrawing());

        // Undo: annulla l'ultima operazione
        caretaker.undo(editor);
        System.out.println("After undo 1: " + editor.getDrawing());

        caretaker.undo(editor);
        System.out.println("After undo 2: " + editor.getDrawing());

        // Redo: riapplica
        caretaker.redo(editor);
        System.out.println("After redo: " + editor.getDrawing());
    }
}
```

Buon esempio: Il Memento e una classe interna (static nested) con costruttore e metodi privati - solo GraphicEditor (Originator) puo accedervi. Il Caretaker memorizza e gestisce lo stack di Memento ma non puo leggerne il contenuto. L'incapsulamento e preservato. I Memento sono immutabili (final fields). L'undo/redo funziona correttamente con due stack separati.

### Cattivo esempio

```java
// Cattivo esempio: violazione dell'incapsulamento
public class BadEditor {
    public String drawing;  // Stato pubblico - viola incapsulamento!
    public int penColor;
    public int penWidth;

    public BadEditor() {
        this.drawing = "";
        this.penColor = 0x000000;
        this.penWidth = 1;
    }

    public void drawLine(int x1, int y1, int x2, int y2) {
        drawing += "LINE(" + x1 + "," + y1 + ")-(" + x2 + "," + y2 + ") ";
    }

    // Cattivo esempio: restituisce direttamente lo stato interno
    public BadSnapshot save() {
        return new BadSnapshot(drawing, penColor, penWidth);
    }

    public void restore(BadSnapshot snapshot) {
        this.drawing = snapshot.drawing; // Accesso diretto ai campi pubblici
        this.penColor = snapshot.penColor;
        this.penWidth = snapshot.penWidth;
    }
}

// Cattivo esempio: snapshot con campi pubblici - chiunque puo leggere/modificare lo stato
class BadSnapshot {
    public String drawing;  // Pubblico! Violazione dell'incapsulamento
    public int penColor;
    public int penWidth;

    public BadSnapshot(String drawing, int penColor, int penWidth) {
        this.drawing = drawing;
        this.penColor = penColor;
        this.penWidth = penWidth;
    }
}

// Utilizzo del cattivo esempio
public class BadMementoDemo {
    public static void main(String[] args) {
        BadEditor editor = new BadEditor();
        editor.drawLine(0, 0, 100, 100);

        BadSnapshot snap = editor.save();

        // Chiunque puo leggere e modificare lo stato salvato!
        System.out.println("Drawing: " + snap.drawing); // Accesso non autorizzato
        snap.drawing = "MODIFIED!"; // Corruzione dello stato salvato!

        editor.restore(snap); // Ripristina stato corrotto

        // Problemi:
        // 1. Incapsulamento violato: i dettagli interni sono esposti
        // 2. Lo snapshot e mutabile: puo essere modificato dopo la creazione
        // 3. Se lo stato interno di BadEditor cambia, BadSnapshot deve cambiare
        // 4. Non c'e modo di limitare l'accesso al Memento
    }
}
```

Cattivo esempio: BadSnapshot ha campi pubblici, violando completamente l'incapsulamento che il pattern Memento intende proteggere. Chiunque puo leggere e modificare lo stato salvato, corrompendo potenzialmente i dati di undo. Non c'e separazione tra narrow interface (per Caretaker) e wide interface (per Originator). Lo snapshot e mutabile, quindi puo essere alterato dopo la creazione.

## Checklist

- [ ] Il Memento e immutabile dopo la creazione (final fields, nessun setter pubblico)
- [ ] Solo l'Originator puo accedere allo stato interno del Memento (wide interface privata)
- [ ] Il Caretaker non puo leggere o modificare il contenuto del Memento (narrow interface)
- [ ] Il Memento contiene una copia profonda (deep copy) dello stato, non riferimenti a oggetti mutabili condivisi
- [ ] Esiste un limite al numero di Memento memorizzati per evitare problemi di memoria
- [ ] L'Originator fornisce createMemento() e restoreMemento(Memento)
- [ ] Il Caretaker gestisce correttamente lo stack undo/redo
- [ ] I Memento possono essere serializzati per salvataggio persistente se necessario

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | memento separa un aspetto specifico del comportamento in una classe dedicata |
| [[command|Command]] | RELATED_TO | Command può usare Memento per implementare undo |
| [Command](command.md) | collabora | Command usa Memento per salvare lo stato prima dell'esecuzione e supportare undo |
| [Iterator](iterator.md) | si combina | Memento puo salvare lo stato di un Iterator per checkpoint durante la traversata |
| [State](state.md) | si combina | Memento puo salvare e ripristinare lo stato corrente in pattern State |
| [Prototype](../creational/prototype.md) | alternativa | Prototype puo essere usato come alternativa per clonare lo stato dell'Originator |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | 5.6 | 283-291 | Pattern description, structure, and consequences |
| Design Patterns (GoF) | 5.6 | 289-291 | Sample code: Memento, Originator, Caretaker |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
