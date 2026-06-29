# Abstract Factory

> **Categoria**: pattern
> **Priorità**: HIGH
> **ID Grafo**: `pattern-abstract-factory`

---

## Descrizione

L'Abstract Factory fornisce un'interfaccia per creare famiglie di oggetti correlati o dipendenti senza specificare le loro classi concrete. Il client utilizza l'interfaccia della factory astratta, mentre le factory concrete implementano la creazione per ciascuna famiglia di prodotti. Questo pattern separa i dettagli di creazione degli oggetti dalla loro logica di utilizzo.

## Quando usarlo

- Quando un sistema deve essere indipendente da come i suoi prodotti vengono creati, composti e rappresentati
- Quando un sistema deve essere configurato con una tra più famiglie di prodotti
- Quando una famiglia di oggetti correlati è progettata per essere usata insieme e si vuole imporre questo vincolo
- Quando si vuole fornire una libreria di prodotti rivelando solo le loro interfacce, non le implementazioni
- Quando il client deve lavorare con multiple varianti di prodotti (es. diversi sistemi operativi, diversi database)

## Quando NON usarlo

- Quando aggiungere una nuova famiglia di prodotti richiede l'estensione dell'interfaccia della factory astratta e di tutte le sue implementazioni concrete (violazione OCP)
- Quando il numero di prodotti nella famiglia è variabile o cresce frequentemente
- Quando l'applicazione ha solo una famiglia di prodotti e non è prevista espansione
- Quando il pattern introduce complessità ingiustificata per un dominio semplice

## Vantaggi

- Isola le classi concrete dal client, promuovendo il principio "program to an interface"
- Facilita lo scambio di intere famiglie di prodotti cambiando la factory concreta
- Promuove la consistenza tra prodotti di una stessa famiglia
- Rispetta il Single Responsibility Principle separando la logica di creazione
- Rende il sistema più flessibile e meno accoppiato alle implementazioni concrete

## Svantaggi

- Aggiungere nuovi tipi di prodotto richiede la modifica dell'interfaccia della factory astratta e di tutte le sue sottoclassi
- Aumenta la complessità del codice introducendo molte nuove interfacce e classi
- Può portare a una gerarchia di classi rigida se non progettata con attenzione
- Può rendere il codice meno leggibile a causa dell'indirezione aggiuntiva

## Regole

1. L'interfaccia della factory astratta DEVE dichiarare un metodo factory per ogni tipo di prodotto nella famiglia
2. Ogni concrete factory DEVE implementare tutti i metodi factory dell'interfaccia astratta
3. Il client DEVE usare solo l'interfaccia della factory astratta e le interfacce dei prodotti
4. Le factory concrete DEVONO essere sostituibili senza modificare il codice client
5. I prodotti di una famiglia DEVONO essere progettati per essere usati insieme

## Best Practices

- Iniettare la factory astratta nel client tramite dependency injection
- Definire le interfacce dei prodotti in modo che siano sufficientemente ricche per tutti i client
- Mantenere le factory come singleton quando appropriato per ridurre overhead
- Considerare l'uso di metodi factory sovraccaricati per variazioni nella creazione
- Documentare chiaramente le relazioni tra prodotti di una stessa famiglia

## Errori comuni

- Creare una gerarchia di factory troppo ampia che diventa difficile da mantenere
- Mischiare prodotti di famiglie diverse, rompendo la consistenza
- Non definire interfacce sufficientemente astratte per i prodotti
- Aggiungere metodi specifici di una famiglia all'interfaccia della factory astratta
- Utilizzare il pattern quando una semplice factory method sarebbe sufficiente

## Esempi

### ✅ Buon esempio — Abstract Factory per UI cross-piattaforma

```java
// Interfaccia factory astratta
public interface GUIFactory {
    Button createButton();
    ScrollBar createScrollBar();
    Menu createMenu();
}

// Prodotti astratti
public interface Button {
    void paint();
    void onClick(Runnable action);
}

public interface ScrollBar {
    void setPosition(int value);
    int getPosition();
}

public interface Menu {
    void addItem(String label);
    void show();
}

// Concrete Factory per Windows
public class WinFactory implements GUIFactory {
    @Override
    public Button createButton() {
        return new WinButton();
    }

    @Override
    public ScrollBar createScrollBar() {
        return new WinScrollBar();
    }

    @Override
    public Menu createMenu() {
        return new WinMenu();
    }
}

// Concrete Factory per Mac
public class MacFactory implements GUIFactory {
    @Override
    public Button createButton() {
        return new MacButton();
    }

    @Override
    public ScrollBar createScrollBar() {
        return new MacScrollBar();
    }

    @Override
    public Menu createMenu() {
        return new MacMenu();
    }
}

// Prodotti concreti Windows
public class WinButton implements Button {
    @Override
    public void paint() {
        System.out.println("Pintando botão ao estilo Windows");
    }

    @Override
    public void onClick(Runnable action) {
        System.out.println("Registrando clique Windows");
        action.run();
    }
}

public class WinScrollBar implements ScrollBar {
    private int position;

    @Override
    public void setPosition(int value) {
        this.position = value;
        System.out.println("WinScrollBar posicionada em " + value);
    }

    @Override
    public int getPosition() {
        return position;
    }
}

public class WinMenu implements Menu {
    private List<String> items = new ArrayList<>();

    @Override
    public void addItem(String label) {
        items.add(label);
    }

    @Override
    public void show() {
        System.out.println("Exibindo menu Windows: " + String.join(", ", items));
    }
}

// Prodotti concreti Mac
public class MacButton implements Button {
    @Override
    public void paint() {
        System.out.println("Desenhando botão Mac OS");
    }

    @Override
    public void onClick(Runnable action) {
        System.out.println("Registrando ação Mac");
        action.run();
    }
}

public class MacScrollBar implements ScrollBar {
    private int position;

    @Override
    public void setPosition(int value) {
        this.position = value;
        System.out.println("MacScrollBar ajustada para " + value);
    }

    @Override
    public int getPosition() {
        return position;
    }
}

public class MacMenu implements Menu {
    private List<String> items = new ArrayList<>();

    @Override
    public void addItem(String label) {
        items.add(label);
    }

    @Override
    public void show() {
        System.out.println("Renderizando menu Mac: " + String.join(", ", items));
    }
}

// Client che usa solo interfacce astratte
public class Application {
    private final Button button;
    private final ScrollBar scrollBar;
    private final Menu menu;

    public Application(GUIFactory factory) {
        this.button = factory.createButton();
        this.scrollBar = factory.createScrollBar();
        this.menu = factory.createMenu();
    }

    public void render() {
        button.paint();
        scrollBar.setPosition(50);
        menu.addItem("Apri");
        menu.addItem("Salva");
        menu.addItem("Esci");
        menu.show();
    }
}

// Configurazione al startup
public class ApplicationConfigurator {
    public static void main(String[] args) {
        GUIFactory factory;

        String osName = System.getProperty("os.name").toLowerCase();
        if (osName.contains("win")) {
            factory = new WinFactory();
        } else if (osName.contains("mac")) {
            factory = new MacFactory();
        } else {
            throw new UnsupportedOperationException("SO non supportato: " + osName);
        }

        Application app = new Application(factory);
        app.render();
    }
}
```

