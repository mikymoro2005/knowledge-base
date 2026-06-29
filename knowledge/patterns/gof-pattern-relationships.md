# Pattern Relationships and Categories

> **Categoria**: pattern
> **Priorita**: HIGH
> **ID Grafo**: `gof-pattern-relationships`

---

## Descrizione

I 23 Design Pattern del GoF (Gang of Four) sono organizzati in tre categorie: Creazionali (5 pattern), Strutturali (7 pattern) e Comportamentali (11 pattern). I pattern raramente vengono usati isolatamente; in sistemi reali collaborano tra loro in modi prevedibili. Comprendere le relazioni tra pattern e fondamentale per progettare soluzioni coerenti ed efficaci.

### Categorie

**Creazionali (Creational)** - Astrangono il processo di istanziazione:
- Abstract Factory, Builder, Factory Method, Prototype, Singleton

**Strutturali (Structural)** - Compongono classi e oggetti per formare strutture piu grandi:
- Adapter, Bridge, Composite, Decorator, Facade, Flyweight, Proxy

**Comportamentali (Behavioral)** - Distribuiscono algoritmi e responsabilita tra oggetti:
- Chain of Responsibility, Command, Interpreter, Iterator, Mediator, Memento, Observer, State, Strategy, Template Method, Visitor

## Quando usarlo

- Quando si progetta l'architettura di un sistema e si vogliono identificare pattern collaboranti
- Quando si fa code review e si vuole verificare che i pattern siano usati in modo coerente
- Quando si refactoring di codice: sostituire pattern isolati con combinazioni appropriate
- Quando si vuole documentare l'architettura del sistema in termini di pattern e loro relazioni
- Quando si insegnano i pattern e si vuole mostrare come interagiscono in contesti reali

## Quando NON usarlo

- Quando si forza l'uso di pattern multipli per problemi semplici che non li richiedono
- Quando le relazioni tra pattern sono confuse, portando a un design eccessivamente complesso
- Quando non si comprende appieno come i pattern collaborano (rischio di misuse)
- Quando si usano pattern in modi non documentati senza comprendere le conseguenze

## Vantaggi

- Fornisce una visione d'insieme del catalogo GoF e delle relazioni tra pattern
- Aiuta a progettare sistemi che usano pattern in modo coerente e sinergico
- Riduce il rischio di conflitti architetturali tra pattern
- Facilita la comunicazione tra sviluppatori usando un vocabolario comune di pattern e relazioni
- Guida le decisioni di design quando si combinano pattern (cosa funziona bene insieme)

## Svantaggi

- Rischio di over-engineering applicando troppi pattern a un problema semplice
- La complessita delle relazioni puo essere schiacciante per chi non conosce bene i pattern
- Le relazioni sono linee guida, non regole rigide - ogni contesto e diverso
- Alcune relazioni possono essere obsolete o variare in base all'implementazione

## Regole

1. I pattern sono strumenti, non obiettivi: usarli solo quando risolvono un problema reale
2. Le relazioni tra pattern sono dipendenze e collaborazioni, non regole da seguire ciecamente
3. Una combinazione di pattern deve sempre essere valutata nel contesto specifico del sistema
4. Non usare mai due pattern che risolvono lo stesso problema nello stesso contesto

## Best Practices

- Iniziare con un pattern principale e aggiungere pattern collaboranti solo quando necessari
- Documentare le relazioni tra pattern nell'architettura del sistema per future reference
- Preferire composizione a ereditarieta quando si combinano pattern (es. Strategy vs Template Method)
- Usare i pattern GoF come vocabolario comune nel team, non come prescrizioni rigide
- Studiare le relazioni per comprendere le forze e i trade-off di ogni combinazione

## Errori comuni

- Applicare pattern senza comprendere le loro relazioni, creando conflitti architetturali
- Usare troppi pattern in un unico progetto, portando a over-engineering
- Ignorare le relazioni tra pattern e poi dover fare grandi refactoring per risolvere i conflitti
- Trattare le categorie (Creational, Structural, Behavioral) come compartimenti stagni invece di vedere le relazioni trasversali

## Esempi

### Buon esempio: combinazione di pattern in un editor grafico

