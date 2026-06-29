# Prototype

> **Categoria**: pattern
> **Priorità**: MEDIUM
> **ID Grafo**: `pattern-prototype`

---

## Descrizione

Il Prototype specifica i tipi di oggetti da creare usando un'istanza prototipale e crea nuovi oggetti copiando questo prototipo. L'operazione `clone()` permette di creare nuove istanze senza dipendere dalle loro classi concrete. Il pattern è particolarmente utile quando la costruzione di un oggetto è costosa o quando le classi da istanziare sono determinate a runtime. La copia può essere superficiale (shallow copy) o profonda (deep copy).

## Quando usarlo

- Quando le classi da istanziare sono determinate a runtime, ad esempio tramite configurazione
- Quando si vuole evitare la creazione di una gerarchia di factory parallela a quella dei prodotti
- Quando le istanze di una classe possono avere solo poche combinazioni di stato (prototipi predefiniti)
- Quando la creazione di un oggetto è più costosa della sua clonazione
- Quando il sistema deve essere indipendente da come i suoi prodotti vengono creati, composti e rappresentati

## Quando NON usarlo

- Quando ogni oggetto ha una configurazione unica e complessa, rendendo la clonazione difficile
- Quando gli oggetti hanno riferimenti circolari che rendono la deep copy problematica
- Quando le classi coinvolte non supportano la clonazione (es. risorse di sistema, connection pool)
- Quando la copia di un oggetto solleva problemi di identità o condivisione accidentale dello stato
- Quando si lavora con oggetti immutabili, dove la clonazione non ha senso

## Vantaggi

- Evita la necessità di una gerarchia di factory parallela
- Riduce il costo di creazione per oggetti costosi da istanziare
- Permette di aggiungere e rimuovere prototipi a runtime
- Permette di specificare nuovi oggetti variando la struttura e i valori del prototipo
- Riduce il numero di classi nel sistema rispetto ad altri pattern creazionali

## Svantaggi

- La clonazione profonda (deep copy) può essere complessa, specialmente con grafi di oggetti
- Ogni sottoclasse di Prototype deve implementare `clone()`, che può essere difficile per classi esistenti
- Può portare a problemi di condivisione accidentale dello stato tra prototipo e clone
- La gestione della copia di oggetti con risorse esterne (file, socket) è complessa
- Il pattern può essere abusato per evitare una corretta progettazione della creazione

## Regole

1. La classe Prototype DEVE dichiarare un metodo `clone()` che restituisce una copia dell'oggetto
2. I ConcretePrototype DEVONO implementare `clone()` correttamente
3. Il client DEVE usare solo il metodo `clone()` sul prototipo, non i costruttori diretti
4. La scelta tra shallow copy e deep copy DEVE essere coerente con il dominio
5. Il prototipo NON DEVE condividere accidentalmente riferimenti mutabili con i suoi cloni

## Best Practices

- Documentare chiaramente se `clone()` esegue shallow o deep copy
- Per la deep copy, considerare l'uso di costruttori di copia o serializzazione
- Mantenere un registry di prototipi predefiniti per un accesso centralizzato
- In Java, preferire costruttori di copia o metodi factory statici rispetto a `Cloneable`
- Assicurarsi che i campi immutabili siano condivisi in sicurezza tra prototipo e clone

## Errori comuni

- Eseguire shallow copy quando è necessaria deep copy, causando condivisione accidentale dello stato
- Dimenticare di clonare correttamente gli oggetti mutabili all'interno del prototipo
- Usare `Cloneable` in Java senza sovrascrivere correttamente `clone()` per eseguire deep copy
- Non gestire correttamente le eccezioni durante la clonazione
- Confondere il pattern Prototype con la semplice copia di oggetti

## Esempi

### ✅ Buon esempio — Prototype per figure musicali in un editor