Questo è un buon esempio perché isola completamente il client dai dettagli di implementazione. Il client `Application` lavora solo con interfacce (`GUIFactory`, `Button`, `ScrollBar`, `Menu`). Aggiungere un nuovo sistema operativo richiede solo una nuova factory concreta e nuovi prodotti concreti, senza toccare il client.

### ❌ Cattivo esempio — Creazione diretta di oggetti senza factory

```java
// Client accoppiato a implementazioni concrete
public class Application {
    private Button button;
    private ScrollBar scrollBar;

    public Application(String osType) {
        // Decisioni di creazione sparse nel client
        if (osType.equals("Windows")) {
            button = new WinButton();
            scrollBar = new WinScrollBar();
        } else if (osType.equals("Mac")) {
            button = new MacButton();
            scrollBar = new MacScrollBar();
        } else if (osType.equals("Linux")) {
            button = new LinuxButton();
            scrollBar = new LinuxScrollBar();
        }
    }

    public void render() {
        button.paint();
        scrollBar.setPosition(50);
    }
}

// Un altro client duplica la logica di creazione
public class Dialog {
    private Button button;

    public Dialog(String osType) {
        // DUPLICAZIONE: la stessa logica if-else
        if (osType.equals("Windows")) {
            button = new WinButton();
        } else if (osType.equals("Mac")) {
            button = new MacButton();
        } else if (osType.equals("Linux")) {
            button = new LinuxButton();
        }
    }

    public void show() {
        button.paint();
    }
}

// Aggiungere un nuovo SO significa modificare TUTTI i client
```

Questo è un cattivo esempio perché la logica di creazione è duplicata in ogni classe che ha bisogno di oggetti specifici per piattaforma. Il codice è accoppiato alle classi concrete, viola DRY, e richiede modifiche in molteplici punti per aggiungere un nuovo sistema operativo. L'uso di Abstract Factory eliminerebbe questa duplicazione.

## Checklist

- [ ] L'interfaccia della factory astratta dichiara metodi per tutti i tipi di prodotto nella famiglia?
- [ ] Ogni concrete factory implementa tutti i metodi factory?
- [ ] Il client usa solo interfacce astratte (factory e prodotti)?
- [ ] Le factory concrete sono intercambiabili senza modificare il client?
- [ ] La gerarchia dei prodotti è stabile e non soggetta a frequenti estensioni?
- [ ] I prodotti di diverse famiglie sono coerenti tra loro?
- [ ] La factory è configurata tramite dependency injection?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[dependency-inversion-principle|Dependency Inversion Principle]] | IMPLEMENTS | abstract-factory incapsula la creazione di oggetti, invertendo la dipendenza verso le astrazioni |
| [[open-closed-principle|Open Closed Principle]] | IMPLEMENTS | abstract-factory permette di estendere il sistema con nuovi prodotti senza modificare il codice esistente |
| [[factory-method|Factory Method]] | RELATED_TO | Abstract Factory usa spesso Factory Method per creare i prodotti |
| [[singleton|Singleton]] | RELATED_TO | Abstract Factory è spesso implementato come Singleton |
| [[factory|Factory (DDD)]] | RELATED_TO | Factory (DDD) è concettualmente simile ad Abstract Factory |
| [Factory Method](factory-method.md) | complementare | Abstract Factory usa spesso Factory Method per implementare i metodi di creazione |
| [Prototype](prototype.md) | alternativa | Prototype può sostituire Abstract Factory quando la creazione per copia è più efficiente |
| [Singleton](singleton.md) | utilizza | Le concrete factory sono spesso implementate come Singleton |
| [Program to an Interface](gof-principles.md) | fondamento | Abstract Factory è un'applicazione diretta di questo principio |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | Creational Patterns | p. 87 | Abstract Factory — Intent, Applicability, Structure, Participants, Collaborations |
| Design Patterns (GoF) | Creational Patterns | p. 93 | Abstract Factory — Sample Code, Known Uses, Related Patterns |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
