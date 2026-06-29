# Builder

> **Categoria**: pattern
> **Priorità**: HIGH
> **ID Grafo**: `pattern-builder`

---

## Descrizione

Il Builder separa la costruzione di un oggetto complesso dalla sua rappresentazione, permettendo che lo stesso processo di costruzione crei rappresentazioni diverse. Un Director controlla il processo di costruzione chiamando i metodi `buildPart()` di un Builder astratto. I ConcreteBuilder implementano le operazioni di assemblaggio per parti specifiche. Il prodotto finale viene recuperato con `getResult()`.

## Quando usarlo

- Quando l'algoritmo per creare un oggetto complesso deve essere indipendente dalle parti che lo compongono e da come sono assemblate
- Quando il processo di costruzione deve permettere rappresentazioni diverse dell'oggetto costruito
- Quando un oggetto richiede una costruzione passo-passo con molte varianti possibili
- Quando si vuole evitare un costruttore con troppi parametri (telescoping constructor anti-pattern)
- Quando la costruzione di un oggetto coinvolge passaggi che possono variare in ordine o combinazione

## Quando NON usarlo

- Quando l'oggetto da costruire è semplice e ha pochi parametri (una semplice factory method è sufficiente)
- Quando il prodotto finale non ha rappresentazioni multiple significative
- Quando il numero di parti e la loro combinazione è fisso e noto a priori
- Quando il costo di introdurre un Director e Builder astratto supera i benefici della flessibilità
- Quando si può usare un semplice costruttore con parametri opzionali (es. con Java Records o Lombok @Builder)

## Vantaggi

- Permette di variare la rappresentazione interna del prodotto
- Isola il codice per la costruzione e rappresentazione
- Dà un controllo più fine sul processo di costruzione rispetto ad altri pattern creazionali
- Evita telescoping constructor, rendendo il codice più leggibile
- Supporta il principio SRP separando la logica di costruzione dalla logica di business

## Svantaggi

- Aumenta la complessità del codice con classi aggiuntive (Builder, Director)
- Richiede che il Builder sia sufficientemente flessibile per supportare tutte le rappresentazioni future
- Il Director può diventare un punto di fragilità se l'interfaccia del Builder cambia
- Può introdurre duplicazione se diversi ConcreteBuilder condividono molta logica

## Regole

1. Il Director DEVE chiamare i metodi del Builder in una sequenza definita per costruire il prodotto
2. Il Builder DEVE fornire un'interfaccia per costruire ogni parte del prodotto
3. Il ConcreteBuilder DEVE implementare l'interfaccia del Builder e tenere traccia del prodotto in costruzione
4. Il client DEVE scegliere il ConcreteBuilder appropriato e passarlo al Director
5. Il prodotto finale DEVE essere recuperato chiamando `getResult()` sul ConcreteBuilder

## Best Practices

- Definire l'interfaccia del Builder in modo che sia sufficientemente generica per diverse rappresentazioni
- Restituire `this` dai metodi buildPart per supportare il method chaining (fluent interface)
- Considerare l'uso di un Builder anche per ridurre il numero di parametri nei costruttori
- Utilizzare un Director quando la sequenza di costruzione è fissa e complessa
- Validare lo stato del prodotto solo al momento della chiamata a `build()` o `getResult()`

## Errori comuni

- Creare un Builder troppo specifico che non supporta nuove rappresentazioni
- Non separare chiaramente le responsabilità tra Director e Builder
- Dimenticare che il Builder mantiene lo stato del prodotto tra le chiamate successive
- Non resettare il Builder dopo aver recuperato il risultato
- Usare il pattern quando una semplice factory method sarebbe sufficiente

## Esempi

### ✅ Buon esempio — Builder per documenti RTF con diversi formati di output

