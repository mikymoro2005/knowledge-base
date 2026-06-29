# Decorator

> **Categoria**: pattern
> **Priorità**: HIGH
> **ID Grafo**: `pattern-decorator`

---

## Descrizione

Il Decorator (also noto come Wrapper) permette di aggiungere responsabilità a un oggetto in modo dinamico, offrendo un'alternativa flessibile alla creazione di sottoclassi per estendere le funzionalità. Un Decorator implementa la stessa interfaccia del componente che decora e mantiene un riferimento all'oggetto decorato. Può aggiungere comportamento prima e/o dopo aver delegato la chiamata al componente wrappato. La natura ricorsiva del pattern permette di annidare più decoratori in qualsiasi combinazione.

## Quando usarlo

- Quando si vuole aggiungere responsabilità a oggetti individuali in modo dinamico e trasparente
- Quando l'estensione tramite subclassing è impraticabile (es. molte combinazioni possibili)
- Quando non è possibile estendere una classe tramite ereditarietà (classe final, closed)
- Quando le responsabilità possono essere aggiunte e rimosse a runtime
- Quando una funzionalità deve essere componibile in molte combinazioni diverse

## Quando NON usarlo

- Quando l'oggetto decorato è molto semplice e non giustifica l'indirezione
- Quando ci sono molti decoratori che si impilano, rendendo il debugging difficile
- Quando il tipo dell'oggetto originale è importante per il client (identity test)
- Quando i decoratori introducono dipendenze dall'ordine di annidamento
- Quando si può ottenere la stessa flessibilità con l'ereditarietà senza eccessiva proliferazione

## Vantaggi

- Più flessibile dell'ereditarietà statica: le responsabilità si aggiungono e rimuovono a runtime
- Evita la proliferazione di classi per ogni combinazione di funzionalità
- Permette combinazioni multiple di decoratori in modo flessibile
- Rispetta il SRP: ogni decoratore gestisce una singola responsabilità
- Trasparente al client: l'interfaccia del componente non cambia

## Svantaggi

- Può portare a molti piccoli oggetti simili (overhead di memoria)
- Il debugging delle catene di decoratori può essere complesso
- L'ordine dei decoratori può essere critico e difficile da controllare
- Può introdurre complessità quando i decoratori devono interagire tra loro
- I client possono essere confusi dall'identità degli oggetti decorati

## Regole

1. Il Decorator DEVE implementare la stessa interfaccia del componente che decora
2. Il Decorator DEVE mantenere un riferimento al componente decorato
3. Il Decorator DEVE delegare l'operazione principale al componente prima o dopo aver aggiunto il proprio comportamento
4. Il client DEVE interagire con la stessa interfaccia sia per componenti semplici che decorati
5. I decoratori DEVONO essere componibili in qualsiasi ordine e combinazione

## Best Practices

- Mantenere ogni decoratore focalizzato su una singola responsabilità
- Preferire classi astratte per i decoratori quando c'è logica comune di delegazione
- Documentare l'ordine in cui i decoratori devono essere applicati
- Considerare l'uso di factory o builder per costruire catene complesse di decoratori
- Evitare decoratori che dipendono da altri decoratori nella catena

## Errori comuni

- Creare decoratori che dipendono dall'ordine di applicazione causando comportamenti inaspettati
- Decorare un oggetto e poi dimenticare di usare l'oggetto decorato (usando l'originale)
- Non delegare correttamente la chiamata al componente wrappato (perdita di funzionalità)
- Usare Decorator quando l'ereditarietà sarebbe sufficiente
- Introdurre troppi livelli di annidamento che degradano le prestazioni

## Esempi

### ✅ Buon esempio — Decorator per una TextView con bordi e scroll

