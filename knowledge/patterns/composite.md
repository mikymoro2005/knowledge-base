# Composite

> **Categoria**: pattern
> **Priorità**: HIGH
> **ID Grafo**: `pattern-composite`

---

## Descrizione

Il Composite compone oggetti in strutture ad albero per rappresentare gerarchie parte-tutto. Permette ai client di trattare oggetti individuali e composizioni di oggetti in modo uniforme. Una interfaccia Component comune dichiara le operazioni, Leaf implementa il comportamento per gli oggetti primitivi, e Composite implementa il comportamento per i contenitori che possono avere figli. Il pattern rende il client indipendente dalla complessità della struttura.

## Quando usarlo

- Quando si vuole rappresentare gerarchie parte-tutto
- Quando i client devono poter ignorare la differenza tra composizioni di oggetti e oggetti singoli
- Quando si lavora con strutture ad albero ricorsive
- Quando si vuole che il client tratti oggetti composti e primitivi in modo uniforme
- Quando la struttura dell'albero può variare in profondità e complessità

## Quando NON usarlo

- Quando il sistema ha solo oggetti primitivi e non richiede composizioni
- Quando l'interfaccia Component deve essere diversa per Leaf e Composite (design squilibrato)
- Quando la specializzazione dei figli (es. vincoli di tipo) è importante e non può essere gestita a runtime
- Quando il pattern viola il principio di Liskov (es. se Leaf aggiunge eccezioni per metodi mai usati)

## Vantaggi

- Rende il client semplice: tratta tutti gli oggetti in modo uniforme
- Facilita l'aggiunta di nuovi tipi di Component (Leaf e Composite)
- Supporta strutture ricorsive naturalmente
- Rispetta OCP: nuove classi Component possono essere aggiunte senza modificare il client
- Incoraggia un design flessibile con strutture ad albero

## Svantaggi

- Può rendere il design troppo generale: è difficile restringere i tipi di figli in un Composite
- Alcune operazioni hanno senso solo per Composite ma devono essere dichiarate in Component (es. add, remove)
- Le implementazioni di Leaf che gestiscono metodi add/remove con eccezioni violano LSP
- La struttura ad albero può consumare molta memoria per alberi molto grandi

## Regole

1. L'interfaccia Component DEVE dichiarare le operazioni comuni a Leaf e Composite
2. Leaf DEVE implementare il comportamento primitivo per gli elementi foglia
3. Composite DEVE mantenere una lista di figli (Component) e implementare le operazioni delegando
4. Il client DEVE interagire solo con l'interfaccia Component
5. I metodi di gestione dei figli (add, remove) POSSONO essere dichiarati in Component o in Composite

## Best Practices

- Dichiarare le operazioni di gestione dei figli in Composite se non tutte le operazioni hanno senso per Leaf
- Fornire un'implementazione di default in Component che lancia UnsupportedOperationException
- Considerare l'uso di un iteratore per attraversare la struttura Composite
- Implementare operazioni ricorsive nei Composite delegando ai figli
- Mantenere un riferimento al parent per facilitare la navigazione verso l'alto

## Errori comuni

- Non bilanciare l'interfaccia Component: includere solo metodi che hanno senso sia per Leaf che per Composite
- Violare il principio di Liskov creando Leaf che lanciano eccezioni per metodi come add/remove
- Non implementare correttamente la ricorsione nel Composite
- Dimenticare di propagare le operazioni a tutti i figli nel Composite
- Usare Composite quando la struttura non è realmente gerarchica

## Esempi

### ✅ Buon esempio — Composite per un sistema di disegno grafico

