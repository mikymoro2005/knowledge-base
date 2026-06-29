# Command

> **Categoria**: pattern
> **Priorità**: HIGH
> **ID Grafo**: `command`

---

## Descrizione

Command e un pattern comportamentale che incapsula una richiesta come un oggetto, permettendo di parametrizzare i client con richieste diverse, supportare code di richieste, logging e undo. L'interfaccia Command definisce il metodo execute(). ConcreteCommand implementa execute() legando un'azione al Receiver. L'Invoker invoca execute() senza conoscere i dettagli dell'operazione.

## Quando usarlo

- Quando si vuole parametrizzare oggetti con un'azione da eseguire (callback object-oriented)
- Quando si vogliono specificare, accodare e eseguire richieste in momenti diversi
- Quando si vuole supportare undo/redo memorizzando lo storico dei comandi eseguiti
- Quando si vuole supportare il logging delle operazioni per recovery da crash
- Quando si vuole implementare macro-commands che aggregano piu comandi

## Quando NON usarlo

- Quando l'operazione e semplice e diretta, senza necessita di undo, logging o accodamento
- Quando il sovraccarico di creare una classe per ogni operazione diventa ingestibile per operazioni molto semplici
- Quando l'invocazione deve essere istantanea e si e in contesti con risorse estremamente limitate

## Vantaggi

- Disaccoppia l'oggetto che invoca l'operazione da quello che sa come eseguirla
- Permette di comporre comandi in sequenze (macro command)
- Facilita l'implementazione di undo e redo tramite storico dei comandi
- Supporta l'accodamento e l'esecuzione differita delle richieste
- Aggiunge nuovi comandi senza modificare il codice esistente (Open-Closed Principle)

## Svantaggi

- Aumenta il numero di classi nel sistema, ogni comando richiede una classe ConcreteCommand
- Puo introdurre complessita se ogni operazione semplice viene trasformata in comando
- La gestione dello stato per undo/redo puo essere complessa, soprattutto per operazioni composite

## Regole

1. Command deve dichiarare un'interfaccia comune con execute() e opzionalmente unExecute() e redo()
2. Un ConcreteCommand deve conoscere il Receiver e i parametri necessari per eseguire l'operazione
3. L'Invoker non deve conoscere i dettagli del ConcreteCommand, deve solo chiamare execute()
4. Per undo, il comando deve salvare lo stato precedente o delegare al Memento

## Best Practices

- Separare chiaramente i ruoli: Invoker, Command, ConcreteCommand, Receiver
- Implementare CommandHistory (stack) per gestire undo/redo in modo centralizzato
- Preferire comandi immutabili quando possibile per evitare side effects imprevisti
- Per operazioni complesse, usare il pattern Memento per salvare lo stato prima dell'esecuzione
- Documentare se un comando supporta undo e quali effetti collaterali ha

## Errori comuni

- Lasciare che l'Invoker conosca i dettagli interni del ConcreteCommand, violando il disaccoppiamento
- Non gestire correttamente lo stato per undo, causando corruzione dei dati dopo un rollback
- Creare comandi troppo grandi che fanno troppe cose, violando il Single Responsibility Principle
- Dimenticare di registrare i comandi nello storico per operazioni che richiedono undo

## Esempi

### Buon esempio

```java
// Receiver: Document
public class Document {
    private String content = "";
    private int selectionStart;
    private int selectionEnd;

    public void insertText(String text, int position) {
        content = content.substring(0, position) + text + content.substring(position);
        System.out.println("Inserted '" + text + "' at position " + position);
    }

    public void deleteText(int start, int end) {
        String deleted = content.substring(start, end);
        content = content.substring(0, start) + content.substring(end);
        System.out.println("Deleted '" + deleted + "' from positions " + start + "-" + end);
    }

    public String getContent() {
        return content;
    }

    public void setSelection(int start, int end) {
        this.selectionStart = start;
        this.selectionEnd = end;
    }
}

// Command interface
public interface Command {
    void execute();
    void unExecute();
    boolean isReversible();
}

// ConcreteCommand: PasteCommand
public class PasteCommand implements Command {
    private Document document;
    private String clipboard;
    private int position;
    private boolean executed;

    public PasteCommand(Document document, String clipboard, int position) {
        this.document = document;
        this.clipboard = clipboard;
        this.position = position;
        this.executed = false;
    }

    @Override
    public void execute() {
        document.insertText(clipboard, position);
        executed = true;
    }

    @Override
    public void unExecute() {
        if (executed) {
            document.deleteText(position, position + clipboard.length());
            executed = false;
        }
    }

    @Override
    public boolean isReversible() {
        return true;
    }
}

// ConcreteCommand: DeleteCommand
public class DeleteCommand implements Command {
    private Document document;
    private int start;
    private int end;
    private String deletedText;
    private boolean executed;

    public DeleteCommand(Document document, int start, int end) {
        this.document = document;
        this.start = start;
        this.end = end;
        this.executed = false;
    }

    @Override
    public void execute() {
        deletedText = document.getContent().substring(start, end);
        document.deleteText(start, end);
        executed = true;
    }

    @Override
    public void unExecute() {
        if (executed) {
            document.insertText(deletedText, start);
            executed = false;
        }
    }

    @Override
    public boolean isReversible() {
        return true;
    }
}

// Invoker: MenuItem
public class MenuItem {
    private String label;
    private Command command;

    public MenuItem(String label) {
        this.label = label;
    }

    public void setCommand(Command command) {
        this.command = command;
    }

    public void click() {
        System.out.println("Menu item '" + label + "' clicked.");
        command.execute();
    }
}

// CommandHistory for undo/redo
public class CommandHistory {
    private Stack<Command> undoStack = new Stack<>();
    private Stack<Command> redoStack = new Stack<>();

    public void executeCommand(Command command) {
        command.execute();
        undoStack.push(command);
        redoStack.clear();
    }

    public void undo() {
        if (!undoStack.isEmpty()) {
            Command command = undoStack.pop();
            command.unExecute();
            redoStack.push(command);
            System.out.println("Undo performed.");
        }
    }

    public void redo() {
        if (!redoStack.isEmpty()) {
            Command command = redoStack.pop();
            command.execute();
            undoStack.push(command);
            System.out.println("Redo performed.");
        }
    }
}

// Client
public class CommandDemo {
    public static void main(String[] args) {
        Document doc = new Document();
        CommandHistory history = new CommandHistory();

        MenuItem pasteMenu = new MenuItem("Paste");
        Command pasteCmd = new PasteCommand(doc, "Hello World", 0);
        pasteMenu.setCommand(pasteCmd);

        pasteMenu.click(); // Inserisce "Hello World"
        System.out.println("Content: " + doc.getContent());

        MenuItem deleteMenu = new MenuItem("Delete");
        Command deleteCmd = new DeleteCommand(doc, 0, 5);
        deleteMenu.setCommand(deleteCmd);

        history.executeCommand(pasteCmd);
        history.executeCommand(deleteCmd);
        history.undo(); // Ripristina "Hello" cancellato
        history.undo(); // Rimuove "Hello World" inserito
    }
}
```

