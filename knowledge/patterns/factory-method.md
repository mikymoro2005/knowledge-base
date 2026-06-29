# Factory Method

> **Categoria**: pattern
> **Priorità**: HIGH
> **ID Grafo**: `pattern-factory-method`

---

## Descrizione

Il Factory Method definisce un'interfaccia per creare un oggetto, ma lascia che siano le sottoclassi a decidere quale classe istanziare. Una classe Creator dichiara un metodo `factoryMethod()` astratto, e le ConcreteCreator lo sovrascrivono per restituire un ConcreteProduct specifico. Questo pattern permette a una classe di delegare la responsabilità di creazione alle sue sottoclassi, invertendo il controllo sulla creazione degli oggetti.

## Quando usarlo

- Quando una classe non può anticipare la classe degli oggetti che deve creare
- Quando una classe vuole che le sue sottoclassi specifichino gli oggetti da creare
- Quando si vuole localizzare la logica di creazione in un punto centralizzato
- Quando la creazione dell'oggetto coinvolge logica che può variare tra sottoclassi
- Quando un framework deve fornire un template method che le applicazioni estendono per creare oggetti specifici

## Quando NON usarlo

- Quando la creazione dell'oggetto è banale e non richiede ereditarietà
- Quando si può usare un semplice costruttore o una factory statica
- Quando il numero di ConcreteProduct è fisso e piccolo (Abstract Factory è più appropriata)
- Quando il pattern introduce una gerarchia di classi eccessiva per il problema
- Quando si preferisce la composizione all'ereditarietà (considerare l'uso di Strategy o Dependency Injection)

## Vantaggi

- Elimina la necessità di legare classi specifiche dell'applicazione al codice del client
- Permette alle sottoclassi di decidere quale oggetto creare
- Supporta il principio OCP: nuovi tipi di prodotto possono essere aggiunti senza modificare il client
- Favorisce il riutilizzo del codice template nell'Creator
- Collega gerarchie parallele di classi (Creator e Product crescono insieme)

## Svantaggi

- Richiede l'ereditarietà, che può essere un accoppiamento più forte della composizione
- Può portare a una proliferazione di sottoclassi (Creator e Product)
- Se mal implementato, può violare il principio di Liskov
- Può essere meno flessibile rispetto all'uso diretto di una factory class separata

## Regole

1. Il Creator DEVE dichiarare un metodo factory astratto che restituisce un Product
2. Il ConcreteCreator DEVE sovrascrivere il factory method per restituire un ConcreteProduct
3. Il Creator PUÒ fornire un'implementazione di default del factory method
4. Il client DEVE usare solo l'interfaccia Product, non le classi concrete
5. Il codice del Creator DEVE usare il factory method per creare oggetti, non i costruttori diretti

## Best Practices

- Dichiarare il factory method come `protected` se usato solo dalle sottoclassi
- Parametrizzare il factory method quando necessario per creare varianti del prodotto
- Preferire nomi descrittivi come `createDocument()` piuttosto che `make()`
- Documentare i contratti del factory method (pre-condizioni, post-condizioni, eccezioni)
- Considerare l'uso di generics per garantire type safety

## Errori comuni

- Creare oggetti direttamente nel Creator invece di usare il factory method
- Non dichiarare il factory method come astratto quando non c'è implementazione di default
- Mischiare logica di business con logica di creazione nel factory method
- Non sfruttare il template method nel Creator per strutturare il processo
- Creare una gerarchia di Creator parallela a quella di Product senza una chiara necessità

## Esempi

### ✅ Buon esempio — Factory Method per documenti in un'applicazione

```java
// Product astratto
public abstract class Document {
    private String title;
    private String content;

    public Document(String title) {
        this.title = title;
        this.content = "";
    }

    public abstract void open();
    public abstract void save(String path);
    public abstract void close();

    public String getTitle() { return title; }
    public String getContent() { return content; }
    public void setContent(String content) { this.content = content; }
}

// Product concreti
public class TextDocument extends Document {
    public TextDocument(String title) {
        super(title);
    }

    @Override
    public void open() {
        System.out.println("Aprendo documento di testo: " + getTitle() + ".txt");
    }

    @Override
    public void save(String path) {
        System.out.println("Salvando testo in: " + path + "/" + getTitle() + ".txt");
    }

    @Override
    public void close() {
        System.out.println("Chiudendo documento di testo");
    }
}

public class SpreadsheetDocument extends Document {
    public SpreadsheetDocument(String title) {
        super(title);
    }

    @Override
    public void open() {
        System.out.println("Aprendo foglio di calcolo: " + getTitle() + ".xlsx");
    }

    @Override
    public void save(String path) {
        System.out.println("Salvando foglio in: " + path + "/" + getTitle() + ".xlsx");
    }

    @Override
    public void close() {
        System.out.println("Chiudendo foglio di calcolo");
    }
}

public class DrawingDocument extends Document {
    public DrawingDocument(String title) {
        super(title);
    }

    @Override
    public void open() {
        System.out.println("Aprendo disegno: " + getTitle() + ".draw");
    }

    @Override
    public void save(String path) {
        System.out.println("Salvando disegno in: " + path + "/" + getTitle() + ".draw");
    }

    @Override
    public void close() {
        System.out.println("Chiudendo disegno");
    }
}

// Creator astratto con factory method
public abstract class Application {
    private List<Document> documents = new ArrayList<>();

    // Factory Method — le sottoclassi decidono quale Document creare
    public abstract Document createDocument(String title);

    // Template method che usa il factory method
    public Document newDocument(String title) {
        Document doc = createDocument(title);
        doc.open();
        documents.add(doc);
        System.out.println("Documento creato: " + title);
        return doc;
    }

    public void openDocument(String title) {
        Document doc = createDocument(title);
        doc.open();
        documents.add(doc);
    }

    public void saveAll() {
        for (Document doc : documents) {
            doc.save("/docs");
        }
    }
}

// ConcreteCreator
public class TextApplication extends Application {
    @Override
    public Document createDocument(String title) {
        return new TextDocument(title);
    }
}

public class SpreadsheetApplication extends Application {
    @Override
    public Document createDocument(String title) {
        return new SpreadsheetDocument(title);
    }
}

// Utilizzo
public class Main {
    public static void main(String[] args) {
        Application app = new TextApplication();

        // Il client non sa quale Document viene creato
        Document doc1 = app.newDocument("Relazione");
        doc1.setContent("Contenuto della relazione...");
        doc1.save("/docs");
        doc1.close();

        // Cambiando applicazione, cambia il tipo di documento
        Application spreadsheetApp = new SpreadsheetApplication();
        Document doc2 = spreadsheetApp.newDocument("Budget 2024");
        doc2.setContent("Dati finanziari...");
        doc2.save("/docs");
        doc2.close();
    }
}
```

