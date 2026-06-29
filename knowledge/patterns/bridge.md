# Bridge

> **Categoria**: pattern
> **Priorità**: HIGH
> **ID Grafo**: `pattern-bridge`

---

## Descrizione

Il Bridge disaccoppia un'astrazione dalla sua implementazione in modo che entrambe possano variare indipendentemente. L'astrazione definisce l'interfaccia di alto livello e delega le operazioni a un oggetto Implementor. Questo elimina il legame permanente tra interfaccia e implementazione, permettendo di modificare o estendere l'implementazione senza impattare l'astrazione e viceversa. Essenzialmente, si trasforma un'ereditarietà rigida in una composizione flessibile.

## Quando usarlo

- Quando si vuole evitare un legame permanente tra astrazione e implementazione
- Quando sia l'astrazione che l'implementazione devono essere estendibili tramite sottoclassi in modo indipendente
- Quando cambiamenti nell'implementazione non devono impattare il client
- Quando si ha una proliferazione di classi dovuta a una combinazione di astrazioni e implementazioni (es. astrazione * piattaforma * formato)
- Quando si vuole condividere un'implementazione tra più oggetti

## Quando NON usarlo

- Quando l'interfaccia e l'implementazione sono strettamente accoppiate e non cambieranno mai indipendentemente
- Quando il pattern introduce complessità ingiustificata per un dominio semplice
- Quando l'ereditarietà diretta è sufficiente e non ci sono molteplici dimensioni di variazione
- Quando le prestazioni sono critiche e l'indirezione aggiuntiva è inaccettabile
- Quando il sistema ha solo un'implementazione e non è prevista espansione

## Vantaggi

- Separa l'interfaccia dall'implementazione, migliorando la manutenibilità
- Permette di estendere astrazione e implementazione indipendentemente (OCP)
- Riduce la proliferazione di classi che si avrebbe con ereditarietà multipla
- Permette di cambiare implementazione a runtime
- Nasconde i dettagli implementativi dal client

## Svantaggi

- Aumenta la complessità introducendo un livello di indirezione
- Richiede una progettazione attenta per identificare le due dimensioni di variazione
- Può ridurre le prestazioni a causa della delega aggiuntiva
- Rende il design più astratto e potenzialmente più difficile da comprendere

## Regole

1. L'Astraction DEVE mantenere un riferimento all'Implementor
2. L'Astraction DEVE delegare tutte le operazioni dipendenti dall'implementazione all'Implementor
3. L'Implementor DEVE definire un'interfaccia per le operazioni primitive
4. ConcreteImplementor DEVE implementare l'interfaccia Implementor per una piattaforma specifica
5. RefinedAbstraction PUÒ estendere l'interfaccia dell'Astraction
6. Il client DEVE accoppiare un oggetto Abstraction con un oggetto Implementor

## Best Practices

- Identificare chiaramente le due dimensioni indipendenti (astrazione e implementazione)
- Mantenere l'interfaccia dell'Implementor minimale e focalizzata sulle operazioni primitive
- Preferire la composizione all'ereditarietà nelle scelte di design
- Considerare l'uso di Bridge quando si ha una matrice di classi (astrazione × piattaforma)
- Iniettare l'Implementor nell'Astraction tramite costruttore

## Errori comuni

- Creare un'interfaccia Implementor troppo simile all'Astraction (semplice copia di metodi)
- Identificare erroneamente le dimensioni di variazione, portando a un design instabile
- Non riconoscere quando si ha un problema di Bridge (es. quando si creano molte sottoclassi per combinare varianti)
- Rendere l'Implementor troppo granulare, causando troppe chiamate di delega
- Mischiare Bridge con Strategy (Bridge separa astrazione da implementazione; Strategy incapsula algoritmi)

## Esempi

### ✅ Buon esempio — Bridge per windowing system cross-piattaforma

