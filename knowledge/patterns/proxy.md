# Proxy

> **Categoria**: pattern
> **Priorità**: HIGH
> **ID Grafo**: `pattern-proxy`

---

## Descrizione

Il Proxy fornisce un surrogato o placeholder per controllare l'accesso a un altro oggetto (il RealSubject). Il Proxy implementa la stessa interfaccia del RealSubject e mantiene un riferimento ad esso, permettendo di aggiungere un livello di indirezione con diversi scopi: Remote Proxy per oggetti in diversi spazi di indirizzamento, Virtual Proxy per lazy loading di oggetti costosi, Protection Proxy per il controllo degli accessi, e Smart Reference per azioni aggiuntive all'accesso (come reference counting o logging).

## Quando usarlo

- (Remote Proxy) Quando un oggetto si trova in uno spazio di indirizzamento diverso
- (Virtual Proxy) Quando si vuole ritardare la creazione di un oggetto costoso fino al suo effettivo utilizzo
- (Protection Proxy) Quando si vuole controllare l'accesso a un oggetto in base ai permessi
- (Smart Reference) Quando si vogliono eseguire azioni aggiuntive all'accesso di un oggetto
- (Copy-on-Write Proxy) Quando si vuole ritardare la copia di un oggetto fino a quando non viene modificato

## Quando NON usarlo

- Quando il costo di introdurre un indirezione aggiuntiva supera i benefici
- Quando l'oggetto reale è già efficiente e non necessita di lazy loading
- Quando il controllo degli accessi può essere gestito a livello di framework (es. Spring Security)
- Quando l'interfaccia del RealSubject cambia frequentemente (il Proxy deve essere aggiornato)
- Quando si può usare un decorator invece di un proxy (Decorator aggiunge comportamento, Proxy controlla accesso)

## Vantaggi

- Permette di controllare l'accesso a un oggetto senza modificare l'oggetto stesso
- Supporta lazy initialization, migliorando i tempi di avvio e l'uso della memoria
- Isola il client dalla complessità di localizzazione dell'oggetto reale (Remote Proxy)
- Fornisce un meccanismo pulito per logging, auditing e controllo permessi
- Rispetta il principio OCP: si possono aggiungere controlli senza modificare il RealSubject

## Svantaggi

- Introduce un livello di indirezione che può degradare le prestazioni
- Aumenta la complessità del design con una classe aggiuntiva
- Può mascherare problemi di latenza (es. Remote Proxy che nasconde il costo di rete)
- Richiede che il RealSubject e il Proxy condividano la stessa interfaccia
- Se il proxy non è trasparente, il client deve sapere se sta usando un proxy o l'oggetto reale

## Regole

1. Il Proxy DEVE implementare la stessa interfaccia del RealSubject
2. Il Proxy DEVE mantenere un riferimento al RealSubject (o sapere come ottenerlo)
3. Il Proxy DEVE controllare l'accesso e delegare le operazioni al RealSubject
4. Il client DEVE interagire con il RealSubject tramite l'interfaccia comune
5. Il Proxy DEVE essere trasparente: il client non dovrebbe dover distinguere Proxy e RealSubject

## Best Practices

- Iniziare senza Proxy e introdurlo solo quando il problema di accesso o prestazioni emerge
- Documentare il tipo di Proxy e le sue responsabilità specifiche
- Per Virtual Proxy, considerare la soglia di caricamento e la strategia di caching
- Per Protection Proxy, centralizzare la logica di autorizzazione
- Usare pattern come Factory Method per istanziare il proxy appropriato

## Errori comuni