Questo è un buon esempio perché `Application` definisce il processo di creazione e gestione dei documenti (template method) senza sapere quale concreto `Document` verrà creato. Ogni sottoclasse di `Application` decide quale `Document` istanziare tramite il factory method. Il client lavora sempre con l'interfaccia astratta `Document`.

### ❌ Cattivo esempio — Logica di creazione dispersa con if-else

```java
// Creator che conosce tutte le classi concrete — viola OCP
public class Application {
    private List<Document> documents = new ArrayList<>();

    // Metodo che decide quale tipo di documento creare
    public Document createDocument(String type, String title) {
        // Ogni nuovo tipo richiede una modifica qui — viola OCP
        if (type.equals("text")) {
            return new TextDocument(title);
        } else if (type.equals("spreadsheet")) {
            return new SpreadsheetDocument(title);
        } else if (type.equals("drawing")) {
            return new DrawingDocument(title);
        } else if (type.equals("presentation")) {
            return new PresentationDocument(title);
        } else {
            throw new IllegalArgumentException("Tipo sconosciuto: " + type);
        }
    }

    // Nessun template method — logica di creazione duplicata
    public Document newDocument(String type, String title) {
        Document doc = createDocument(type, title);
        doc.open();
        documents.add(doc);
        return doc;
    }
}

// Un'altra classe che duplica la logica di creazione
public class DocumentImporter {
    public Document importDocument(String type, String title, String path) {
        // DUPLICAZIONE: stessa logica if-else
        Document doc;
        if (type.equals("text")) {
            doc = new TextDocument(title);
        } else if (type.equals("spreadsheet")) {
            doc = new SpreadsheetDocument(title);
        } else {
            throw new IllegalArgumentException("Tipo sconosciuto: " + type);
        }
        doc.open();
        // ... logica di import
        return doc;
    }
}
```

Questo è un cattivo esempio perché la logica di creazione è centralizzata in un unico metodo con catene if-else, e potenzialmente duplicata in altre parti del sistema. Ogni nuovo tipo di documento richiede la modifica del metodo `createDocument`, violando OCP. L'uso del Factory Method permetterebbe l'estensione senza modifiche.

## Checklist

- [ ] Il Creator dichiara un factory method astratto per creare i Product?
- [ ] I ConcreteCreator sovrascrivono il factory method per restituire il loro ConcreteProduct?
- [ ] Il codice del Creator usa il factory method invece dei costruttori diretti?
- [ ] Il client usa solo l'interfaccia Product, non le classi concrete?
- [ ] Nuovi tipi di prodotto possono essere aggiunti senza modificare il Creator esistente?
- [ ] Esiste un template method nel Creator che struttura il processo di creazione?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[dependency-inversion-principle|Dependency Inversion Principle]] | IMPLEMENTS | factory-method incapsula la creazione di oggetti, invertendo la dipendenza verso le astrazioni |
| [[open-closed-principle|Open Closed Principle]] | IMPLEMENTS | factory-method permette di estendere il sistema con nuovi prodotti senza modificare il codice esistente |
| [[abstract-factory|Abstract Factory]] | RELATED_TO | Abstract Factory usa spesso Factory Method per creare i prodotti |
| [[factory-pattern|Factory Pattern]] | RELATED_TO | Factory Method è una specializzazione del Factory Pattern |
| [Abstract Factory](abstract-factory.md) | confronto | Factory Method è un singolo metodo; Abstract Factory è una famiglia di factory method |
| [Builder](builder.md) | complementare | Builder usa spesso Factory Method per i singoli buildPart |
| [Template Method](template-method.md) | combinato | Factory Method è spesso chiamato all'interno di un Template Method |
| [Program to an Interface](gof-principles.md) | fondamento | Factory Method applica il principio program-to-interface |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | Creational Patterns | p. 107 | Factory Method — Intent, Applicability, Structure, Participants, Collaborations |
| Design Patterns (GoF) | Creational Patterns | p. 114 | Factory Method — Sample Code, Known Uses, Related Patterns |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