```java
// Prototype astratto
public abstract class Graphic implements Cloneable {
    private String id;
    protected Position position;
    protected Style style;

    public Graphic(String id) {
        this.id = id;
        this.position = new Position(0, 0);
        this.style = new Style();
    }

    // Costruttore di copia (alternativa sicura a Cloneable)
    public Graphic(Graphic source) {
        this.id = source.id;
        this.position = new Position(source.position);
        this.style = new Style(source.style);
    }

    public abstract Graphic clone();
    public abstract void draw();

    public void setPosition(int x, int y) {
        position.setX(x);
        position.setY(y);
    }

    public String getId() { return id; }
}

// Supporto per posizione (mutabile)
public class Position {
    private int x, y;

    public Position(int x, int y) { this.x = x; this.y = y; }

    // Costruttore di copia per deep copy
    public Position(Position source) { this.x = source.x; this.y = source.y; }

    public int getX() { return x; }
    public int getY() { return y; }
    public void setX(int x) { this.x = x; }
    public void setY(int y) { this.y = y; }
}

public class Style {
    private String color = "black";
    private int size = 12;

    public Style() {}

    public Style(Style source) {
        this.color = source.color;
        this.size = source.size;
    }

    public void setColor(String color) { this.color = color; }
    public void setSize(int size) { this.size = size; }
}

// ConcretePrototype: Nota Musicale
public class MusicalNote extends Graphic {
    private String note;
    private int duration;  // immutable (int)

    public MusicalNote(String id, String note, int duration) {
        super(id);
        this.note = note;
        this.duration = duration;
    }

    // Costruttore di copia
    public MusicalNote(MusicalNote source) {
        super(source);
        this.note = source.note;
        this.duration = source.duration;
    }

    @Override
    public Graphic clone() {
        // Deep copy: Position e Style sono copiati nel costruttore di copia
        return new MusicalNote(this);
    }

    @Override
    public void draw() {
        System.out.println("Disegno nota " + note + " (durata: " + duration
            + ") in posizione (" + position.getX() + ", " + position.getY() + ")"
            + " colore: " + style.getColor());
    }
}

// ConcretePrototype: Battuta
public class Staff extends Graphic {
    private List<Graphic> elements = new ArrayList<>();

    public Staff(String id) {
        super(id);
    }

    // Costruttore di copia con deep copy della lista
    public Staff(Staff source) {
        super(source);
        this.elements = new ArrayList<>();
        for (Graphic element : source.elements) {
            this.elements.add(element.clone());  // Deep copy di ogni elemento
        }
    }

    @Override
    public Graphic clone() {
        return new Staff(this);
    }

    @Override
    public void draw() {
        System.out.println("=== Battuta in posizione (" + position.getX()
            + ", " + position.getY() + ") ===");
        for (Graphic element : elements) {
            element.draw();
        }
    }

    public void addElement(Graphic element) {
        elements.add(element);
    }
}

// Registry di prototipi
public class GraphicRegistry {
    private Map<String, Graphic> prototypes = new HashMap<>();

    public void registerPrototype(String key, Graphic prototype) {
        prototypes.put(key, prototype);
    }

    public Graphic createClone(String key) {
        Graphic prototype = prototypes.get(key);
        if (prototype == null) {
            throw new IllegalArgumentException("Prototipo non trovato: " + key);
        }
        return prototype.clone();
    }
}

// Utilizzo
public class MusicEditor {
    public static void main(String[] args) {
        // Crea prototipi predefiniti
        MusicalNote quarterNote = new MusicalNote("quarter", "DO", 4);
        quarterNote.setPosition(0, 0);
        quarterNote.getStyle().setColor("black");

        MusicalNote halfNote = new MusicalNote("half", "RE", 8);
        halfNote.setPosition(0, 0);
        halfNote.getStyle().setColor("blue");

        Staff staff = new Staff("staff");
        staff.addElement(quarterNote.clone());
        staff.addElement(halfNote.clone());

        // Registry
        GraphicRegistry registry = new GraphicRegistry();
        registry.registerPrototype("quarter", quarterNote);
        registry.registerPrototype("half", halfNote);
        registry.registerPrototype("staff", staff);

        // Clonazione da registry
        Graphic note1 = registry.createClone("quarter");
        note1.setPosition(10, 20);

        Graphic note2 = registry.createClone("quarter");
        note2.setPosition(20, 30);

        Staff staffCopy = (Staff) registry.createClone("staff");
        staffCopy.draw();
    }
}
```