```java
// Implementor — interfaccia per operazioni dipendenti dalla piattaforma
public interface WindowImp {
    void impDrawText(String text, int x, int y);
    void impDrawLine(int x1, int y1, int x2, int y2);
    void impDrawRectangle(int x, int y, int width, int height);
}

// ConcreteImplementor per X Window System
public class XWindowImp implements WindowImp {
    private String displayName;
    private long windowId;

    public XWindowImp(String displayName) {
        this.displayName = displayName;
        System.out.println("Inizializzato XWindow su display: " + displayName);
    }

    @Override
    public void impDrawText(String text, int x, int y) {
        // Chiamata al sistema X11
        System.out.println("X11: Disegno testo '" + text + "' in (" + x + ", " + y + ")");
    }

    @Override
    public void impDrawLine(int x1, int y1, int x2, int y2) {
        System.out.println("X11: Linea da (" + x1 + "," + y1 + ") a (" + x2 + "," + y2 + ")");
    }

    @Override
    public void impDrawRectangle(int x, int y, int width, int height) {
        System.out.println("X11: Rettangolo in (" + x + "," + y + ") " + width + "x" + height);
    }
}

// ConcreteImplementor per Presentation Manager (PM)
public class PMWindowImp implements WindowImp {
    private long hps;
    private long hwnd;

    public PMWindowImp(long hwnd) {
        this.hwnd = hwnd;
        System.out.println("Inizializzato PMWindow con handle: " + hwnd);
    }

    @Override
    public void impDrawText(String text, int x, int y) {
        // Chiamata al sistema Presentation Manager
        System.out.println("PM: Testo '" + text + "' in (" + x + ", " + y + ")");
    }

    @Override
    public void impDrawLine(int x1, int y1, int x2, int y2) {
        System.out.println("PM: Linea da (" + x1 + "," + y1 + ") a (" + x2 + "," + y2 + ")");
    }

    @Override
    public void impDrawRectangle(int x, int y, int width, int height) {
        System.out.println("PM: Rettangolo in (" + x + "," + y + ") " + width + "x" + height);
    }
}

// ConcreteImplementor aggiuntivo — Swing (Java)
public class SwingWindowImp implements WindowImp {
    @Override
    public void impDrawText(String text, int x, int y) {
        System.out.println("Swing: Testo '" + text + "' in (" + x + ", " + y + ")");
    }

    @Override
    public void impDrawLine(int x1, int y1, int x2, int y2) {
        System.out.println("Swing: Linea da (" + x1 + "," + y1 + ") a (" + x2 + "," + y2 + ")");
    }

    @Override
    public void impDrawRectangle(int x, int y, int width, int height) {
        System.out.println("Swing: Rettangolo in (" + x + "," + y + ") " + width + "x" + height);
    }
}

// Abstraction
public abstract class Window {
    protected WindowImp imp;

    protected Window(WindowImp imp) {
        this.imp = imp;
    }

    public abstract void drawContents();
    public abstract void open();
    public abstract void close();
    public abstract void move(int x, int y);
}

// RefinedAbstraction
public class ApplicationWindow extends Window {
    private String title;
    private String content;
    private int x, y;

    public ApplicationWindow(String title, String content, WindowImp imp) {
        super(imp);
        this.title = title;
        this.content = content;
        this.x = 100;
        this.y = 100;
    }

    @Override
    public void drawContents() {
        System.out.println("=== " + title + " ===");
        imp.impDrawRectangle(x, y, 400, 300);
        imp.impDrawText(content, x + 10, y + 20);
    }

    @Override
    public void open() {
        System.out.println("Apertura finestra applicazione: " + title);
    }

    @Override
    public void close() {
        System.out.println("Chiusura finestra: " + title);
    }

    @Override
    public void move(int newX, int newY) {
        this.x = newX;
        this.y = newY;
        System.out.println("Finestra spostata in (" + x + ", " + y + ")");
    }
}

// Altra RefinedAbstraction
public class DialogWindow extends Window {
    private String message;

    public DialogWindow(String message, WindowImp imp) {
        super(imp);
        this.message = message;
    }

    @Override
    public void drawContents() {
        imp.impDrawRectangle(200, 200, 250, 100);
        imp.impDrawText(message, 210, 230);
    }

    @Override
    public void open() {
        System.out.println("Apertura dialogo");
    }

    @Override
    public void close() {
        System.out.println("Chiusura dialogo");
    }

    @Override
    public void move(int x, int y) {
        System.out.println("Dialogo spostato in (" + x + ", " + y + ")");
    }
}

// Client
public class Application {
    public static void main(String[] args) {
        // Sceglie l'implementazione in base alla piattaforma
        WindowImp imp;
        String os = System.getProperty("os.name").toLowerCase();

        if (os.contains("win")) {
            imp = new PMWindowImp(12345L);
        } else if (os.contains("nix") || os.contains("nux") || os.contains("mac")) {
            imp = new XWindowImp(":0.0");
        } else {
            imp = new SwingWindowImp();
        }

        // Crea finestre usando l'implementazione scelta
        Window mainWindow = new ApplicationWindow("Editor", "Benvenuto!", imp);
        mainWindow.open();
        mainWindow.drawContents();

        Window dialog = new DialogWindow("Salvare le modifiche?", imp);
        dialog.open();
        dialog.drawContents();
    }
}
```

