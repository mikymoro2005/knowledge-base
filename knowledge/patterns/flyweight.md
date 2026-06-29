# Flyweight

> **Categoria**: pattern
> **Priorità**: MEDIUM
> **ID Grafo**: `pattern-flyweight`

---

## Descrizione

Il Flyweight (also noto come Peso Leggero) utilizza la condivisione per supportare un gran numero di oggetti con granularità fine in modo efficiente in termini di memoria. Divide lo stato di un oggetto in intrinseco (intrinsic state, condivisibile) ed estrinseco (extrinsic state, passato dal client). Gli oggetti Flyweight con lo stesso stato intrinseco sono condivisi tramite un FlyweightFactory che gestisce un pool di oggetti riutilizzabili. Questo pattern è essenziale quando un sistema deve creare un grande numero di oggetti simili.

## Quando usarlo

- Quando un sistema deve supportare un numero molto grande di oggetti a granularità fine
- Quando il costo di memorizzazione di molti oggetti è troppo alto a causa della quantità
- Quando la maggior parte dello stato degli oggetti può essere reso estrinseco
- Quando gli oggetti condivisi possono sostituire molti oggetti non condivisi senza alterare la funzionalità
- Quando l'identità dell'oggetto non è importante (gli oggetti sono value object)
- Quando il raggruppamento per stato intrinseco riduce significativamente il numero di oggetti

## Quando NON usarlo

- Quando il risparmio di memoria non giustifica la complessità aggiuntiva
- Quando la separazione tra stato intrinseco ed estrinseco rende il codice meno chiaro
- Quando il costo di calcolo per estrarre e passare lo stato estrinseco supera il risparmio di memoria
- Quando gli oggetti hanno poca sovrapposizione di stato intrinseco (pochi oggetti condividibili)
- Quando la concorrenza rende complessa la gestione dello stato condiviso

## Vantaggi

- Riduce drasticamente il numero di oggetti in memoria quando molti condividono lo stesso stato
- Riduce la memoria totale occupata, migliorando le prestazioni della cache CPU
- Centralizza lo stato intrinseco, facilitandone la gestione
- Permette di modellare oggetti a granularità fine che altrimenti sarebbero troppo costosi
- Separa lo stato contestuale (estrinseco) dallo stato intrinseco dell'oggetto

## Svantaggi

- Aumenta la complessità del design separando lo stato in due categorie
- Richiede di calcolare e passare lo stato estrinseco a ogni operazione
- Il codice può diventare meno intuitivo perché lo stato è sparso tra flyweight e client
- Può introdurre overhead di calcolo se lo stato estrinseco è costoso da preparare
- La gestione del pool di flyweight può introdurre complessità aggiuntiva

## Regole

1. Lo stato intrinseco (intrinsic state) DEVE essere indipendente dal contesto e condivisibile
2. Lo stato estrinseco (extrinsic state) DEVE essere passato dal client nelle operazioni
3. Il FlyweightFactory DEVE mantenere un pool di flyweight e restituire oggetti esistenti quando possibile
4. I flyweight DEVONO essere immutabili nello stato intrinseco (no setter per campi intrinseci)
5. Il client DEVE calcolare e passare lo stato estrinseco al flyweight
6. I flyweight DEVONO essere intercambiabili quando hanno lo stesso stato intrinseco

## Best Practices

- Progettare i flyweight come oggetti immutabili nello stato intrinseco
- Usare una factory centralizzata per garantire la corretta condivisione
- Valutare il trade-off tra risparmio di memoria e complessità prima di applicare il pattern
- Considerare l'uso del pattern per caratteri in editor di testo, icone in UI, o particelle in giochi
- Documentare chiaramente cosa è stato intrinseco e cosa è estrinseco

## Errori comuni

- Condividere accidentalmente stato mutabile tra più contesti (race condition)
- Non separare correttamente stato intrinseco ed estrinseco, portando a condivisione errata
- Applicare il pattern quando il risparmio di memoria è trascurabile
- Dimenticare di rendere immutabile lo stato intrinseco condiviso tra thread
- Non usare una factory, lasciando che i client creino flyweight direttamente
- Creare troppi flyweight con stato intrinseco diverso, annullando il beneficio