```java
// Prodotto complesso
public class Document {
    private String header;
    private String body;
    private String footer;
    private boolean hasTableOfContents;
    private boolean hasPageNumbers;

    public void setHeader(String header) { this.header = header; }
    public void setBody(String body) { this.body = body; }
    public void setFooter(String footer) { this.footer = footer; }
    public void setHasTableOfContents(boolean hasToc) { this.hasTableOfContents = hasToc; }
    public void setHasPageNumbers(boolean hasPages) { this.hasPageNumbers = hasPages; }

    public String getHeader() { return header; }
    public String getBody() { return body; }
    public String getFooter() { return footer; }
    public boolean hasTableOfContents() { return hasTableOfContents; }
    public boolean hasPageNumbers() { return hasPageNumbers; }
}

// Builder astratto
public interface DocumentBuilder {
    void buildHeader(String title);
    void buildParagraph(String text);
    void buildTable(String[][] data);
    void buildFooter(String copyright);
    void setTableOfContents(boolean enable);
    void setPageNumbers(boolean enable);
    Document getResult();
}

// ConcreteBuilder per HTML
public class HtmlDocumentBuilder implements DocumentBuilder {
    private StringBuilder html = new StringBuilder();

    @Override
    public void buildHeader(String title) {
        html.append("<header><h1>").append(title).append("</h1></header>\n");
    }

    @Override
    public void buildParagraph(String text) {
        html.append("<p>").append(text).append("</p>\n");
    }

    @Override
    public void buildTable(String[][] data) {
        html.append("<table>\n");
        for (String[] row : data) {
            html.append("<tr>");
            for (String cell : row) {
                html.append("<td>").append(cell).append("</td>");
            }
            html.append("</tr>\n");
        }
        html.append("</table>\n");
    }

    @Override
    public void buildFooter(String copyright) {
        html.append("<footer>").append(copyright).append("</footer>\n");
    }

    @Override
    public void setTableOfContents(boolean enable) {
        if (enable) {
            html.append("<nav id=\"toc\"><!-- Table of Contents --></nav>\n");
        }
    }

    @Override
    public void setPageNumbers(boolean enable) {
        // No-op per HTML
    }

    @Override
    public Document getResult() {
        Document doc = new Document();
        doc.setBody(html.toString());
        return doc;
    }
}

// ConcreteBuilder per Plain Text
public class TextDocumentBuilder implements DocumentBuilder {
    private StringBuilder text = new StringBuilder();

    @Override
    public void buildHeader(String title) {
        text.append("=== ").append(title).append(" ===\n\n");
    }

    @Override
    public void buildParagraph(String textContent) {
        text.append(textContent).append("\n\n");
    }

    @Override
    public void buildTable(String[][] data) {
        for (String[] row : data) {
            text.append(String.join(" | ", row)).append("\n");
        }
        text.append("\n");
    }

    @Override
    public void buildFooter(String copyright) {
        text.append("---\n").append(copyright).append("\n");
    }

    @Override
    public void setTableOfContents(boolean enable) {
        if (enable) {
            text.append("[TOC - Table of Contents]\n\n");
        }
    }

    @Override
    public void setPageNumbers(boolean enable) {
        // Pagine non numerate in plain text
    }

    @Override
    public Document getResult() {
        Document doc = new Document();
        doc.setBody(text.toString());
        return doc;
    }
}

// Director che controlla il processo di costruzione
public class RTFReader {
    private final DocumentBuilder builder;

    public RTFReader(DocumentBuilder builder) {
        this.builder = builder;
    }

    public Document parse(String rtfContent) {
        builder.buildHeader("Documento Generato");
        builder.setTableOfContents(true);
        builder.setPageNumbers(true);

        // Simula parsing RTF
        builder.buildParagraph("Questo è il primo paragrafo del documento.");
        builder.buildParagraph("Questo è il secondo paragrafo con contenuto importante.");

        String[][] data = {
            {"Nome", "Età", "Città"},
            {"Mario", "30", "Roma"},
            {"Anna", "25", "Milano"}
        };
        builder.buildTable(data);

        builder.buildFooter("Copyright 2024 - Tutti i diritti riservati");

        return builder.getResult();
    }
}

// Utilizzo
public class DocumentConverter {
    public static void main(String[] args) {
        String rtfContent = "..."; // Contenuto RTF

        // Stesso processo di parsing, output diverso
        DocumentBuilder htmlBuilder = new HtmlDocumentBuilder();
        RTFReader htmlReader = new RTFReader(htmlBuilder);
        Document htmlDoc = htmlReader.parse(rtfContent);
        System.out.println("HTML:\n" + htmlDoc.getBody());

        DocumentBuilder textBuilder = new TextDocumentBuilder();
        RTFReader textReader = new RTFReader(textBuilder);
        Document textDoc = textReader.parse(rtfContent);
        System.out.println("TEXT:\n" + textDoc.getBody());
    }
}
```

