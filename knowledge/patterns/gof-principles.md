# GoF Design Principles

> **Categoria**: principle
> **Priorità**: CRITICAL
> **ID Grafo**: `gof-principles`

---

## Descrizione

I tre principi fondamentali dei Design Patterns (Gamma, Helm, Johnson, Vlissides, 1994) costituiscono la base filosofica su cui poggiano tutti i 23 pattern del catalogo GoF. Questi principi guidano il design orientato agli oggetti verso soluzioni riutilizzabili, manutenibili e flessibili. Essi sono: (1) Programmare verso un'interfaccia, non verso un'implementazione — che promuove l'uso di interfacce astratte per ridurre l'accoppiamento; (2) Preferire la composizione di oggetti all'ereditarietà di classi — che favorisce la flessibilità a runtime rispetto alla rigidità statica dell'ereditarietà; (3) Considerare cosa dovrebbe essere variabile nel proprio design — che incoraggia a incapsulare il concetto che varia per isolare il cambiamento.

## Quando usarlo

- Sempre, come fondamento di ogni decisione di design orientato agli oggetti
- Quando si progetta l'architettura di un nuovo sistema o componente
- Durante il refactoring per migliorare l'estensibilità e la manutenibilità del codice
- Quando si introducono nuovi pattern per risolvere problemi specifici
- Nelle code review per valutare la qualità del design
- Quando si valuta l'introduzione di dipendenze tra moduli

## Quando NON usarlo

- In contesti dove la semplicità è prioritaria e l'estensibilità futura è improbabile (YAGNI)
- Quando il costo dell'indirezione supera i benefici della flessibilità
- In sistemi dove le prestazioni sono critiche e ogni livello di astrazione introduce overhead
- Quando si lavora su codice prototipale o usa-e-getta
- Quando il team non ha sufficiente esperienza per applicare i principi correttamente

## Vantaggi

- Codice più flessibile e adattabile ai cambiamenti
- Riduzione dell'accoppiamento tra moduli, migliorando la manutenibilità
- Maggiore riutilizzabilità dei componenti software
- Design più espressivo e comunicativo tra sviluppatori
- Base comune per l'applicazione di tutti i Design Pattern GoF
- Isolamento dei punti di variazione, facilitando l'estensione

## Svantaggi

- Richiede più astrazione e indirezione, aumentando la complessità iniziale
- Può portare a over-engineering se applicato dove non necessario
- Richiede esperienza e disciplina per essere applicato correttamente
- Introduzione di interfacce aggiuntive che possono sembrare superflue nel breve termine
- Può rendere il debugging più complesso a causa dei livelli di indirezione

## Regole

1. Programmare verso un'interfaccia, non verso un'implementazione — le variabili devono essere dichiarate con il tipo dell'interfaccia astratta, non della classe concreta
2. Preferire la composizione di oggetti all'ereditarietà di classi — delegare il comportamento a oggetti compositi anziché ereditarlo da superclassi
3. Identificare ciò che varia e incapsularlo — isolare i concetti che possono cambiare in classi o interfacce separate
4. Incapsulare il concetto che varia — rendere il punto di variazione un oggetto di prima classe
5. Mantenere interfacce piccole e focalizzate (Interface Segregation Principle, correlato)

## Best Practices

- Dichiarare sempre il tipo delle variabili come interfacce o classi astratte, mai come classi concrete
- Usare dependency injection per fornire implementazioni concrete ai componenti che dipendono da interfacce
- Identificare proattivamente le dimensioni di variazione nel dominio durante la fase di design
- Quando si sceglie tra ereditarietà e composizione, preferire la composizione a meno che non esista una chiara relazione "is-a"
- Validare le decisioni di design chiedendosi: "Cosa succede se questa parte cambia?"
- Documentare le decisioni di design spiegando quali variazioni sono state anticipate

## Errori comuni

- Creare interfacce troppo grandi (fat interfaces) che violano l'ISP e sono difficili da implementare
- Usare l'ereditarietà per riutilizzare il codice invece che per modellare relazioni "is-a" genuine
- Non identificare correttamente ciò che varia, portando a incapsulamento del concetto sbagliato
- Applicare i principi dogmaticamente senza considerare il contesto e i trade-off
- Creare gerarchie di classi profonde e fragili invece di usare composizione

## Esempi

### ✅ Buon esempio — Applicazione dei tre principi GoF

