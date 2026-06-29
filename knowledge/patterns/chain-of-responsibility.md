# Chain of Responsibility

> **Categoria**: pattern
> **Priorità**: HIGH
> **ID Grafo**: `chain-of-responsibility`

---

## Descrizione

Chain of Responsibility è un pattern comportamentale che evita di accoppiare il mittente di una richiesta al suo destinatario, dando a più oggetti la possibilità di gestire la richiesta. Gli oggetti riceventi vengono concatenati in una catena e la richiesta viene passata lungo la catena finche un oggetto non la gestisce. Il pattern definisce un collegamento di successione (successor link) tra handler.

## Quando usarlo

- Quando piu oggetti possono gestire una richiesta e il gestore non e noto a priori, ma deve essere determinato a runtime
- Quando si vuole inviare una richiesta a uno tra molti oggetti senza specificare esplicitamente il destinatario
- Quando l'insieme di oggetti che possono gestire una richiesta deve essere dinamico
- Quando si ha un sistema di gestione eventi o help contestuale con livelli di priorita

## Quando NON usarlo

- Quando ogni richiesta puo essere gestita da un unico handler noto staticamente (in questo caso la catena aggiunge complessita inutile)
- Quando la garanzia che la richiesta venga gestita e critica e non si puo tollerare che la richiesta cada alla fine della catena senza gestione
- Quando le prestazioni sono estremamente critiche e la traversata della catena introduce overhead misurabile
- Quando l'ordine degli handler nella catena e rigido e non deve mai cambiare

## Vantaggi

- Riduce l'accoppiamento tra mittente e destinatario della richiesta
- Aggiunge flessibilita nell'assegnare responsabilita agli oggetti dinamicamente
- Permette di aggiungere o rimuovere responsabilita modificando la catena a runtime
- Segue il principio di Single Responsibility separando la logica di gestione per ogni handler

## Svantaggi

- La richiesta potrebbe non essere gestita se la catena termina senza un handler appropriato (richiesta caduta)
- Puo essere difficile debuggare e tracciare il flusso di esecuzione lungo la catena
- Rischio di catene molto lunghe che degradano le prestazioni
- Non esiste garanzia che la richiesta venga gestita a meno di un handler predefinito alla fine

## Regole

1. Ogni handler deve implementare l'interfaccia comune che definisce il metodo di gestione e il collegamento al successore
2. La catena deve avere almeno un handler terminale che gestisce tutte le richieste non gestite (default handler)
3. Ogni handler deve decidere autonomamente se gestire o passare al successore senza influenzare altri handler

## Best Practices

- Definire un'interfaccia Handler astratta con metodo handle() e setSuccessor() per garantire uniformita
- Implementare un ConcreteHandler di default alla fine della catena per evitare richieste non gestite
- Mantenere la catena con pochi handler (idealmente 3-5) per evitare degradi prestazionali
- Documentare chiaramente l'ordine degli handler nella catena per facilita di debugging

## Errori comuni

- Creare catene troppo lunghe che degradano le prestazioni e rendono il debug impossibile
- Non implementare un handler di default alla fine della catena, causando richieste perse silenziosamente
- Introdurre dipendenze circolari dove un handler passa la richiesta a un handler precedente nella catena

## Esempi

### Buon esempio

```java
// Interfaccia Handler
public abstract class HelpHandler {
    protected HelpHandler successor;
    protected Topic topic;

    public HelpHandler(HelpHandler successor, Topic topic) {
        this.successor = successor;
        this.topic = topic;
    }

    public boolean hasHelp() {
        return topic != Topic.NO_HELP_TOPIC;
    }

    public void handleHelp() {
        if (successor != null) {
            successor.handleHelp();
        }
    }

    public void setSuccessor(HelpHandler successor) {
        this.successor = successor;
    }
}

// ConcreteHandler: Button
public class Button extends HelpHandler {
    public Button(HelpHandler successor, Topic topic) {
        super(successor, topic);
    }

    @Override
    public void handleHelp() {
        if (hasHelp()) {
            System.out.println("Button help: Click to perform action. Topic: " + topic);
        } else {
            super.handleHelp();
        }
    }
}

// ConcreteHandler: Dialog
public class Dialog extends HelpHandler {
    public Dialog(HelpHandler successor, Topic topic) {
        super(successor, topic);
    }

    @Override
    public void handleHelp() {
        if (hasHelp()) {
            System.out.println("Dialog help: This dialog allows you to configure settings. Topic: " + topic);
        } else {
            super.handleHelp();
        }
    }
}

// ConcreteHandler: Application (default handler)
public class Application extends HelpHandler {
    public Application(Topic topic) {
        super(null, topic);
    }

    @Override
    public void handleHelp() {
        if (hasHelp()) {
            System.out.println("Application help: General application information. Topic: " + topic);
        } else {
            System.out.println("No help available for this topic.");
        }
    }
}

// Utilizzo
public class ChainOfResponsibilityDemo {
    public static void main(String[] args) {
        Application app = new Application(Topic.APPLICATION_TOPIC);
        Dialog dialog = new Dialog(app, Topic.NO_HELP_TOPIC);
        Button button = new Button(dialog, Topic.BUTTON_TOPIC);

        button.handleHelp(); // Button gestisce: ha topic specifico

        Button buttonNoHelp = new Button(dialog, Topic.NO_HELP_TOPIC);
        buttonNoHelp.handleHelp(); // Dialog gestisce: Button non ha help, Dialog si

        Button buttonAllNoHelp = new Button(dialog, Topic.NO_HELP_TOPIC);
        Dialog dialogNoHelp = new Dialog(buttonAllNoHelp, Topic.NO_HELP_TOPIC);
        dialogNoHelp.handleHelp(); // Application gestisce come default
    }
}
```