```java
import java.util.ArrayList;
import java.util.List;

// Component
public interface Graphic {
    void draw();
    void move(int dx, int dy);
    void resize(double scale);
    void add(Graphic graphic);     // può lanciare UnsupportedOperationException
    void remove(Graphic graphic);  // può lanciare UnsupportedOperationException
    Graphic getChild(int index);   // può lanciare UnsupportedOperationException
}

// Leaf — oggetto primitivo
public class Line implements Graphic {
    private int x1, y1, x2, y2;
    private String color = "black";

    public Line(int x1, int y1, int x2, int y2) {
        this.x1 = x1;
        this.y1 = y1;
        this.x2 = x2;
        this.y2 = y2;
    }

    @Override
    public void draw() {
        System.out.println("Disegno linea da (" + x1 + "," + y1 + ") a ("
            + x2 + "," + y2 + ") colore: " + color);
    }

    @Override
    public void move(int dx, int dy) {
        x1 += dx; y1 += dy;
        x2 += dx; y2 += dy;
    }

    @Override
    public void resize(double scale) {
        x2 = (int) (x1 + (x2 - x1) * scale);
        y2 = (int) (y1 + (y2 - y1) * scale);
    }

    // Leaf non supporta add/remove/getChild
    @Override
    public void add(Graphic graphic) {
        throw new UnsupportedOperationException("Line non può contenere elementi");
    }

    @Override
    public void remove(Graphic graphic) {
        throw new UnsupportedOperationException("Line non può contenere elementi");
    }

    @Override
    public Graphic getChild(int index) {
        throw new UnsupportedOperationException("Line non ha figli");
    }
}

// Leaf — cerchio
public class Circle implements Graphic {
    private int centerX, centerY;
    private int radius;
    private String fillColor = "transparent";

    public Circle(int centerX, int centerY, int radius) {
        this.centerX = centerX;
        this.centerY = centerY;
        this.radius = radius;
    }

    @Override
    public void draw() {
        System.out.println("Disegno cerchio centro (" + centerX + "," + centerY
            + ") raggio " + radius + " riempimento: " + fillColor);
    }

    @Override
    public void move(int dx, int dy) {
        centerX += dx;
        centerY += dy;
    }

    @Override
    public void resize(double scale) {
        radius = (int) (radius * scale);
    }

    // Leaf — add/remove/getChild non supportati
    @Override
    public void add(Graphic graphic) {
        throw new UnsupportedOperationException("Circle non può contenere elementi");
    }

    @Override
    public void remove(Graphic graphic) {
        throw new UnsupportedOperationException("Circle non può contenere elementi");
    }

    @Override
    public Graphic getChild(int index) {
        throw new UnsupportedOperationException("Circle non ha figli");
    }
}

// Composite — contiene Graphics figli
public class Picture implements Graphic {
    private List<Graphic> children = new ArrayList<>();
    private String name;

    public Picture(String name) {
        this.name = name;
    }

    @Override
    public void draw() {
        System.out.println("=== Picture: " + name + " ===");
        for (Graphic child : children) {
            child.draw();  // Delega ricorsiva
        }
        System.out.println("=== Fine " + name + " ===");
    }

    @Override
    public void move(int dx, int dy) {
        for (Graphic child : children) {
            child.move(dx, dy);
        }
    }

    @Override
    public void resize(double scale) {
        for (Graphic child : children) {
            child.resize(scale);
        }
    }

    @Override
    public void add(Graphic graphic) {
        children.add(graphic);
    }

    @Override
    public void remove(Graphic graphic) {
        children.remove(graphic);
    }

    @Override
    public Graphic getChild(int index) {
        return children.get(index);
    }

    public int getChildCount() {
        return children.size();
    }
}

// Client — tratta tutti gli oggetti come Graphic
public class DrawingApplication {
    public static void main(String[] args) {
        // Crea oggetti primitivi
        Graphic line1 = new Line(0, 0, 100, 100);
        Graphic line2 = new Line(50, 50, 150, 50);
        Graphic circle = new Circle(75, 75, 30);

        // Crea composizioni
        Picture house = new Picture("Casa");
        house.add(new Line(100, 200, 100, 300));  // muro sinistro
        house.add(new Line(100, 300, 200, 300));  // muro destro
        house.add(new Line(200, 300, 200, 200));  // muro destro
        house.add(new Line(100, 200, 200, 200));  // soffitto

        Picture roof = new Picture("Tetto");
        roof.add(new Line(80, 200, 150, 130));
        roof.add(new Line(150, 130, 220, 200));
        house.add(roof);  // Composite dentro Composite!

        // Tratta tutto uniformemente
        List<Graphic> allGraphics = List.of(line1, line2, circle, house);
        for (Graphic g : allGraphics) {
            g.draw();    // Stessa interfaccia per tutti
            g.move(10, 20);
            g.draw();    // Verifica movimento
        }
    }
}
```