- Creare un proxy che non è trasparente al client (cambia l'interfaccia o il comportamento atteso)
- Introdurre un proxy per oggetti che non ne hanno realmente bisogno
- Non sincronizzare l'accesso al RealSubject in contesti multi-threading
- Dimenticare di gestire le eccezioni del RealSubject nel proxy
- Confondere Proxy con Decorator (entrambi wrappano, ma Proxy controlla l'accesso, Decorator aggiunge comportamento)
- Creare un Virtual Proxy che carica l'oggetto troppo presto o troppo tardi

## Esempi

### ✅ Buon esempio — Virtual Proxy per caricamento lazy di immagini

```java
// Subject — interfaccia comune
public interface Image {
    void display();
    Dimension getDimensions();
    void save(String path);
    String getMetadata();
}

// RealSubject — oggetto costoso da creare
public class HighResolutionImage implements Image {
    private String filename;
    private byte[] imageData;
    private Dimension dimensions;

    public HighResolutionImage(String filename) {
        this.filename = filename;
        System.out.print("Caricamento immagine " + filename + "... ");
        // Simula caricamento costoso da disco
        try {
            Thread.sleep(2000); // 2 secondi di caricamento!
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
        this.imageData = new byte[1024 * 1024]; // 1MB
        this.dimensions = new Dimension(1920, 1080);
        System.out.println("completato (" + imageData.length + " bytes)");
    }

    @Override
    public void display() {
        System.out.println("Displaying image: " + filename
            + " (" + dimensions.width + "x" + dimensions.height + ")");
    }

    @Override
    public Dimension getDimensions() {
        return dimensions;
    }

    @Override
    public void save(String path) {
        System.out.println("Salvando immagine " + filename + " in " + path);
    }

    @Override
    public String getMetadata() {
        return filename + " - " + dimensions.width + "x" + dimensions.height;
    }
}

// Proxy — Virtual Proxy per lazy loading
public class ImageProxy implements Image {
    private String filename;
    private HighResolutionImage realImage;
    private Dimension cachedDimensions;

    public ImageProxy(String filename) {
        this.filename = filename;
        // Carica solo metadati leggeri — non l'immagine intera
        this.cachedDimensions = new Dimension(1920, 1080);
    }

    private HighResolutionImage getRealImage() {
        if (realImage == null) {
            realImage = new HighResolutionImage(filename); // Caricamento lazy
        }
        return realImage;
    }

    @Override
    public void display() {
        // L'immagine viene caricata solo quando serve per la prima volta
        getRealImage().display();
    }

    @Override
    public Dimension getDimensions() {
        // Restituisce dimensioni cache senza caricare l'immagine
        return cachedDimensions;
    }

    @Override
    public void save(String path) {
        // Salva solo se l'immagine è già stata caricata
        if (realImage != null) {
            realImage.save(path);
        } else {
            System.out.println("ImageProxy: salvando solo metadati per " + filename);
        }
    }

    @Override
    public String getMetadata() {
        if (realImage != null) {
            return realImage.getMetadata();
        }
        return filename + " - " + cachedDimensions.width + "x" + cachedDimensions.height
            + " (non ancora caricata)";
    }
}

// Protection Proxy — controlla permessi
public class ProtectedImageProxy implements Image {
    private Image realImage;
    private String userRole;

    public ProtectedImageProxy(Image realImage, String userRole) {
        this.realImage = realImage;
        this.userRole = userRole;
    }

    @Override
    public void display() {
        checkPermission("view");
        realImage.display();
    }

    @Override
    public Dimension getDimensions() {
        checkPermission("view");
        return realImage.getDimensions();
    }

    @Override
    public void save(String path) {
        checkPermission("save");
        realImage.save(path);
    }

    @Override
    public String getMetadata() {
        checkPermission("view");
        return realImage.getMetadata();
    }

    private void checkPermission(String action) {
        if (userRole.equals("guest") && action.equals("save")) {
            throw new SecurityException("Accesso negato: gli ospiti non possono salvare immagini");
        }
        if (userRole.equals("viewer") && action.equals("save")) {
            throw new SecurityException("Accesso negato: i viewer non possono salvare immagini");
        }
        System.out.println("ProtectedImageProxy: permesso concesso per " + action);
    }
}

// Client
public class ImageGallery {
    public static void main(String[] args) {
        // Crea proxy per immagini — nessuna immagine viene caricata ancora
        ImageProxy img1 = new ImageProxy("vacanza_mare.jpg");
        ImageProxy img2 = new ImageProxy("tramonto.jpg");
        ImageProxy img3 = new ImageProxy("montagna.jpg");

        System.out.println("Galleria creata. 3 immagini pronte...\n");

        // Ciclo veloce — mostra metadati senza caricare
        for (Image img : List.of(img1, img2, img3)) {
            System.out.println("Metadati: " + img.getMetadata());
        }

        System.out.println("\n--- L'utente clicca sulla prima immagine ---");
        // L'immagine viene caricata solo ora
        img1.display();

        System.out.println("\n--- L'utente clicca sulla seconda immagine ---");
        img2.display();

        // Protezione
        Image protectedImg = new ProtectedImageProxy(img1, "guest");
        protectedImg.display(); // OK
        // protectedImg.save("/output"); // SecurityException!
    }
}
```

Questo è un buon esempio perché `ImageProxy` implementa la stessa interfaccia `Image` del `HighResolutionImage` reale. Il proxy ritarda il caricamento dell'immagine fino alla prima chiamata a `display()`, mentre metadati leggeri (dimensioni) sono disponibili immediatamente. `ProtectedImageProxy` aggiunge controllo accessi in modo trasparente. Il client tratta tutti gli oggetti come `Image` senza sapere se sta interagendo con un proxy o con l'immagine reale.

### ❌ Cattivo esempio — Caricamento eager di tutte le risorse senza Proxy

```java
// Cattivo: carica tutte le immagini subito — senza lazy loading
public class ImageGallery {
    private List<HighResolutionImage> images;

    public ImageGallery(List<String> filenames) {
        // CARICA TUTTE le immagini all'inizializzazione!
        this.images = new ArrayList<>();
        for (String filename : filenames) {
            this.images.add(new HighResolutionImage(filename));
            // Se una galleria ha 100 immagini, si aspetta 200 secondi!
        }
    }

    public void displayAll() {
        for (HighResolutionImage img : images) {
            img.display();
        }
    }

    public int getImageCount() {
        return images.size();
    }
}

// Utilizzo catastrofico
public class Main {
    public static void main(String[] args) {
        // Una galleria di 10 immagini = 20 secondi di attesa all'avvio!
        ImageGallery gallery = new ImageGallery(List.of(
            "img1.jpg", "img2.jpg", "img3.jpg", "img4.jpg", "img5.jpg",
            "img6.jpg", "img7.jpg", "img8.jpg", "img9.jpg", "img10.jpg"
        ));
        // L'utente aspetta 20 secondi prima di vedere qualsiasi cosa!

        // Potrebbe non visualizzare mai la maggior parte delle immagini!
        gallery.displayAll();
    }
}
```

Questo è un cattivo esempio perché tutte le immagini sono caricate al momento della creazione della galleria, indipendentemente dal fatto che l'utente le visualizzerà o meno. Con 100 immagini da 2 secondi ciascuna, l'avvio richiede più di 3 minuti. Un Virtual Proxy risolverebbe il problema caricando ogni immagine solo quando viene effettivamente visualizzata per la prima volta.

## Checklist

- [ ] Il Proxy implementa la stessa interfaccia del RealSubject?
- [ ] Il tipo di Proxy è chiaramente identificato (Virtual, Remote, Protection, Smart Reference)?
- [ ] Il Proxy è trasparente per il client?
- [ ] Il caricamento lazy (se Virtual Proxy) ritarda solo ciò che è necessario?
- [ ] I controlli di accesso (se Protection Proxy) sono centralizzati e consistenti?
- [ ] La latenza introdotta dal Proxy è accettabile?
- [ ] Il Proxy gestisce correttamente errori ed eccezioni del RealSubject?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | proxy separa le responsabilità in classi distinte con interfacce chiare |
| [[open-closed-principle|Open Closed Principle]] | IMPLEMENTS | proxy permette di aggiungere comportamenti senza modificare il codice cliente |
| [[decorator|Decorator]] | RELATED_TO | Decorator e Proxy hanno struttura simile ma intenti diversi |
| [Decorator](decorator.md) | confronto | Proxy controlla l'accesso; Decorator aggiunge comportamento. Entrambi wrappano lo stesso Subject |
| [Adapter](adapter-pattern.md) | confronto | Proxy ha la stessa interfaccia; Adapter converte interfacce diverse |
| Virtual Proxy | specializzazione | Sottotipo di Proxy per lazy initialization |
| [Factory Method](factory-method.md) | combinato | Factory Method può creare il Proxy appropriato per un dato contesto |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | Structural Patterns | p. 207 | Proxy — Intent, Applicability, Structure, Participants, Collaborations |
| Design Patterns (GoF) | Structural Patterns | p. 215 | Proxy — Sample Code: ImageProxy, Known Uses, Related Patterns |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