Questo è un buon esempio perché `Window` (astrazione) e `WindowImp` (implementazione) possono variare indipendentemente. Aggiungere una nuova piattaforma (es. Wayland) richiede solo un nuovo `WindowImp`. Aggiungere un nuovo tipo di finestra (es. `ToolWindow`) richiede solo una nuova sottoclasse di `Window`. Senza Bridge, avremmo bisogno di N×M classi (N tipi di finestra × M piattaforme).

### ❌ Cattivo esempio — Proliferazione di classi senza Bridge

```java
// Senza Bridge: ogni combinazione di astrazione × piattaforma è una classe separata

// Versioni per X11
public class X11ApplicationWindow {
    public void drawText(String text, int x, int y) {
        System.out.println("X11: Testo '" + text + "' in (" + x + ", " + y + ")");
    }
    public void drawRectangle(int x, int y, int w, int h) {
        System.out.println("X11: Rettangolo in (" + x + "," + y + ") " + w + "x" + h);
    }
}

public class X11DialogWindow {
    public void drawText(String text, int x, int y) {
        System.out.println("X11: Testo '" + text + "' in (" + x + ", " + y + ")");
    }
    public void drawRectangle(int x, int y, int w, int h) {
        System.out.println("X11: Rettangolo in (" + x + "," + y + ") " + w + "x" + h);
    }
}

// Versioni per PM
public class PMApplicationWindow {
    public void drawText(String text, int x, int y) {
        System.out.println("PM: Testo '" + text + "' in (" + x + ", " + y + ")");
    }
    public void drawRectangle(int x, int y, int w, int h) {
        System.out.println("PM: Rettangolo in (" + x + "," + y + ") " + w + "x" + h);
    }
}

public class PMDialogWindow {
    public void drawText(String text, int x, int y) {
        System.out.println("PM: Testo '" + text + "' in (" + x + ", " + y + ")");
    }
    public void drawRectangle(int x, int y, int w, int h) {
        System.out.println("PM: Rettangolo in (" + x + "," + y + ") " + w + "x" + h);
    }
}

// Proliferazione esplosiva: N tipi × M piattaforme classi!
// Per 3 tipi di finestra e 3 piattaforme = 9 classi!
// Con Bridge: N + M = 3 + 3 = 6 classi + interfaccia
```

Questo è un cattivo esempio perché ogni combinazione di tipo di finestra e piattaforma è una classe separata, creando una proliferazione esponenziale di classi. Il codice di disegno per una piattaforma è duplicato in ogni classe di finestra. Aggiungere una nuova piattaforma o un nuovo tipo di finestra richiede di creare M×N nuove classi. Bridge risolve questo separando le due dimensioni.

## Checklist

- [ ] Astrazione e implementazione possono variare indipendentemente?
- [ ] L'Astraction delega le operazioni primitive all'Implementor?
- [ ] L'interfaccia dell'Implementor è minimale e stabile?
- [ ] La proliferazione di classi è stata ridotta rispetto all'ereditarietà diretta?
- [ ] È possibile cambiare implementazione a runtime?
- [ ] L'Implementor può essere condiviso tra più astrazioni?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | bridge separa le responsabilità in classi distinte con interfacce chiare |
| [[open-closed-principle|Open Closed Principle]] | IMPLEMENTS | bridge permette di aggiungere comportamenti senza modificare il codice cliente |
| [[adapter-pattern|Adapter Pattern]] | RELATED_TO | Adapter e Bridge sono entrambi pattern strutturali che disaccoppiano interfacce |
| [Strategy](strategy.md) | confronto | Bridge separa astrazione da implementazione; Strategy incapsula algoritmi intercambiabili |
| [Adapter](adapter-pattern.md) | confronto | Adapter fa funzionare classi incompatibili; Bridge separa astrazione e implementazione |
| [Abstract Factory](abstract-factory.md) | utilizzato con | Abstract Factory può creare e configurare un Bridge specifico per una piattaforma |
| [Favor Composition](gof-principles.md) | fondamento | Bridge è un'applicazione diretta del principio "favor object composition over class inheritance" |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | Structural Patterns | p. 151 | Bridge — Intent, Applicability, Structure, Participants, Collaborations |
| Design Patterns (GoF) | Structural Patterns | p. 160 | Bridge — Sample Code: Window/WindowImp, Known Uses, Related Patterns |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