```java
import java.util.List;
import java.util.ArrayList;

// PRINCIPIO 3: Identificare ciò che varia e incapsularlo
// Varia: la strategia di compressione dei dati
public interface CompressionStrategy {
    byte[] compress(byte[] data);
    byte[] decompress(byte[] data);
    String getAlgorithmName();
}

// Una concreta implementazione della strategia
public class GzipCompression implements CompressionStrategy {
    @Override
    public byte[] compress(byte[] data) {
        System.out.println("Compressione GZIP: " + data.length + " bytes");
        // Logica di compressione GZIP
        return data; // Semplificato
    }

    @Override
    public byte[] decompress(byte[] data) {
        System.out.println("Decompressione GZIP");
        return data;
    }

    @Override
    public String getAlgorithmName() {
        return "GZIP";
    }
}

// Altra implementazione concreta
public class ZipCompression implements CompressionStrategy {
    @Override
    public byte[] compress(byte[] data) {
        System.out.println("Compressione ZIP: " + data.length + " bytes");
        return data;
    }

    @Override
    public byte[] decompress(byte[] data) {
        System.out.println("Decompressione ZIP");
        return data;
    }

    @Override
    public String getAlgorithmName() {
        return "ZIP";
    }
}

// PRINCIPIO 1: Programmare verso un'interfaccia, non verso un'implementazione
// PRINCIPIO 2: Preferire la composizione all'ereditarietà
public class FileProcessor {
    // PRINCIPIO 1: Dipende dall'interfaccia, non dalla classe concreta
    private final CompressionStrategy compression;

    // PRINCIPIO 2: Composizione — delega la compressione a un oggetto separato
    public FileProcessor(CompressionStrategy compression) {
        this.compression = compression;
    }

    public void saveFile(String filename, byte[] content) {
        System.out.println("Salvando " + filename + " con " + compression.getAlgorithmName());
        byte[] compressed = compression.compress(content);
        // Logica di scrittura su disco
        System.out.println("File salvato: " + filename + " (rapporto: "
            + (compressed.length * 100 / content.length) + "%)");
    }

    public byte[] loadFile(String filename) {
        System.out.println("Caricando " + filename);
        byte[] compressedData = new byte[0]; // Lettura da disco
        return compression.decompress(compressedData);
    }
}

// PRINCIPIO 2: Composizione permette di cambiare comportamento a runtime
public class ReportGenerator {
    private final List<FileProcessor> processors = new ArrayList<>();

    public void addProcessor(FileProcessor processor) {
        processors.add(processor);
    }

    public void generateAll() {
        byte[] content = "Dati del report...".getBytes();
        for (FileProcessor processor : processors) {
            processor.saveFile("report.txt", content);
        }
    }

    public static void main(String[] args) {
        // PRINCIPIO 1: variabili dichiarate come interfaccia
        CompressionStrategy fastCompression = new GzipCompression();
        CompressionStrategy spaceSaving = new ZipCompression();

        // PRINCIPIO 2: composizione — inietta la strategia
        FileProcessor gzipProcessor = new FileProcessor(fastCompression);
        FileProcessor zipProcessor = new FileProcessor(spaceSaving);

        ReportGenerator generator = new ReportGenerator();
        generator.addProcessor(gzipProcessor);
        generator.addProcessor(zipProcessor);
        generator.generateAll();

        // PRINCIPIO 3: isolamento della variazione — aggiungere una nuova
        // strategia di compressione non richiede modifiche a FileProcessor
    }
}

// Esempio di estensione — nuovo algoritmo senza modificare classi esistenti
class LZ4Compression implements CompressionStrategy {
    @Override
    public byte[] compress(byte[] data) {
        System.out.println("Compressione LZ4 (ultra-veloce): " + data.length + " bytes");
        return data;
    }

    @Override
    public byte[] decompress(byte[] data) {
        return data;
    }

    @Override
    public String getAlgorithmName() {
        return "LZ4";
    }
}
```

Questo è un buon esempio perché applica tutti e tre i principi: (1) `FileProcessor` dipende dall'interfaccia `CompressionStrategy`, non dalle classi concrete `GzipCompression` o `ZipCompression`. (2) La compressione è delegata a un oggetto separato tramite composizione, non ereditata. (3) L'algoritmo di compressione è stato identificato come concetto variabile e incapsulato nella propria interfaccia. Aggiungere `LZ4Compression` non richiede modifiche al codice esistente.

### ❌ Cattivo esempio — Violazione di tutti e tre i principi

