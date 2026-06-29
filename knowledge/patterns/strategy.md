# Strategy

> **Categoria**: pattern
> **Priorita**: HIGH
> **ID Grafo**: `strategy`

---

## Descrizione

Strategy e un pattern comportamentale che definisce una famiglia di algoritmi, incapsula ciascuno di essi e li rende intercambiabili. Il pattern permette di variare l'algoritmo indipendentemente dal client che lo utilizza. Strategy definisce un'interfaccia comune, ConcreteStrategy implementa un algoritmo specifico, e il Context mantiene un riferimento alla Strategy corrente e vi delega l'esecuzione.

## Quando usarlo

- Quando si hanno molte classi correlate che differiscono solo per il comportamento (algoritmo)
- Quando si hanno molte varianti di un algoritmo (es. diversi algoritmi di compressione, crittografia, sorting)
- Quando si vuole evitare lunghe catene di condizionali per selezionare il comportamento appropriato
- Quando un algoritmo usa dati che il client non dovrebbe conoscere
- Quando una classe definisce molti comportamenti che appaiono come statement condizionali nei suoi metodi

## Quando NON usarlo

- Quando ci sono solo poche varianti semplici di un algoritmo e non si prevede che aumentino
- Quando i client devono conoscere e scegliere tra le strategie, aumentando l'esposizione dell'implementazione
- Quando il contesto crea e configura frequentemente nuove strategie, causando overhead di creazione
- Quando l'algoritmo e semplice e non cambia, e un metodo diretto e piu chiaro di una classe Strategy
- Quando il numero di strategie e molto grande e la maggior parte non viene mai usata

## Vantaggi

- Permette di variare l'algoritmo a runtime sostituendo la Strategy
- Isola i dettagli implementativi dell'algoritmo dal codice client (Context)
- Elimina i condizionali complessi per la scelta dell'algoritmo
- Segue l'Open-Closed Principle: nuove strategie possono essere aggiunte senza modificare il Context
- Permette il testing indipendente di ogni strategia
- Favorisce la composizione rispetto all'ereditarieta (come alternativa a Template Method)

## Svantaggi

- Aumenta il numero di classi nel sistema (una classe per ogni strategia)
- I client devono essere a conoscenza delle diverse strategie per scegliere quella appropriata
- C'e un overhead di comunicazione tra Context e Strategy (chiamata di metodo invece che inline)
- Le strategie spesso condividono dati tra loro, richiedendo parametri aggiuntivi nel Context
- Se le strategie sono poche e semplici, il pattern puo essere eccessivo

## Regole

1. L'interfaccia Strategy deve dichiarare un metodo comune per tutti gli algoritmi supportati
2. Il Context deve mantenere un riferimento alla Strategy e delegare l'esecuzione a essa
3. La Strategy deve essere intercambiabile a runtime senza modificare il Context
4. Ogni ConcreteStrategy deve implementare l'algoritmo in modo indipendente e completo

## Best Practices

- Preferire Strategy a Template Method quando l'algoritmo puo variare completamente e non solo in passaggi specifici
- Considerare l'uso di Factory Method o Simple Factory per creare la Strategy appropriata
- Utilizzare Strategy con il pattern Flyweight se le strategie non hanno stato (possono essere condivise)
- Documentare chiaramente il contratto e i pre-requisiti di ogni strategia
- Per Java, considerare l'uso di lambda expressions o method references per strategie semplici e funzionali
- Valutare se i parametri di configurazione appartengono alla Strategy o al Context

## Errori comuni

- Creare strategie troppo grandi che violano il Single Responsibility Principle
- Passare troppi parametri dal Context alla Strategy, indicando una cattiva separazione delle responsabilita
- Non rendere le strategie intercambiabili a runtime (mancanza di setter per la Strategy nel Context)
- Duplicare logica comune tra strategie invece di creare una classe base astratta
- Usare Strategy quando basterebbe un semplice metodo con parametro enum (per varianti semplici)

## Esempi

### Buon esempio