## Esempi

### ✅ Buon esempio — Flyweight per glifi in un word processor

```java
import java.util.HashMap;
import java.util.Map;

// Flyweight — oggetto condiviso
public class Glyph {
    private final char character;
    private final String fontName;
    private final int fontSize;
    private final boolean bold;

    // Costruttore — stato INTRINSECO (immutabile, condivisibile)
    public Glyph(char character, String fontName, int fontSize, boolean bold) {
        this.character = character;
        this.fontName = fontName;
        this.fontSize = fontSize;
        this.bold = bold;
    }

    // Operazione che riceve lo stato ESTRINSECO dal client
    public void draw(int x, int y, String color) {
        System.out.println("Glyph '" + character + "' [font=" + fontName
            + ", size=" + fontSize + ", bold=" + bold
            + "] in (" + x + ", " + y + ") colore=" + color);
    }

    public char getCharacter() { return character; }
    public String getFontName() { return fontName; }
    public int getFontSize() { return fontSize; }
    public boolean isBold() { return bold; }
}

// FlyweightFactory — gestisce il pool di glifi condivisi
public class GlyphFactory {
    private Map<String, Glyph> glyphPool = new HashMap<>();

    // Crea una chiave univoca per lo stato intrinseco
    private String key(char c, String font, int size, boolean bold) {
        return c + "|" + font + "|" + size + "|" + bold;
    }

    // Restituisce un Glyph esistente o ne crea uno nuovo
    public Glyph getGlyph(char character, String fontName, int fontSize, boolean bold) {
        String k = key(character, fontName, fontSize, bold);
        Glyph glyph = glyphPool.get(k);

        if (glyph == null) {
            glyph = new Glyph(character, fontName, fontSize, bold);
            glyphPool.put(k, glyph);
            System.out.println("GlyphFactory: creato nuovo Glyph per '" + character + "'");
        } else {
            System.out.println("GlyphFactory: riutilizzato Glyph per '" + character + "'");
        }
        return glyph;
    }

    public int getPoolSize() {
        return glyphPool.size();
    }
}

// Client — utilizza i flyweight passando lo stato estrinseco
public class WordProcessor {
    private GlyphFactory glyphFactory;
    private List<GlyphPosition> document = new ArrayList<>();

    // Stato estrinseco: posizione e colore di ogni carattere
    private static class GlyphPosition {
        Glyph glyph;
        int x, y;
        String color;

        GlyphPosition(Glyph glyph, int x, int y, String color) {
            this.glyph = glyph;
            this.x = x;
            this.y = y;
            this.color = color;
        }
    }

    public WordProcessor(GlyphFactory factory) {
        this.glyphFactory = factory;
    }

    public void insertText(String text, String fontName, int fontSize,
                           boolean bold, String color) {
        int startX = 0;
        int startY = 0;
        int currentX = startX;

        for (char c : text.toCharArray()) {
            Glyph glyph = glyphFactory.getGlyph(c, fontName, fontSize, bold);
            document.add(new GlyphPosition(glyph, currentX, startY, color));
            currentX += fontSize / 2; // Spaziatura orizzontale
        }
    }

    public void render() {
        for (GlyphPosition gp : document) {
            gp.glyph.draw(gp.x, gp.y, gp.color);
        }
    }

    public int getCharacterCount() {
        return document.size();
    }

    public static void main(String[] args) {
        GlyphFactory factory = new GlyphFactory();
        WordProcessor wp = new WordProcessor(factory);

        // Un paragrafo lungo — molti caratteri ripetuti
        wp.insertText("Hello World! This is a Flyweight example.", "Arial", 12, false, "black");
        wp.insertText("Hello again!", "Arial", 12, false, "red");
        wp.insertText("Bold Title", "Arial", 16, true, "blue");

        System.out.println("\n=== RENDERING ===");
        wp.render();

        System.out.println("\nStatistiche:");
        System.out.println("Caratteri totali nel documento: " + wp.getCharacterCount());
        System.out.println("Glyph unici (pool): " + factory.getPoolSize());
        System.out.println("Risparmio: " + (wp.getCharacterCount() - factory.getPoolSize())
            + " oggetti non creati");
    }
}
```