```java
// Component
public interface VisualComponent {
    void draw();
    void resize(int width, int height);
    Dimension getPreferredSize();
}

// ConcreteComponent — oggetto base
public class TextView implements VisualComponent {
    private String text;
    private int width;
    private int height;

    public TextView(String text) {
        this.text = text;
        this.width = 200;
        this.height = 100;
    }

    @Override
    public void draw() {
        System.out.println("TextView: \"" + text + "\" nell'area ("
            + width + "x" + height + ")");
    }

    @Override
    public void resize(int width, int height) {
        this.width = width;
        this.height = height;
    }

    @Override
    public Dimension getPreferredSize() {
        return new Dimension(width, height);
    }
}

// Decorator astratto
public abstract class Decorator implements VisualComponent {
    protected VisualComponent component;

    public Decorator(VisualComponent component) {
        this.component = component;
    }

    @Override
    public void draw() {
        component.draw();
    }

    @Override
    public void resize(int width, int height) {
        component.resize(width, height);
    }

    @Override
    public Dimension getPreferredSize() {
        return component.getPreferredSize();
    }
}

// ConcreteDecorator — ScrollDecorator
public class ScrollDecorator extends Decorator {
    private int scrollPosition = 0;

    public ScrollDecorator(VisualComponent component) {
        super(component);
    }

    @Override
    public void draw() {
        // Aggiunge comportamento PRIMA di delegare
        System.out.println("ScrollDecorator: scrollPosition=" + scrollPosition);
        System.out.println("ScrollDecorator: disegnando scrollbar...");
        // Delega
        super.draw();
    }

    public void scrollTo(int position) {
        this.scrollPosition = position;
        System.out.println("ScrollDecorator: scrollato a " + position);
    }
}

// ConcreteDecorator — BorderDecorator
public class BorderDecorator extends Decorator {
    private int borderWidth;
    private String borderColor = "black";

    public BorderDecorator(VisualComponent component, int borderWidth) {
        super(component);
        this.borderWidth = borderWidth;
    }

    @Override
    public void draw() {
        // Delega prima
        super.draw();
        // Aggiunge comportamento DOPO la delegazione
        drawBorder();
    }

    private void drawBorder() {
        System.out.println("BorderDecorator: bordo " + borderColor
            + " larghezza " + borderWidth + "px");
    }

    @Override
    public Dimension getPreferredSize() {
        // Aumenta la dimensione per includere il bordo
        Dimension baseSize = super.getPreferredSize();
        return new Dimension(
            baseSize.width + borderWidth * 2,
            baseSize.height + borderWidth * 2
        );
    }
}

// ConcreteDecorator — DropShadowDecorator
public class DropShadowDecorator extends Decorator {
    private int shadowOffset;

    public DropShadowDecorator(VisualComponent component, int shadowOffset) {
        super(component);
        this.shadowOffset = shadowOffset;
    }

    @Override
    public void draw() {
        System.out.println("DropShadowDecorator: ombra offset=" + shadowOffset);
        super.draw();
    }
}

// Utilizzo — client trasparente
public class Editor {
    public static void main(String[] args) {
        // Crea un componente base
        VisualComponent textView = new TextView("Hello, World!");

        // Decora con bordo — il client usa sempre VisualComponent
        VisualComponent bordered = new BorderDecorator(textView, 2);

        // Decora con bordo + scroll
        VisualComponent scrollable = new ScrollDecorator(bordered);

        // Ancora più decorazioni
        VisualComponent fullyDecorated = new DropShadowDecorator(
            new BorderDecorator(
                new ScrollDecorator(
                    new TextView("Documento importante")
                ),
                3
            ),
            5
        );

        // Il client chiama draw() senza sapere nulla dei decoratori
        System.out.println("=== Componente base ===");
        textView.draw();

        System.out.println("\n=== Con bordo ===");
        bordered.draw();

        System.out.println("\n=== Con bordo + scroll ===");
        scrollable.draw();

        System.out.println("\n=== Decorazione completa ===");
        fullyDecorated.draw();
    }
}
```