Questo è un buon esempio perché `Graphic` (Component) definisce un'interfaccia uniforme per tutti gli elementi. `Line` e `Circle` (Leaf) implementano il comportamento primitivo, mentre `Picture` (Composite) contiene una lista di `Graphic` e delega le operazioni a tutti i figli. Il client tratta `Line`, `Circle` e `Picture` allo stesso modo. La struttura ad albero permette composizioni ricorsive (`Picture` dentro `Picture`).

### ❌ Cattivo esempio — Violazione di Liskov nel Composite

```java
// Cattivo: Componente che forza il supporto di tutti i metodi
public interface Graphic {
    void draw();
    void add(Graphic g);
    void remove(Graphic g);
    Graphic getChild(int index);
    void setBounds(int x, int y, int w, int h);
    int getChildCount();
    Graphic[] getChildren();
}

// Leaf costretto a implementare metodi che non hanno senso
public class Line implements Graphic {
    // ... campi ...

    @Override
    public void add(Graphic g) {
        // NON supportato — ma il client non lo sa!
    }

    @Override
    public void remove(Graphic g) {
        // NO-OP silenzioso — bug silenzioso!
    }

    @Override
    public Graphic getChild(int index) {
        return null; // Comportamento inaspettato per il client
    }

    @Override
    public int getChildCount() {
        return 0;
    }

    @Override
    public Graphic[] getChildren() {
        return new Graphic[0];
    }

    @Override
    public void setBounds(int x, int y, int w, int h) {
        throw new RuntimeException("Non implementato!");
    }

    @Override
    public void draw() {
        System.out.println("Disegno linea");
    }
}

// Client vulnerabile — riceve null e va in NPE
public class Client {
    public void process(Graphic g) {
        g.draw();
        // Il client non sa se g è un Leaf o Composite
        Graphic child = g.getChild(0); // NPE per Line!
        child.draw();
    }
}
```

Questo è un cattivo esempio perché l'interfaccia `Graphic` include molti metodi che non hanno senso per un `Line` (Leaf). La Leaf li implementa con no-op silenziosi o valori null, causando bug a runtime. Il client non può distinguere tra Leaf e Composite se non con `instanceof`, il che rompe la trasparenza del pattern. Le eccezioni runtime in metodi come `setBounds` violano il principio di Liskov.

## Checklist

- [ ] L'interfaccia Component include solo operazioni che hanno senso per tutti i tipi di nodo?
- [ ] Leaf e Composite implementano l'interfaccia Component correttamente?
- [ ] Composite delega le operazioni a tutti i figli?
- [ ] Il client tratta Leaf e Composite uniformemente (no instanceof)?
- [ ] La struttura supporta composizioni ricorsive (Composite dentro Composite)?
- [ ] I metodi add/remove/getChild hanno implementazioni di default sensate?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | composite isola responsabilità specifiche in classi separate |
| [[builder|Builder]] | RELATED_TO | Builder costruisce strutture complesse come Composite |
| [[iterator|Iterator]] | RELATED_TO | Iterator è spesso usato per attraversare strutture Composite |
| [[visitor|Visitor]] | RELATED_TO | Visitor opera su strutture Composite per aggiungere operazioni |
| [Decorator](decorator.md) | confronto | Composite e Decorator hanno strutture simili; Decorator aggiunge responsabilità, Composite aggrega oggetti |
| [Flyweight](flyweight.md) | combinato | Flyweight può essere usato per condividere foglie in strutture Composite |
| [Iterator](iterator.md) | combinato | Iterator è spesso usato per attraversare strutture Composite |
| [Visitor](visitor.md) | combinato | Visitor può applicare operazioni su strutture Composite senza modificarle |
| [Favor Composition](gof-principles.md) | fondamento | Composite è un'applicazione diretta del principio di composizione |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | Structural Patterns | p. 163 | Composite — Intent, Applicability, Structure, Participants, Collaborations |
| Design Patterns (GoF) | Structural Patterns | p. 172 | Composite — Sample Code: Graphic/Line/Picture, Known Uses, Related Patterns |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
