---
---

# Standalone Classes

> **Categoria**: principle
> **Priorita**: HIGH
> **ID Grafo**: `principle/standalone-classes`

---

## Descrizione

Principio di design che mira a eliminare tutte le dipendenze non essenziali da una classe. Ogni dipendenza e' considerata sospetta fino a quando non viene dimostrata fondamentale per il concetto rappresentato. Una classe standalone e' indipendentemente comprensibile e testabile senza bisogno di conoscere altre parti del sistema. Rappresenta l'estremo del basso accoppiamento: una classe che puo' essere letta, capita e testata da sola. Un esempio classico e' `PigmentColor` nel dominio della vernice: e' comprensibile autonomamente senza dipendere da `Paint` o altri concetti.

## Quando usarlo

- Quando si modellano Value Object che rappresentano concetti atomici del dominio
- Per classi di utilita' che incapsulano logica di calcolo ben definita
- Quando si vuole massimizzare la testabilita' e la riusabilita' di una classe
- In contesti dove la semplicita' e la chiarezza sono prioritarie rispetto alla flessibilita'
- Per concetti di dominio che sono fondamentalmente indipendenti da altri concetti
- Quando si estrae logica da classi che hanno accumulato troppe dipendenze

## Quando NON usarlo

- In classi che rappresentano Entity con dipendenze intrinseche ad altre Entity o Repository
- In Application Service che orchestrano interazioni tra piu' componenti
- In classi infrastrutturali che interagiscono con database, rete o filesystem
- Quando l'eliminazione delle dipendenze porta a duplicazione di codice
- In contesti dove l'inversione delle dipendenze attraverso interfacce e' piu' appropriata

## Vantaggi

- Massima testabilita': nessun mock o setup complesso richiesto per i test
- Comprensione immediata: la classe puo' essere capita senza conoscere il resto del sistema
- Massima riusabilita': puo' essere spostata in qualsiasi contesto senza modifiche
- Refactoring sicuro: i cambiamenti alla classe non impattano altre parti del sistema
- Bassa complessita' cognitiva: lo sviluppatore deve caricare meno contesto mentale

## Svantaggi

- Non tutte le classi possono essere standalone per natura (Entity, Service)
- Puo' portare a duplicazione di concetti se si eliminano dipendenze condivise
- Richiede un'attenta analisi per distinguere dipendenze essenziali da quelle accidentali
- In sistemi complessi, troppe classi standalone possono rendere difficile vedere le relazioni

## Regole

1. Ogni dipendenza deve essere giustificata come fondamentale al concetto rappresentato
2. Una classe standalone non deve importare classi di infrastruttura, framework o persistenza
3. I parametri primitivi e i Value Object sono le uniche dipendenze accettabili senza giustificazione
4. Se una classe puo' essere spostata in un altro progetto senza modifiche, e' veramente standalone
5. Le dipendenze verso altre classi di dominio devono essere ridotte al minimo indispensabile

## Best Practices

- Preferire parametri primitivi e Value Object come parametri dei metodi
- Estrarre i concetti indipendenti in classi separate prima che accumulino dipendenze
- Utilizzare Dependency Injection solo dove necessario, non per default
- Verificare periodicamente se le dipendenze sono ancora giustificate
- Favorire la composizione su ereditarieta' per ridurre l'accoppiamento
- Utilizzare interfacce per astrarre le dipendenze inevitabili

## Errori comuni

- Introdurre dipendenze da framework (Spring, Hibernate) in classi di dominio per comodita'
- Accettare dipendenze "tanto le uso tutte" senza valutare se sono essenziali
- Rendere una classe standalone ma con metodi che richiedono contesto esterno non evidente
- Duplicare logica attraverso classi standalone invece di astrarre concetti condivisi
- Confondere dipendenze compile-time con dipendenze runtime

## Esempi

### Buon esempio