Questo è un buon esempio perché lo stato intrinseco (carattere, font, dimensione, grassetto) è condiviso tra tutte le occorrenze dello stesso glifo, mentre lo stato estrinseco (posizione x/y, colore) è passato dal client al momento del rendering. Per un documento di 1000 caratteri, se ci sono solo 52 caratteri unici più 2 font e 2 dimensioni, si creano al massimo poche centinaia di flyweight invece di 1000 oggetti separati.

### ❌ Cattivo esempio — Oggetti non condivisi che consumano memoria inutilmente

```java
// Cattivo: ogni carattere è un oggetto separato — nessuna condivisione
public class CharacterGlyph {
    private char character;
    private String fontName;
    private int fontSize;
    private boolean bold;
    private int x;
    private int y;
    private String color;

    // Ogni occorrenza di un carattere è un oggetto separato
    public CharacterGlyph(char character, String fontName, int fontSize,
                          boolean bold, int x, int y, String color) {
        this.character = character;
        this.fontName = fontName;
        this.fontSize = fontSize;
        this.bold = bold;
        this.x = x;
        this.y = y;
        this.color = color;
    }

    public void draw() {
        System.out.println("Glyph '" + character + "' in (" + x + ", " + y + ")");
    }
}

// Client che crea un oggetto per OGNI carattere
public class WordProcessor {
    private List<CharacterGlyph> glyphs = new ArrayList<>();

    public void insertText(String text, String font, int size, boolean bold, String color) {
        int x = 0;
        int y = 0;
        for (char c : text.toCharArray()) {
            // Crea un nuovo oggetto per OGNI carattere
            glyphs.add(new CharacterGlyph(c, font, size, bold, x, y, color));
            x += 10;
        }
    }

    // Per un documento di 1MB di testo...
    // Servono 1.000.000 di oggetti CharacterGlyph!
    // Con Flyweight: solo ~100 oggetti (caratteri × font × dimensione)
}
```

Questo è un cattivo esempio perché ogni carattere nel documento è un oggetto separato, anche quando molti condividono lo stesso carattere, font e dimensione. Per un documento di 100.000 caratteri con solo 100 combinazioni uniche di stato, si creano 100.000 oggetti invece di 100. Il costo in memoria e in overhead di garbage collection è enorme, specialmente per un word processor che gestisce documenti lunghi.

## Checklist

- [ ] Il pattern divide lo stato in intrinseco (condivisibile) ed estrinseco (passato dal client)?
- [ ] Il FlyweightFactory garantisce la corretta condivisione degli oggetti?
- [ ] Lo stato intrinseco è immutabile e thread-safe?
- [ ] Il risparmio di memoria giustifica la complessità aggiuntiva?
- [ ] Il client passa correttamente lo stato estrinseco a ogni operazione?
- [ ] L'identità degli oggetti non è importante (possono essere condivisi)?
- [ ] Il pool di flyweight non diventa esso stesso un problema di memoria?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | flyweight isola responsabilità specifiche in classi separate |
| [Composite](composite.md) | combinato | Flyweight può condividere foglie in strutture Composite |
| [Singleton](singleton.md) | simile | La FlyweightFactory è spesso un Singleton |
| [Factory Method](factory-method.md) | utilizzato in | Factory Method può essere usato per implementare la creazione nel FlyweightFactory |
| [State](state.md) | confronto | Flyweight condivide oggetti; State cambia comportamento in base allo stato |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | Structural Patterns | p. 195 | Flyweight — Intent, Applicability, Structure, Participants, Collaborations |
| Design Patterns (GoF) | Structural Patterns | p. 204 | Flyweight — Sample Code: Glyph/GlyphFactory, Known Uses, Related Patterns |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