Questo è un buon esempio perché usa costruttori di copia per garantire deep copy corretta di tutti i campi mutabili (`Position`, `Style`, `elements`). I prototipi sono registrati in un `GraphicRegistry` e clonati su richiesta. Ogni clone è completamente indipendente dall'originale.

### ❌ Cattivo esempio — Shallow copy che causa condivisione accidentale

```java
public class Graphic implements Cloneable {
    private String id;
    private Position position;  // MUTABILE — attenzione!
    private Style style;        // MUTABILE — attenzione!
    private List<Graphic> children;

    public Graphic(String id, int x, int y) {
        this.id = id;
        this.position = new Position(x, y);
        this.style = new Style();
        this.children = new ArrayList<>();
    }

    // Cattivo: usa clone() di Object che fa shallow copy
    @Override
    public Graphic clone() {
        try {
            return (Graphic) super.clone();
            // PROBLEMA: position, style e children sono CONDIVISI con l'originale!
        } catch (CloneNotSupportedException e) {
            throw new RuntimeException(e);
        }
    }
}

// Utilizzo — bug a runtime!
Graphic original = new Graphic("nota1", 10, 20);
Graphic clone = original.clone();

// Modifica del clone modifica anche l'originale!
clone.getPosition().setX(100);
System.out.println(original.getPosition().getX());  // OUTPUT: 100 — BUG!

// Aggiungere un figlio al clone lo aggiunge anche all'originale!
clone.getChildren().add(new Graphic("child", 0, 0));
System.out.println(original.getChildren().size());  // OUTPUT: 1 — BUG!
```

Questo è un cattivo esempio perché `super.clone()` in Java esegue una shallow copy, copiando solo i riferimenti a `position`, `style` e `children`. Qualsiasi modifica allo stato mutabile del clone si riflette sull'originale, causando bug difficili da rintracciare. Un costruttore di copia con deep copy esplicita sarebbe la soluzione corretta.

## Checklist

- [ ] Il metodo `clone()` esegue deep copy di tutti i campi mutabili?
- [ ] I riferimenti a oggetti immutabili (String, Integer) sono condivisi in sicurezza?
- [ ] Le liste e collezioni sono copiate con nuovi contenitori e nuovi elementi?
- [ ] Il prototipo e il clone sono completamente indipendenti?
- [ ] Esiste un costruttore di copia come alternativa sicura a Cloneable?
- [ ] Esiste un registry di prototipi per accesso centralizzato?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[dependency-inversion-principle|Dependency Inversion Principle]] | IMPLEMENTS | prototype incapsula la creazione di oggetti, invertendo la dipendenza verso le astrazioni |
| [[open-closed-principle|Open Closed Principle]] | IMPLEMENTS | prototype permette di estendere il sistema con nuovi prodotti senza modificare il codice esistente |
| [Abstract Factory](abstract-factory.md) | alternativa | Prototype può sostituire Abstract Factory in certi contesti |
| [Factory Method](factory-method.md) | confronto | Prototype usa clonazione invece di ereditarietà per creare oggetti |
| [Singleton](singleton.md) | confronto | Singleton gestisce una singola istanza; Prototype crea copie |
| [Composite](composite.md) | combinato | Prototype può clonare strutture Composite complesse |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | Creational Patterns | p. 117 | Prototype — Intent, Applicability, Structure, Participants, Collaborations |
| Design Patterns (GoF) | Creational Patterns | p. 124 | Prototype — Sample Code, Known Uses, Related Patterns |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