```java
// Classe completamente standalone: nessuna dipendenza esterna
// Rappresenta il concetto puro di "PigmentColor" indipendentemente da Paint
public final class PigmentColor {
    private final int red;
    private final int green;
    private final int blue;
    private final int alpha;

    public PigmentColor(int red, int green, int blue, int alpha) {
        this.red = validateComponent(red);
        this.green = validateComponent(green);
        this.blue = validateComponent(blue);
        this.alpha = validateComponent(alpha);
    }

    public PigmentColor(int red, int green, int blue) {
        this(red, green, blue, 255);
    }

    private int validateComponent(int value) {
        if (value < 0 || value > 255) {
            throw new IllegalArgumentException("Color component must be 0-255: " + value);
        }
        return value;
    }

    // Operazione chiusa: restituisce PigmentColor
    public PigmentColor mixWith(PigmentColor other) {
        return new PigmentColor(
            (this.red + other.red) / 2,
            (this.green + other.green) / 2,
            (this.blue + other.blue) / 2,
            (this.alpha + other.alpha) / 2
        );
    }

    public PigmentColor lighten(double factor) {
        int newRed = Math.min(255, (int) (this.red + (255 - this.red) * factor));
        int newGreen = Math.min(255, (int) (this.green + (255 - this.green) * factor));
        int newBlue = Math.min(255, (int) (this.blue + (255 - this.blue) * factor));
        return new PigmentColor(newRed, newGreen, newBlue, this.alpha);
    }

    // Testabile, comprensibile, riusabile in qualsiasi contesto
    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (!(o instanceof PigmentColor that)) return false;
        return red == that.red && green == that.green && blue == that.blue && alpha == that.alpha;
    }

    @Override
    public int hashCode() {
        return Objects.hash(red, green, blue, alpha);
    }
}

// Uso: PigmentColor e' comprensibile senza Paint
PigmentColor red = new PigmentColor(255, 0, 0);
PigmentColor blue = new PigmentColor(0, 0, 255);
PigmentColor purple = red.mixWith(blue); // (127, 0, 127) -- viola
```

Spiegazione: `PigmentColor` e' una classe standalone per eccellenza. Non dipende da `Paint`, `Canvas` o qualsiasi altro concetto. Accetta solo parametri primitivi e restituisce istanze di se stessa. Puo' essere testata, capita e riutilizzata in qualsiasi contesto senza bisogno di caricare altre classi del dominio.

### Cattivo esempio

```java
// Classe con dipendenze non essenziali
public class Color {
    private int red;
    private int green;
    private int blue;

    // Dipendenza non essenziale: Logger
    private static final Logger log = LoggerFactory.getLogger(Color.class);

    // Dipendenza non essenziale: dipende da Paint
    private Paint ownerPaint;

    public Color(int red, int green, int blue, Paint ownerPaint) {
        this.red = red;
        this.green = green;
        this.blue = blue;
        this.ownerPaint = ownerPaint;
        log.debug("Created color for paint: {}", ownerPaint.getName());
    }

    // Dipendenza non essenziale: dipende dal database
    public void saveToDatabase() {
        // ... logica di persistenza dentro la classe di dominio
    }

    // Dipendenza non essenziale: dipende da framework
    @Entity
    @Table(name = "colors")
    public Color mix(Color other) {
        return new Color(
            (this.red + other.red) / 2,
            (this.green + other.green) / 2,
            (this.blue + other.blue) / 2,
            this.ownerPaint  // perche' serve ownerPaint per mixare?
        );
    }
}
```

Spiegazione: `Color` ha dipendenze non essenziali: un Logger, una dipendenza da `Paint`, annotazioni di persistenza e metodi di salvataggio che mescolano preoccupazioni di dominio e infrastruttura. La classe non e' piu' testabile senza mock, non e' riusabile in altri contesti, e non puo' essere capita isolatamente.

## Checklist

- [ ] La classe non ha dipendenze non essenziali
- [ ] Ogni dipendenza e' giustificata come fondamentale al concetto
- [ ] Non ci sono dipendenze da framework, database, rete o I/O
- [ ] La classe puo' essere testata senza mock
- [ ] La classe puo' essere spostata in un altro progetto senza modifiche
- [ ] I parametri dei metodi sono primitivi o Value Object

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[closure-of-operations|Closure of Operations]] | complementare | Le classi standalone spesso espongono operazioni chiuse sul proprio tipo |
| [[side-effect-free-function|Side-Effect-Free Function]] | correlato | Le standalone classes facilitano funzioni pure senza dipendenze nascoste |
| [[conceptual-contours|Conceptual Contours]] | correlato | I contorni naturali producono classi con poche dipendenze esterne |
| [[intention-revealing-interface|Intention-Revealing Interface]] | correlato | Le standalone classes hanno interfacce auto-documentate per definizione |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans, 2003) | 10 | 261-263 | Sezione "Standalone Classes" - principio del Supple Design |
| Domain-Driven Design (Evans, 2003) | 10 | 262 | Esempio di PigmentColor come classe standalone indipendentemente comprensibile |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