Questo è un buon esempio perché il `RTFReader` (Director) controlla il processo di parsing senza conoscere il formato di output. I builder concreti (`HtmlDocumentBuilder`, `TextDocumentBuilder`) implementano solo come costruire il documento per il loro formato specifico. Aggiungere un nuovo formato (es. LaTeX, Markdown) richiede solo un nuovo ConcreteBuilder.

### ❌ Cattivo esempio — Costruttore telescopico senza Builder

```java
// Telescoping constructor anti-pattern
public class Pizza {
    private String size;
    private boolean cheese;
    private boolean pepperoni;
    private boolean mushrooms;
    private boolean olives;
    private boolean onions;
    private boolean extraCheese;
    private String crustType;
    private String sauceType;

    // Costruttore con 2 parametri
    public Pizza(String size, String crustType) {
        this(size, crustType, true, false, false, false, false, false, "tomato");
    }

    // Costruttore con 4 parametri
    public Pizza(String size, String crustType, boolean cheese, boolean pepperoni) {
        this(size, crustType, cheese, pepperoni, false, false, false, false, "tomato");
    }

    // Costruttore con 6 parametri
    public Pizza(String size, String crustType, boolean cheese, boolean pepperoni,
                 boolean mushrooms, boolean olives) {
        this(size, crustType, cheese, pepperoni, mushrooms, olives, false, false, "tomato");
    }

    // Costruttore con tutti i parametri
    public Pizza(String size, String crustType, boolean cheese, boolean pepperoni,
                 boolean mushrooms, boolean olives, boolean onions, boolean extraCheese,
                 String sauceType) {
        this.size = size;
        this.crustType = crustType;
        this.cheese = cheese;
        this.pepperoni = pepperoni;
        this.mushrooms = mushrooms;
        this.olives = olives;
        this.onions = onions;
        this.extraCheese = extraCheese;
        this.sauceType = sauceType;
    }
}

// Utilizzo illeggibile e soggetto a errori
Pizza pizza = new Pizza("large", "thin", true, true, true, false, true, true, "bbq");
// Quale parametro è mushrooms? Quale è olives? Difficile da capire!
```

Questo è un cattivo esempio perché il telescoping constructor rende il codice illeggibile, fragile e difficile da mantenere. L'ordine dei parametri è facile da confondere, e aggiungere un nuovo ingrediente richiede un nuovo overload del costruttore. Un Builder renderebbe la creazione chiara e flessibile.

## Checklist

- [ ] L'interfaccia del Builder definisce metodi per costruire ogni parte del prodotto?
- [ ] Il Director usa solo l'interfaccia del Builder, non le classi concrete?
- [ ] Ogni ConcreteBuilder implementa la costruzione per una specifica rappresentazione?
- [ ] Il prodotto finale è recuperabile con un metodo `getResult()`?
- [ ] Il Builder può essere riutilizzato per costruire più prodotti?
- [ ] La sequenza di costruzione nel Director è chiaramente definita?
- [ ] Il pattern è giustificato dalla complessità del prodotto?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[dependency-inversion-principle|Dependency Inversion Principle]] | IMPLEMENTS | builder incapsula la creazione di oggetti, invertendo la dipendenza verso le astrazioni |
| [[open-closed-principle|Open Closed Principle]] | IMPLEMENTS | builder permette di estendere il sistema con nuovi prodotti senza modificare il codice esistente |
| [[composite|Composite]] | RELATED_TO | Builder costruisce strutture complesse come Composite |
| [Abstract Factory](abstract-factory.md) | confronto | Builder costruisce passo-passo; Abstract Factory crea famiglie di oggetti |
| [Factory Method](factory-method.md) | complementare | I metodi buildPart possono usare Factory Method |
| [Composite](composite.md) | spesso combinato | Builder può costruire strutture Composite complesse |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | Creational Patterns | p. 97 | Builder — Intent, Applicability, Structure, Participants, Collaborations |
| Design Patterns (GoF) | Creational Patterns | p. 104 | Builder — Sample Code: RTFReader/TextConverter, Known Uses, Related Patterns |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