Buon esempio: Ogni handler ha una responsabilita ben definita. La catena e flessibile e puo essere configurata dinamicamente. L'Application funge da handler di default alla fine della catena, garantendo che ogni richiesta venga almeno gestita con un messaggio informativo.

### Cattivo esempio

```java
// Cattivo esempio: Handler monolithic con if-else annidati
public class MonolithicHelpSystem {
    private String componentType;
    private String helpText;

    public MonolithicHelpSystem(String componentType) {
        this.componentType = componentType;
        this.helpText = "";
    }

    public String getHelp() {
        if (componentType.equals("Button")) {
            return "Button help: Click me!";
        } else if (componentType.equals("Dialog")) {
            return "Dialog help: Configure settings here.";
        } else if (componentType.equals("Panel")) {
            return "Panel help: Contains other components.";
        } else if (componentType.equals("TextField")) {
            return "TextField help: Enter text here.";
        } else if (componentType.equals("Checkbox")) {
            return "Checkbox help: Toggle this option.";
        } else if (componentType.equals("ListBox")) {
            return "ListBox help: Select from the list.";
        } else {
            return "No help available.";
        }
    }
}

// Utilizzo del cattivo esempio
public class MonolithicDemo {
    public static void main(String[] args) {
        MonolithicHelpSystem system = new MonolithicHelpSystem("Button");
        System.out.println(system.getHelp());

        // Ogni volta che si aggiunge un nuovo componente,
        // bisogna modificare questa classe - viola Open-Closed
        // Nessuna flessibilita: non si puo cambiare l'ordine o la priorita
        // La logica di help context (parent -> child) e persa
    }
}
```

Cattivo esempio: La classe MonolithicHelpSystem viola il principio Open-Closed perche ogni nuovo componente richiede la modifica della classe. Non c'e flessibilita per cambiare l'ordine di priorita o aggiungere nuovi handler a runtime. La logica contestuale (es. se un Button non ha help, chiedere al Dialog padre) e completamente persa, portando a una struttura rigida e difficile da manutenere.

## Checklist

- [ ] L'interfaccia Handler definisce metodi per gestire la richiesta e impostare il successore
- [ ] Esiste almeno un handler di default alla fine della catena
- [ ] Ogni ConcreteHandler decide autonomamente se gestire o passare al successore
- [ ] La catena puo essere modificata dinamicamente a runtime
- [ ] Non esistono dipendenze circolari nella catena
- [ ] La lunghezza della catena e limitata e documentata
- [ ] Il mittente della richiesta e disaccoppiato dagli handler concreti
- [ ] Le richieste non gestite hanno un comportamento definito (es. log, eccezione, handler default)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[switch-polymorphism|Switch Statements / Polymorphism]] | IMPLEMENTS | chain-of-responsibility sostituisce logiche condizionali con polimorfismo |
| [Composite](composite.md) | utilizza | Composite puo essere usato con Chain of Responsibility per far passare le richieste attraverso la gerarchia di componenti padre-figlio |
| [Observer](observer.md) | alternativa | Observer notifica tutti gli observer, mentre Chain of Responsibility passa la richiesta fino al primo handler che la gestisce |
| [Command](command.md) | si combina | Command puo incapsulare le richieste passate lungo la catena di responsabilita |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | 5.1 | 223-232 | Pattern description, structure, and consequences |
| Design Patterns (GoF) | 5.1 | 231-232 | Sample code and implementation strategies |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
