# Template Method

> **Categoria**: pattern
> **Priorita**: HIGH
> **ID Grafo**: `template-method`

---

## Descrizione

Template Method e un pattern comportamentale che definisce lo scheletro di un algoritmo in un metodo (template method), deferendo alcuni passaggi alle sottoclassi. Le sottoclassi possono ridefinire certi passaggi dell'algoritmo senza cambiarne la struttura. Il template method chiama operazioni primitive astratte (da implementare nelle sottoclassi) e operazioni concrete (gia implementate). Hook operations (opzioni con implementazione di default vuota) possono essere opzionalmente sovrascritte.

## Quando usarlo

- Quando si vuole implementare le parti invarianti di un algoritmo una sola volta, lasciando le parti variabili alle sottoclassi
- Quando si vuole evitare la duplicazione di codice tra classi correlate che condividono la stessa struttura algoritmica
- Quando si vuole controllare l'estensione delle sottoclassi (il template method definisce quali passaggi possono essere sovrascritti)
- Quando si hanno piu classi che differiscono solo per alcuni passaggi di un algoritmo comune

## Quando NON usarlo

- Quando l'algoritmo e completamente diverso per ogni variante (meglio Strategy pattern)
- Quando si possono usare lambda o funzioni di ordine superiore per parametrizzare il comportamento
- Quando l'ereditarieta introduce complessita inutile e si preferisce la composizione
- Quando il numero di passaggi variabili e molto alto, rendendo la classe base troppo complessa
- Quando le sottoclassi devono sovrascrivere quasi tutti i passaggi, indicando che la struttura e sbagliata

## Vantaggi

- Evita la duplicazione di codice spostando le parti comuni dell'algoritmo nella classe base
- Rende esplicita la struttura dell'algoritmo in un unico punto (il template method)
- Permette di controllare quali parti dell'algoritmo possono essere sovrascritte (metodi astratti vs hook)
- Facilita l'aggiunta di nuove varianti dell'algoritmo creando nuove sottoclassi
- Segue il principio Hollywood: "Non chiamarci, ti chiameremo noi" (la classe base controlla il flusso)

## Svantaggi

- Limita l'estensione all'ereditarieta: le sottoclassi devono estendere la classe base
- Puo violare il Liskov Substitution Principle se le sottoclassi sovrascrivono metodi in modo inappropriato
- Il numero di classi puo crescere molto se ci sono molte varianti dell'algoritmo
- La gerarchia di classi puo diventare rigida e difficile da modificare
- L'implementazione del template method nella classe base puo essere complessa da capire

## Regole

1. Il template method deve essere dichiarato final per evitare che le sottoclassi ne modifichino la struttura
2. I metodi astratti devono essere implementati obbligatoriamente nelle sottoclassi
3. Gli hook methods devono avere un'implementazione di default (vuota) che le sottoclassi possono opzionalmente sovrascrivere
4. Il template method deve chiamare le primitive operations senza conoscere la loro implementazione specifica
5. La classe base deve definire chiaramente quali metodi sono astratti, quali concreti e quali hook

## Best Practices

- Dichiarare il template method come final per preservare la struttura dell'algoritmo
- Definire operazioni primitive come protected o package-private per controllare l'accesso
- Usare hook methods per fornire punti di estensione opzionali senza obbligare le sottoclassi a implementarli
- Mantenere il template method abbastanza breve - se e troppo lungo, considerare la scomposizione
- Preferire hook a metodi astratti quando il passaggio e opzionale
- Documentare chiaramente il flusso dell'algoritmo e l'ordine di esecuzione dei passaggi

## Errori comuni

- Non dichiarare il template method come final, permettendo alle sottoclassi di alterare la struttura dell'algoritmo
- Creare metodi astratti per passaggi che dovrebbero essere hook (opzionali), forzando implementazioni vuote
- Sovrascrivere il template method nelle sottoclassi invece di sovrascrivere solo le primitive operations
- Avere troppi metodi astratti, rendendo difficile creare nuove sottoclassi
- Mischiare responsabilita diverse nello stesso template method (violazione di Single Responsibility)

## Esempi

### Buon esempio