```java
import java.io.*;
import java.util.zip.*;

// VIOLAZIONE PRINCIPIO 1: Dipende da classi concrete, non da interfacce
// VIOLAZIONE PRINCIPIO 2: Usa ereditarietà rigida invece di composizione
public class ZipFileProcessor extends ZipOutputStream {
    private String filename;

    public ZipFileProcessor(String filename) throws FileNotFoundException {
        super(new FileOutputStream(filename));
        this.filename = filename;
    }

    // Ereditarietà per riutilizzo — non c'è relazione "is-a" con ZipOutputStream
    // Ora ZipFileProcessor è un ZipOutputStream, ma dovrebbe solo USARE un compressore

    public void saveWithGzip(byte[] data) throws IOException {
        // VIOLAZIONE PRINCIPIO 3: logica di compressione mescolata
        // Se cambia algoritmo, devo modificare questo metodo
        GZIPOutputStream gzip = new GZIPOutputStream(new FileOutputStream(filename + ".gz"));
        gzip.write(data);
        gzip.close();
        System.out.println("Salvato con GZIP: " + filename);
    }

    public void saveWithZip(byte[] data) throws IOException {
        // Duplicazione — altro metodo, altra logica di compressione
        ZipEntry entry = new ZipEntry(filename);
        this.putNextEntry(entry);
        this.write(data);
        this.closeEntry();
        System.out.println("Salvato con ZIP: " + filename);
    }

    // Se voglio aggiungere LZ4, devo aggiungere un altro metodo qui!
    public void saveWithLZ4(byte[] data) {
        // Devo modificare questa classe
    }
}

// Client che dipende dalla classe concreta
public class ReportGenerator {
    public void generateReport() {
        try {
            // VIOLAZIONE 1: tipo concreto, non interfaccia
            ZipFileProcessor processor = new ZipFileProcessor("report.txt");

            // Scelta dell'algoritmo hard-coded
            processor.saveWithGzip("dati".getBytes());

            // Se cambio algoritmo, devo cambiare la chiamata
            // processor.saveWithZip("dati".getBytes());

        } catch (IOException e) {
            e.printStackTrace();
        }
    }

    // Duplicazione: un altro metodo per un formato diverso
    public void generateReportZip() {
        try {
            ZipFileProcessor processor = new ZipFileProcessor("report2.txt");
            processor.saveWithZip("dati".getBytes());
        } catch (IOException e) {
            e.printStackTrace();
        }
    }
}
```

Questo è un cattivo esempio perché viola tutti e tre i principi: (1) `ZipFileProcessor` estende una classe concreta (`ZipOutputStream`) e i metodi lavorano con tipi concreti. (2) Usa ereditarietà invece di composizione — non c'è una relazione "is-a" tra un processore di file e `ZipOutputStream`. (3) L'algoritmo di compressione non è incapsulato: ogni nuovo algoritmo richiede un nuovo metodo nella classe e modifiche ai client. Il codice è rigido, fragile e difficile da estendere.

## Checklist

- [ ] Le variabili sono dichiarate con tipo interfaccia/classe astratta, non classe concreta?
- [ ] Il comportamento è delegato a oggetti compositi piuttosto che ereditato?
- [ ] I concetti che possono cambiare sono stati identificati e incapsulati?
- [ ] Le dipendenze sono iniettate dall'esterno (Dependency Injection)?
- [ ] Nuove implementazioni possono essere aggiunte senza modificare il codice esistente (OCP)?
- [ ] L'ereditarietà è usata solo per relazioni "is-a" genuine?
- [ ] Le interfacce sono piccole, focalizzate e coese?
- [ ] Il design è futuro-proof rispetto ai cambiamenti previsti nel dominio?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Abstract Factory](abstract-factory.md) | applica | Abstract Factory applica il principio "program to an interface" |
| [Bridge](bridge.md) | applica | Bridge applica il principio "favor composition over inheritance" |
| [Decorator](decorator.md) | applica | Decorator applica composizione per aggiungere responsabilità dinamicamente |
| [Strategy](strategy.md) | applica | Strategy incapsula algoritmi variabili (principio 3) |
| [Template Method](template-method.md) | eccezione | Template Method usa ereditarietà — l'eccezione che conferma la regola |
| [Factory Method](factory-method.md) | applica | Factory Method usa program-to-interface e incapsula la creazione |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | Introduction | p. 13 | "Program to an interface, not an implementation" |
| Design Patterns (GoF) | Introduction | p. 18 | "Favor object composition over class inheritance" |
| Design Patterns (GoF) | Introduction | p. 29 | "Consider what should be variable in your design" |
| Design Patterns (GoF) | Design Pattern Catalog | p. 6 | Overview dei principi che guidano tutti i pattern GoF |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