```java
// Interfaccia Strategy
public interface Compositor {
    String compose(String text, int lineWidth);
    String getName();
}

// ConcreteStrategy: SimpleCompositor
public class SimpleCompositor implements Compositor {
    @Override
    public String compose(String text, int lineWidth) {
        StringBuilder result = new StringBuilder();
        String[] words = text.split(" ");
        int currentLineWidth = 0;

        for (String word : words) {
            if (currentLineWidth + word.length() + 1 > lineWidth) {
                result.append("\n");
                currentLineWidth = 0;
            }
            if (currentLineWidth > 0) {
                result.append(" ");
                currentLineWidth++;
            }
            result.append(word);
            currentLineWidth += word.length();
        }
        return result.toString();
    }

    @Override
    public String getName() {
        return "Simple (greedy)";
    }
}

// ConcreteStrategy: TexCompositor
public class TexCompositor implements Compositor {
    @Override
    public String compose(String text, int lineWidth) {
        StringBuilder result = new StringBuilder();
        String[] paragraphs = text.split("\n");

        for (String paragraph : paragraphs) {
            String[] words = paragraph.split(" ");
            List<String> lineWords = new ArrayList<>();
            int currentLength = 0;

            for (String word : words) {
                if (currentLength + word.length() + lineWords.size() > lineWidth) {
                    result.append(justifyLine(lineWords, lineWidth, currentLength)).append("\n");
                    lineWords.clear();
                    currentLength = 0;
                }
                lineWords.add(word);
                currentLength += word.length();
            }
            if (!lineWords.isEmpty()) {
                result.append(String.join(" ", lineWords)).append("\n");
            }
        }
        return result.toString();
    }

    private String justifyLine(List<String> words, int lineWidth, int wordsLength) {
        if (words.size() == 1) return words.get(0);
        int spacesNeeded = lineWidth - wordsLength;
        int gaps = words.size() - 1;
        int extraSpaces = spacesNeeded;

        StringBuilder line = new StringBuilder();
        for (int i = 0; i < words.size(); i++) {
            line.append(words.get(i));
            if (i < words.size() - 1) {
                int spaces = 1 + extraSpaces / gaps;
                if (i < extraSpaces % gaps) spaces++;
                for (int s = 0; s < spaces; s++) line.append(" ");
            }
        }
        return line.toString();
    }

    @Override
    public String getName() {
        return "TeX (justified)";
    }
}

// ConcreteStrategy: ArrayCompositor
public class ArrayCompositor implements Compositor {
    private int columns;

    public ArrayCompositor(int columns) {
        this.columns = columns;
    }

    @Override
    public String compose(String text, int lineWidth) {
        StringBuilder result = new StringBuilder();
        String[] words = text.split(" ");
        int col = 0;

        for (String word : words) {
            if (col >= columns) {
                result.append("\n");
                col = 0;
            }
            if (col > 0) {
                result.append(" | ");
            }
            result.append(String.format("%-" + (lineWidth / columns) + "s", word));
            col++;
        }
        return result.toString();
    }

    @Override
    public String getName() {
        return "Array (" + columns + " columns)";
    }
}

// Context
public class Composition {
    private Compositor compositor;
    private String text;
    private int lineWidth;

    public Composition(Compositor compositor, int lineWidth) {
        this.compositor = compositor;
        this.lineWidth = lineWidth;
        this.text = "";
    }

    public void setText(String text) { this.text = text; }
    public void setCompositor(Compositor compositor) { this.compositor = compositor; }
    public void setLineWidth(int lineWidth) { this.lineWidth = lineWidth; }

    public String render() {
        System.out.println("\n--- Using " + compositor.getName() + " (width=" + lineWidth + ") ---");
        return compositor.compose(text, lineWidth);
    }
}

// Utilizzo
public class StrategyDemo {
    public static void main(String[] args) {
        String text = "Design Patterns are reusable solutions to common problems in software design.";

        Composition composition = new Composition(new SimpleCompositor(), 30);
        composition.setText(text);
        System.out.println(composition.render());

        composition.setCompositor(new TexCompositor());
        System.out.println(composition.render());

        composition.setCompositor(new ArrayCompositor(3));
        System.out.println(composition.render());
    }
}
```