```java
// Classe base astratta con Template Method
public abstract class Application {
    // Template method - definisce lo scheletro dell'algoritmo
    public final Document openDocument(String filename) {
        System.out.println("=== Template Method: openDocument('" + filename + "') ===");

        if (!canOpenDocument(filename)) {
            System.out.println("Cannot open document: " + filename);
            return null;
        }

        Document doc = doCreateDocument(filename);
        if (doc == null) {
            System.out.println("Failed to create document.");
            return null;
        }

        aboutToOpenDocument(doc);
        doc.open();
        doc.read();

        System.out.println("Document '" + filename + "' opened successfully.");
        return doc;
    }

    // Operazione concreta - gia implementata
    private boolean canOpenDocument(String filename) {
        return filename != null && !filename.isEmpty();
    }

    // Operazione primitiva astratta - le sottoclassi devono implementare
    protected abstract Document doCreateDocument(String filename);

    // Hook method - implementazione di default opzionale
    protected void aboutToOpenDocument(Document doc) {
        // Default: non fare nulla. Le sottoclassi possono sovrascrivere.
    }
}

// Classe Document
public class Document {
    private String filename;
    private boolean open;

    public Document(String filename) {
        this.filename = filename;
        this.open = false;
    }

    public void open() {
        this.open = true;
        System.out.println("  Document '" + filename + "' opened.");
    }

    public void read() {
        System.out.println("  Reading document '" + filename + "'...");
    }

    public void close() {
        this.open = false;
        System.out.println("  Document '" + filename + "' closed.");
    }

    public String getFilename() { return filename; }
}

// Applicazione concreta: MyApplication
public class MyApplication extends Application {
    private List<String> recentFiles = new ArrayList<>();

    @Override
    protected Document doCreateDocument(String filename) {
        System.out.println("  MyApplication: Creating document for '" + filename + "'");
        // Verifica che il file esista (simulato)
        if (filename.endsWith(".txt") || filename.endsWith(".md")) {
            return new Document(filename);
        }
        return null;
    }

    @Override
    protected void aboutToOpenDocument(Document doc) {
        // Hook sovrascritto: aggiunge il file alla lista dei recenti
        System.out.println("  MyApplication: Adding '" + doc.getFilename() + "' to recent files");
        recentFiles.add(doc.getFilename());
    }

    public List<String> getRecentFiles() {
        return recentFiles;
    }
}

// Altra applicazione concreta: ImageViewer
public class ImageViewer extends Application {
    @Override
    protected Document doCreateDocument(String filename) {
        System.out.println("  ImageViewer: Creating image document for '" + filename + "'");
        if (filename.endsWith(".png") || filename.endsWith(".jpg")) {
            return new ImageDocument(filename);
        }
        return null;
    }

    // Non sovrascrive aboutToOpenDocument - usa l'implementazione di default
}

public class ImageDocument extends Document {
    public ImageDocument(String filename) {
        super(filename);
    }

    @Override
    public void read() {
        System.out.println("  Decoding and displaying image '" + getFilename() + "'...");
    }
}

// Utilizzo
public class TemplateMethodDemo {
    public static void main(String[] args) {
        Application myApp = new MyApplication();
        myApp.openDocument("report.md");

        System.out.println();

        Application imageViewer = new ImageViewer();
        imageViewer.openDocument("photo.png");

        System.out.println();

        // File non supportato
        imageViewer.openDocument("data.xlsx");
    }
}
```

Buon esempio: Application definisce il template method openDocument() dichiarato final, preservando la struttura dell'algoritmo. Le sottoclassi (MyApplication, ImageViewer) implementano solo i passaggi variabili (doCreateDocument) e opzionalmente gli hook (aboutToOpenDocument). La struttura dell'algoritmo e chiara e centralizzata. Nuove varianti di applicazione richiedono solo una nuova sottoclasse.

### Cattivo esempio

```java
// Cattivo esempio: struttura dell'algoritmo duplicata in ogni classe
public class MyApplicationBad {
    public Document openDocument(String filename) {
        System.out.println("=== MyApplicationBad: openDocument ===");
        if (filename == null || filename.isEmpty()) return null;

        Document doc = new Document(filename);
        doc.open();
        doc.read();

        // Logica di recent files inline
        System.out.println("  Adding to recent files: " + filename);
        saveRecentFile(filename);

        System.out.println("Document opened.");
        return doc;
    }

    private void saveRecentFile(String filename) {
        // Salva il file recente
    }
}

public class ImageViewerBad {
    public Document openDocument(String filename) {
        System.out.println("=== ImageViewerBad: openDocument ===");
        if (filename == null || filename.isEmpty()) return null;

        // Logica di validazione duplicata con MyApplicationBad
        if (!filename.endsWith(".png") && !filename.endsWith(".jpg")) {
            System.out.println("Unsupported format");
            return null;
        }

        Document doc = new ImageDocument(filename);
        doc.open();
        doc.read();

        System.out.println("Image opened.");
        return doc;
    }
}
```

Cattivo esempio: La struttura dell'algoritmo (apertura documento) e duplicata in ogni classe. La logica di validazione e gli step di apertura sono copiati in ogni variante. Ogni modifica alla struttura dell'algoritmo (es. aggiungere logging prima e dopo l'apertura) richiede modifiche in tutte le classi. Duplicazione di codice elevata e manutenzione difficile.

## Checklist

- [ ] Il template method e dichiarato final per preservare la struttura dell'algoritmo
- [ ] Le operazioni primitive astratte sono chiaramente identificate e documentate
- [ ] Gli hook methods hanno implementazione di default (vuota o comportamento base)
- [ ] Il template method definisce la sequenza dei passaggi in modo chiaro
- [ ] Le sottoclassi possono estendere l'algoritmo solo nei punti previsti
- [ ] Non c'e duplicazione della struttura dell'algoritmo tra sottoclassi
- [ ] Il principio Hollywood e rispettato: la classe base chiama le sottoclassi, non viceversa
- [ ] Le primitive operations hanno visibilita appropriata (protected)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[switch-polymorphism|Switch Statements / Polymorphism]] | IMPLEMENTS | template-method sostituisce logiche condizionali con polimorfismo |
| [[strategy|Strategy]] | ALTERNATIVE_TO | Template Method usa ereditarietà, Strategy usa composizione per variare il comportamento |
| [Strategy](strategy.md) | alternativa | Template Method usa ereditarieta, Strategy usa composizione per variare l'algoritmo |
| [Factory Method](../creational/factory-method.md) | specializzazione | Factory Method e un Template Method specializzato per la creazione di oggetti |
| [Interpreter](interpreter.md) | si combina | Interpreter puo usare Template Method per definire la struttura dell'interpretazione |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | 5.10 | 325-330 | Pattern description, structure, and consequences |
| Design Patterns (GoF) | 5.10 | 329-330 | Sample code: Application, Document, MyApplication |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