Questo è un buon esempio perché `ScrollDecorator`, `BorderDecorator` e `DropShadowDecorator` estendono il comportamento di `VisualComponent` senza modificarne l'interfaccia. Ogni decoratore ha una singola responsabilità e possono essere annidati in qualsiasi combinazione. Il client tratta tutti gli oggetti come `VisualComponent` senza conoscere la struttura dei decoratori.

### ❌ Cattivo esempio — Proliferazione di sottoclassi senza Decorator

```java
// Senza Decorator: ogni combinazione di funzionalità è una classe separata

// Componente base
public class TextView {
    private String text;

    public void draw() {
        System.out.println("TextView: " + text);
    }
}

// Ogni combinazione richiede una nuova classe!
public class BorderedTextView extends TextView {
    @Override
    public void draw() {
        super.draw();
        System.out.println("Bordo");
    }
}

public class ScrollableTextView extends TextView {
    @Override
    public void draw() {
        System.out.println("Scrollbar");
        super.draw();
    }
}

public class BorderedScrollableTextView extends TextView {
    @Override
    public void draw() {
        System.out.println("Scrollbar");
        super.draw();
        System.out.println("Bordo");
    }
}

public class ShadowBorderedTextView extends TextView { /* ... */ }
public class ShadowScrollableTextView extends TextView { /* ... */ }
public class ShadowBorderedScrollableTextView extends TextView { /* ... */ }

// Esplosione combinatoria!
// 3 decorazioni possibili → 2^3 = 8 classi!
// Con Decorator: 1 componente + 3 decoratori = 4 classi

// Cambiare l'ordine di applicazione richiede altre classi
public class BorderedScrollableReversedTextView extends TextView {
    @Override
    public void draw() {
        System.out.println("Bordo");
        super.draw();
        System.out.println("Scrollbar"); // Ordine diverso!
    }
}
```

Questo è un cattivo esempio perché l'uso esclusivo dell'ereditarietà per estendere le funzionalità porta a una proliferazione esponenziale di classi. Con N funzionalità opzionali, servono 2^N classi per coprire tutte le combinazioni. Inoltre, l'ordine di applicazione è fissato staticamente nella gerarchia di classi. Decorator risolve entrambi i problemi permettendo composizione dinamica.

## Checklist

- [ ] Il Decorator implementa la stessa interfaccia del componente che decora?
- [ ] Il Decorator mantiene un riferimento al componente wrappato?
- [ ] Il Decorator aggiunge comportamento prima e/o dopo aver delegato al componente?
- [ ] I decoratori possono essere annidati in qualsiasi combinazione?
- [ ] Il client usa la stessa interfaccia per componenti semplici e decorati?
- [ ] Ogni decoratore gestisce una singola responsabilità?
- [ ] La catena di decoratori risolve il problema senza creare troppi livelli di annidamento?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | decorator separa le responsabilità in classi distinte con interfacce chiare |
| [[open-closed-principle|Open Closed Principle]] | IMPLEMENTS | decorator permette di aggiungere comportamenti senza modificare il codice cliente |
| [[proxy|Proxy]] | RELATED_TO | Decorator e Proxy hanno struttura simile ma intenti diversi |
| [Composite](composite.md) | confronto | Decorator aggiunge responsabilità (involucro); Composite aggrega oggetti (contenitore) |
| [Adapter](adapter-pattern.md) | confronto | Decorator modifica l'interfaccia restando trasparente; Adapter cambia l'interfaccia |
| [Strategy](strategy.md) | confronto | Decorator cambia l'esterno; Strategy cambia l'interno |
| [Favor Composition](gof-principles.md) | fondamento | Decorator è un esempio classico di composizione flessibile vs ereditarietà rigida |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | Structural Patterns | p. 175 | Decorator — Intent, Applicability, Structure, Participants, Collaborations |
| Design Patterns (GoF) | Structural Patterns | p. 183 | Decorator — Sample Code: TextView/Decorator, Known Uses, Related Patterns |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