Buon esempio: Ogni algoritmo di composizione e separato in una classe Strategy. Il Context (Composition) mantiene un riferimento alla Strategy corrente e puo cambiarla a runtime. Nuove strategie possono essere aggiunte senza modificare il Context. La scelta dell'algoritmo e determinata dal client.

### Cattivo esempio

```java
// Cattivo esempio: algoritmo monolitico con selezione inline
public class BadComposition {
    private static final int MODE_SIMPLE = 0;
    private static final int MODE_TEX = 1;
    private static final int MODE_ARRAY = 2;

    private int mode;
    private int columns;
    private int lineWidth;

    public BadComposition(int mode, int lineWidth) {
        this.mode = mode;
        this.lineWidth = lineWidth;
    }

    public String render(String text) {
        if (mode == MODE_SIMPLE) {
            StringBuilder result = new StringBuilder();
            String[] words = text.split(" ");
            int current = 0;
            for (String w : words) {
                if (current + w.length() + 1 > lineWidth) {
                    result.append("\n");
                    current = 0;
                }
                if (current > 0) { result.append(" "); current++; }
                result.append(w);
                current += w.length();
            }
            return result.toString();
        } else if (mode == MODE_TEX) {
            return texRender(text);
        } else if (mode == MODE_ARRAY) {
            StringBuilder result = new StringBuilder();
            String[] words = text.split(" ");
            int col = 0;
            for (String w : words) {
                if (col >= columns) { result.append("\n"); col = 0; }
                if (col > 0) result.append(" | ");
                result.append(w);
                col++;
            }
            return result.toString();
        }
        return text;
    }

    private String texRender(String text) { return text; }
}
```

Cattivo esempio: Tutti gli algoritmi sono condensati in un'unica classe con condizionali if/else. Aggiungere un nuovo algoritmo richiede la modifica della classe esistente (violazione di Open-Closed). Il codice e lungo, difficile da leggere, testare e manutenere. La classe ha troppe responsabilita.

## Checklist

- [ ] L'interfaccia Strategy dichiara un metodo comune per tutti gli algoritmi
- [ ] Ogni ConcreteStrategy implementa un algoritmo specifico in una classe separata
- [ ] Il Context mantiene un riferimento alla Strategy e vi delega l'esecuzione
- [ ] La Strategy puo essere cambiata a runtime (setter o costruttore)
- [ ] Non ci sono condizionali nel Context per selezionare il comportamento
- [ ] Nuove strategie possono essere aggiunte senza modificare il Context
- [ ] Le strategie possono essere testate indipendentemente dal Context
- [ ] La comunicazione Context-Strategy e minimale (parametri essenziali)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[switch-polymorphism|Switch Statements / Polymorphism]] | IMPLEMENTS | strategy sostituisce logiche condizionali con polimorfismo |
| [[state|State]] | ALTERNATIVE_TO | Strategy cambia algoritmo dall'esterno, State cambia comportamento in base allo stato interno |
| [[template-method|Template Method]] | ALTERNATIVE_TO | Template Method usa ereditarietà, Strategy usa composizione per variare il comportamento |
| [State](state.md) | simile | State e simile ma gli stati conoscono le transizioni, mentre le strategie no |
| [Template Method](template-method.md) | alternativa | Template Method usa ereditarieta, Strategy usa composizione |
| [Flyweight](../structural/flyweight.md) | si combina | Le strategie senza stato possono essere condivise come Flyweight |
| [Abstract Factory](../creational/abstract-factory.md) | si combina | Abstract Factory puo creare famiglie di strategie correlate |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | 5.9 | 315-323 | Pattern description, structure, and consequences |
| Design Patterns (GoF) | 5.9 | 321-323 | Sample code: Compositor, Composition |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