Buon esempio: Command disaccoppia completamente l'Invoker (MenuItem) dal Receiver (Document). Il MenuItem non sa cosa fa il comando, sa solo che ha un execute(). Il CommandHistory permette undo/redo centralizzato. Ogni comando e una classe separata che segue Single Responsibility. L'implementazione di undo e chiara e incapsulata in ogni ConcreteCommand.

### Cattivo esempio

```java
// Cattivo esempio: accoppiamento diretto tra menu e logica di business
public class MenuItemBad {
    private String label;
    private Document document;

    public MenuItemBad(String label, Document document) {
        this.label = label;
        this.document = document;
    }

    public void click(String action) {
        System.out.println("Menu item '" + label + "' clicked.");
        if (action.equals("paste")) {
            String clipboard = getClipboardContent();
            document.insertText(clipboard, document.getContent().length());
        } else if (action.equals("delete")) {
            String content = document.getContent();
            if (content.length() > 0) {
                document.deleteText(content.length() - 1, content.length());
            }
        } else if (action.equals("save")) {
            saveToDisk(document.getContent());
        }
        // Ogni nuova azione richiede modifica di questa classe!
    }

    private String getClipboardContent() {
        return "clipboard data"; // Simulato
    }

    private void saveToDisk(String content) {
        System.out.println("Saving: " + content);
    }
}

// Utilizzo
public class BadDemo {
    public static void main(String[] args) {
        Document doc = new Document();
        MenuItemBad menu = new MenuItemBad("Operations", doc);
        menu.click("paste"); // Accoppiamento diretto
        menu.click("delete");
        // Non si puo implementare undo facilmente
        // Non si puo comporre operazioni
        // Non si puo serializzare/loggare le operazioni
        // Ogni modifica richiede modifica di MenuItemBad
    }
}
```

Cattivo esempio: MenuItemBad e fortemente accoppiato alla logica di business del Document e ai dettagli di implementazione (clipboard, salvataggio). Ogni nuova operazione richiede la modifica della classe, violando Open-Closed. Non c'e modo di implementare undo, logging, accodamento o macro comandi. Il testing e piu difficile perche la logica non e isolata in classi separate.

## Checklist

- [ ] L'interfaccia Command dichiara execute() e opzionalmente unExecute()
- [ ] Ogni ConcreteCommand e una classe separata con responsabilita singola
- [ ] L'Invoker conosce solo l'interfaccia Command, non i dettagli del ConcreteCommand
- [ ] Il Receiver e passato al ConcreteCommand, non all'Invoker
- [ ] Lo storico comandi per undo/redo e gestito centralmente
- [ ] I comandi supportano undo solo se l'operazione e reversibile
- [ ] MacroCommand e implementabile per comporre comandi
- [ ] I comandi possono essere serializzati per logging o recovery

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[open-closed-principle|Open Closed Principle]] | IMPLEMENTS | command incapsula comportamenti variabili, permettendo estensioni senza modifiche |
| [[switch-polymorphism|Switch Statements / Polymorphism]] | IMPLEMENTS | command sostituisce logiche condizionali con polimorfismo |
| [[memento|Memento]] | RELATED_TO | Command può usare Memento per implementare undo |
| [Memento](memento.md) | collabora | Memento salva lo stato per undo, Command usa Memento per memorizzare lo stato pre-esecuzione |
| [Composite](composite.md) | si combina | Composite permette di creare MacroCommand che aggrega piu comandi |
| [Chain of Responsibility](chain-of-responsibility.md) | si combina | Command incapsula la richiesta, Chain of Responsibility gestisce come propagarla |
| [Prototype](../creational/prototype.md) | si combina | Prototype puo essere usato per copiare comandi per logging o replay |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | 5.2 | 233-242 | Pattern description, structure, and consequences |
| Design Patterns (GoF) | 5.2 | 241-242 | Sample code: Application, Command, PasteCommand |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