```java
// Un editor grafico che usa diversi pattern collaboranti

// 1. COMPOSITE: Struttura gerarchica degli elementi grafici
public abstract class Graphic {
    public abstract void draw();
    public abstract void accept(Visitor visitor);
    // ...
}

public class Picture extends Graphic {
    private List<Graphic> children = new ArrayList<>();
    public void add(Graphic g) { children.add(g); }
    @Override public void draw() { for (Graphic g : children) g.draw(); }
    @Override public void accept(Visitor v) {
        for (Graphic g : children) g.accept(v);
        v.visitPicture(this);
    }
}

public class Line extends Graphic {
    @Override public void draw() { System.out.println("Drawing line"); }
    @Override public void accept(Visitor v) { v.visitLine(this); }
}

public class Rectangle extends Graphic {
    @Override public void draw() { System.out.println("Drawing rectangle"); }
    @Override public void accept(Visitor v) { v.visitRectangle(this); }
}

// 2. VISITOR: Operazioni sulla struttura Composite
public interface Visitor {
    void visitPicture(Picture p);
    void visitLine(Line l);
    void visitRectangle(Rectangle r);
}

public class ExportVisitor implements Visitor {
    @Override public void visitPicture(Picture p) { System.out.println("Export picture group"); }
    @Override public void visitLine(Line l) { System.out.println("Export line"); }
    @Override public void visitRectangle(Rectangle r) { System.out.println("Export rectangle"); }
}

// 3. COMMAND + MEMENTO: Undo/redo delle operazioni
public interface Command {
    void execute();
    void unExecute();
}

public class AddGraphicCommand implements Command {
    private Picture parent;
    private Graphic child;
    private int index;

    public AddGraphicCommand(Picture parent, Graphic child) {
        this.parent = parent;
        this.child = child;
    }

    @Override public void execute() { parent.add(child); }
    @Override public void unExecute() { /* remove child */ }
}

// 4. FACTORY METHOD: Creazione degli elementi grafici
public abstract class GraphicFactory {
    public abstract Graphic createGraphic(String type);

    public static GraphicFactory getFactory(String format) {
        if ("vector".equals(format)) return new VectorGraphicFactory();
        return new RasterGraphicFactory();
    }
}

public class VectorGraphicFactory extends GraphicFactory {
    @Override public Graphic createGraphic(String type) {
        if ("line".equals(type)) return new Line();
        if ("rectangle".equals(type)) return new Rectangle();
        throw new IllegalArgumentException("Unknown type: " + type);
    }
}

// 5. STRATEGY: Algoritmi di rendering intercambiabili
public interface RenderingStrategy {
    void render(Graphic graphic);
}

public class VectorRenderStrategy implements RenderingStrategy {
    @Override public void render(Graphic graphic) {
        System.out.println("Rendering as vector (SVG)...");
        graphic.draw();
    }
}

public class RasterRenderStrategy implements RenderingStrategy {
    @Override public void render(Graphic graphic) {
        System.out.println("Rendering as raster (PNG)...");
        graphic.draw();
    }
}

// Utilizzo: pattern collaboranti
public class GoFPatternsDemo {
    public static void main(String[] args) {
        // Composite: costruisce una gerarchia
        Picture root = new Picture();
        root.add(new Line());
        Picture group = new Picture();
        group.add(new Rectangle());
        group.add(new Line());
        root.add(group);

        // Visitor: esporta la struttura Composite
        System.out.println("=== Export ===");
        root.accept(new ExportVisitor());

        // Factory Method: crea elementi
        GraphicFactory factory = GraphicFactory.getFactory("vector");
        Graphic newLine = factory.createGraphic("line");

        // Strategy: cambia rendering
        RenderingStrategy strategy = new VectorRenderStrategy();
        strategy.render(root);
    }
}
```

Buon esempio: I pattern collaborano naturalmente: Composite fornisce la struttura gerarchica, Visitor opera su di essa, Command incapsula le operazioni con undo supportato da Memento, Factory Method crea gli elementi, e Strategy varia il rendering. Ogni pattern risolve un problema specifico e i pattern si rafforzano a vicenda.

### Cattivo esempio: pattern usati in modo conflittuale

```java
// Cattivo esempio: misuso di pattern che crea conflitti

// Problema: due pattern che gestiscono la stessa variazione
// Strategy E Template Method usati per lo stesso scopo
public class Renderer {
    // Strategy via composizione
    private RenderAlgorithm algorithm;

    // MA anche Template Method via ereditarieta
    public final void render() {
        // ... template method steps
        algorithm.execute(); // conflitto: due meccanismi per variare
    }
}

// Problema: Visitor applicato a gerarchia che cambia frequentemente
// Ogni volta che si aggiunge un nuovo Graphic, TUTTI i Visitor devono essere aggiornati
public class NewGraphic extends Graphic {
    // Nuovo elemento - richiede aggiornamento di ExportVisitor, RenderVisitor, ecc.
}

// Problema: Singleton combinato male con Abstract Factory
// Una factory Singleton che crea troppi tipi di oggetti
public class MegaFactory {
    private static MegaFactory instance = new MegaFactory();
    private MegaFactory() {}

    public Object create(String type) {
        if (type.equals("A")) return new A();
        if (type.equals("B")) return new B();
        // ... decine di tipi - viola Single Responsibility
        return null;
    }
}
```

Cattivo esempio: Strategy e Template Method sono usati insieme per lo stesso scopo, creando confusione su quale meccanismo di variazione usare. Viene aggiunto un nuovo elemento Graphic che richiede la modifica di tutti i Visitor, dimostrando che la gerarchia non e stabile (cattivo uso di Visitor). La MegaFactory combina Singleton e Factory in modo errato, creando un God Object.

## Relazioni principali tra pattern

| Pattern A | Relazione | Pattern B | Descrizione |
|-----------|-----------|-----------|-------------|
| AbstractFactory | usa | FactoryMethod | AbstractFactory usa spesso FactoryMethod per creare i prodotti concreti |
| Builder | costruisce | Composite | Builder costruisce strutture Composite complesse passo dopo passo |
| Composite | si combina | Visitor | Visitor permette di operare sulla struttura Composite senza modificare gli elementi |
| Composite | si combina | Iterator | Iterator permette di attraversare la struttura Composite |
| Composite | si combina | Decorator | Decorator e un Composite degenerato con un solo componente |
| Decorator | e come | Composite | Decorator e un Composite con un solo figlio, usato per aggiungere responsabilita |
| Strategy | e come | Flyweight | Gli oggetti Strategy spesso non hanno stato e possono essere condivisi come Flyweight |
| TemplateMethod | usa | Strategy | Template Method e Strategy sono alternative: uno usa ereditarieta, l'altro composizione |
| State | e come | Strategy | State e simile a Strategy ma gli stati conoscono le transizioni |
| Command | usa | Memento | Command usa Memento per salvare lo stato per undo |
| Visitor | lavora_con | Composite | Visitor lavora su strutture Composite per aggiungere operazioni |
| ChainOfResponsibility | usa | Composite | Chain of Responsibility usa spesso Composite per la gerarchia padre-figlio |
| Observer | usa | Mediator | Mediator puo usare Observer per gestire le notifiche tra colleghi |
| Mediator | e come | Facade | Mediator coordina oggetti peer, Facade semplifica l'interfaccia di un sottosistema |
| Prototype | evita | FactoryMethod | Prototype evita la necessita di una gerarchia Factory parallela |

## Checklist

- [ ] I pattern scelti risolvono problemi distinti e non si sovrappongono
- [ ] Le relazioni tra pattern sono conosciute e documentate
- [ ] Non ci sono conflitti tra pattern (es. due pattern che variano lo stesso comportamento)
- [ ] I pattern Creazionali sono usati dove l'istanziazione e complessa
- [ ] I pattern Strutturali sono usati per comporre interfacce e implementazioni
- [ ] I pattern Comportamentali sono usati per distribuire algoritmi e responsabilita
- [ ] La combinazione di pattern e giustificata dalla complessita del problema
- [ ] Pattern collaboranti seguono le relazioni documentate (es. Visitor + Composite, Command + Memento)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Composite](../structural/composite.md) | si combina | Composite e la struttura su cui operano Visitor, Iterator, Chain of Responsibility |
| [Strategy](strategy.md) | alternativa | Strategy e Template Method sono approcci alternativi per la variazione di algoritmi |
| [Visitor](visitor.md) | si combina | Visitor opera su strutture Composite per aggiungere operazioni senza modificarle |
| [Command](command.md) | collabora | Command collabora con Memento per implementare undo |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | 1.6 | 18-25 | How Design Patterns solve design problems - relationships |
| Design Patterns (GoF) | Appendice | 357-361 | Pattern catalog summary and relationships |
| Design Patterns (GoF) | Capitolo 1 | 12-16 | Classification of patterns (Creational, Structural, Behavioral) |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
