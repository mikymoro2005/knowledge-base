# Singleton

> **Categoria**: pattern
> **Priorità**: MEDIUM
> **ID Grafo**: `pattern-singleton`

---

## Descrizione

Il Singleton garantisce che una classe abbia una sola istanza e fornisce un punto di accesso globale a tale istanza. Utilizza un costruttore privato e un metodo statico `getInstance()` per controllare la creazione dell'unica istanza. L'inizializzazione può essere lazy (creata al primo utilizzo) o eager (creata al caricamento della classe). Nel tempo, il Singleton è stato rivalutato e spesso considerato un anti-pattern, con preferenza per l'uso di Dependency Injection (DI) per gestire le istanze singleton in modo più flessibile e testabile.

## Quando usarlo

- Quando è necessario esattamente un'istanza di una classe e questa deve essere accessibile da molti punti del sistema
- Quando l'istanza unica deve essere estesa tramite sottoclassi e i client devono poterla usare senza modifiche
- Quando si ha bisogno di un punto di coordinamento centralizzato (es. pool di connessioni, file system, print spooler)
- In combinazione con altri pattern (es. Abstract Factory, Builder) dove una factory è naturalmente unica

## Quando NON usarlo

- Quando la dipendenza dal Singleton rende il codice difficile da testare (non sostituibile nei test unitari)
- Quando si vuole mantenere l'accoppiamento basso e la flessibilità di scambiare l'implementazione
- Quando l'oggetto potrebbe aver bisogno di più istanze in futuro (es. multi-tenant)
- Quando l'accesso globale crea dipendenze nascoste e difficile tracciabilità
- Preferire DI (Dependency Injection) per gestire il ciclo di vita delle dipendenze

## Vantaggi

- Accesso controllato all'istanza unica
- Riduce l'ingombro di namespace globale rispetto all'uso di variabili globali
- Permette di perfezionare operazioni e rappresentazione (sottoclassi del Singleton)
- Può essere facilmente configurato per un numero variabile di istanze
- Lazy initialization possibile per ridurre l'uso di risorse

## Svantaggi

- Viola il Single Responsibility Principle (gestisce la propria creazione e la propria logica di business)
- Introduce dipendenze globali nascoste, rendendo il codice meno trasparente
- Rende i test unitari difficili perché l'istanza persiste tra i test
- Crea accoppiamento stretto: il client dipende direttamente dalla classe concreta del Singleton
- La concorrenza richiede attenzione alla sincronizzazione (lazy initialization)
- Incoraggia un design procedurale mascherato da OOP

## Regole

1. Il costruttore DEVE essere privato per impedire la creazione diretta di istanze
2. Il metodo `getInstance()` DEVE essere statico e pubblico
3. L'istanza DEVE essere un campo statico privato
4. L'inizializzazione DEVE essere thread-safe (per implementazioni lazy)
5. La serializzazione/deserializzazione NON DEVE creare una seconda istanza
6. La riflessione NON DEVE poter creare una seconda istanza

## Best Practices

- Preferire l'inizializzazione eager (static final field) per evitare problemi di thread safety
- Se serve lazy initialization, usare l'idioma "Initialization-on-demand holder" (classe interna statica) per thread safety senza sincronizzazione
- Per applicazioni moderne, preferire un container DI (Spring, Guice) per gestire istanze singleton
- Evitare l'uso di Singleton per oggetti di servizio; preferire dipendenze iniettate
- Considerare l'uso di enum in Java per Singleton semplice e sicuro (thread-safe, serializzazione garantita)

## Errori comuni

- Dimenticare la sincronizzazione in contesti multi-thread (lazy initialization non protetta)
- Non gestire correttamente la serializzazione (readResolve() per prevenire nuove istanze)
- Non prevenire la creazione tramite reflection
- Usare il Singleton per oggetti che in realtà non necessitano di istanza unica
- R省edere il Singleton un collo di bottiglia sincronizzando tutto l'accesso
- Introdurre dipendenze circolari tra Singleton

## Esempi

### ✅ Buon esempio — Singleton thread-safe con Initialization-on-demand Holder

```java
// Singleton thread-safe con lazy initialization — idioma "holder"
public class PrintSpooler {

    private PrintSpooler() {
        // Costruttore privato — impedisce istanziazione diretta
        if (Holder.INSTANCE != null) {
            throw new IllegalStateException("Già istanziato");
        }
        System.out.println("PrintSpooler inizializzato");
    }

    // Classe interna statica — caricata solo quando richiamata
    private static class Holder {
        private static final PrintSpooler INSTANCE = new PrintSpooler();
    }

    public static PrintSpooler getInstance() {
        return Holder.INSTANCE;
    }

    // Metodi di business
    public void print(String jobName, String content) {
        System.out.println("Spooling job: " + jobName);
        System.out.println("Contenuto: " + content);
        // Logica di invio alla stampante
    }

    public void cancelJob(String jobId) {
        System.out.println("Job cancellato: " + jobId);
    }

    public int getPendingJobsCount() {
        return 3; // Simulazione
    }

    // Protezione contro la deserializzazione
    protected Object readResolve() {
        return getInstance();
    }
}

// Alternativa con Enum — la soluzione più sicura in Java
public enum FileSystemSingleton {
    INSTANCE;

    private final String mountPoint;

    FileSystemSingleton() {
        this.mountPoint = "/";
        System.out.println("FileSystem inizializzato, mount point: " + mountPoint);
    }

    public void createFile(String path, byte[] content) {
        System.out.println("File creato: " + path + " (" + content.length + " bytes)");
    }

    public byte[] readFile(String path) {
        System.out.println("Lettura file: " + path);
        return new byte[0];
    }

    public void deleteFile(String path) {
        System.out.println("File eliminato: " + path);
    }
}

// Migliore alternativa con Dependency Injection
public class Logger {
    // Classe normale, nessuna logica singleton
    private final String appName;

    public Logger(String appName) {
        this.appName = appName;
    }

    public void log(String message) {
        System.out.println("[" + appName + "] " + message);
    }
}

// Configurazione tramite DI container (Spring)
// @Configuration
// public class AppConfig {
//     @Bean
//     public Logger logger() {
//         return new Logger("MyApp"); // Singleton per default in Spring
//     }
// }

// Utilizzo
public class Application {
    public static void main(String[] args) {
        // Singleton classico
        PrintSpooler spooler = PrintSpooler.getInstance();
        spooler.print("Report.pdf", "Contenuto del report...");

        // Singleton con Enum
        FileSystemSingleton fs = FileSystemSingleton.INSTANCE;
        fs.createFile("/tmp/test.txt", "Hello".getBytes());

        // Con DI — l'istanza è unica per scopo applicativo
        // Logger logger = context.getBean(Logger.class);
        // logger.log("Applicazione avviata");
    }
}
```

Questo è un buon esempio perché usa l'Initialization-on-demand Holder idiom per garantire thread safety senza sincronizzazione esplicita. L'alternativa con Enum è ancora più robusta (immunità a reflection e serializzazione). Viene anche mostrata l'alternativa moderna con Dependency Injection, che è preferibile nella maggior parte dei casi.

### ❌ Cattivo esempio — Singleton non thread-safe con doppia sincronizzazione

```java
// Cattivo: Singleton non thread-safe
public class PrintSpooler {
    private static PrintSpooler instance;

    private PrintSpooler() {
        System.out.println("PrintSpooler inizializzato");
    }

    // PROBLEMA: non sincronizzato — due thread possono creare due istanze!
    public static PrintSpooler getInstance() {
        if (instance == null) {          // Race condition!
            instance = new PrintSpooler();
        }
        return instance;
    }
}

// Anche peggio: Double-Checked Locking senza volatile
public class BrokenSingleton {
    private static BrokenSingleton instance;  // Manca volatile!

    private BrokenSingleton() {}

    public static BrokenSingleton getInstance() {
        if (instance == null) {
            synchronized (BrokenSingleton.class) {
                if (instance == null) {
                    instance = new BrokenSingleton();
                    // PROBLEMA: senza volatile, il compilatore può riordinare
                    // le istruzioni e un thread può vedere instance != null
                    // mentre il costruttore non ha ancora finito!
                }
            }
        }
        return instance;
    }
}
```

Questo è un cattivo esempio perché `getInstance()` non è sincronizzato, permettendo a due thread di creare due istanze diverse in caso di race condition. L'implementazione con Double-Checked Locking senza `volatile` è ancora più insidiosa: sembra funzionare, ma a causa del riordino delle istruzioni può restituire un oggetto parzialmente costruito.

## Checklist

- [ ] Il costruttore è privato?
- [ ] L'istanza è accessibile solo tramite metodo statico?
- [ ] L'implementazione è thread-safe?
- [ ] La serializzazione non può creare una seconda istanza?
- [ ] La riflessione non può creare una seconda istanza?
- [ ] Esiste una protezione contro l'attacco reflection nel costruttore?
- [ ] Si è valutata l'alternativa con Dependency Injection?
- [ ] I test unitari possono isolare/rimuovere l'istanza singleton?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[dependency-inversion-principle|Dependency Inversion Principle]] | IMPLEMENTS | singleton incapsula la creazione di oggetti, invertendo la dipendenza verso le astrazioni |
| [[open-closed-principle|Open Closed Principle]] | IMPLEMENTS | singleton permette di estendere il sistema con nuovi prodotti senza modificare il codice esistente |
| [[abstract-factory|Abstract Factory]] | RELATED_TO | Abstract Factory è spesso implementato come Singleton |
| [Abstract Factory](abstract-factory.md) | utilizza | Le concrete factory sono spesso implementate come Singleton |
| [Prototype](prototype.md) | confronto | Singleton vs Prototype: istanza unica vs cloni multipli |
| [Dependency Injection](dependency-injection.md) | alternativa | DI è preferibile al Singleton per gestire il ciclo di vita |
| [Program to an Interface](gof-principles.md) | contrasto | Singleton incoraggia dipendenza da classi concrete, violando il principio |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | Creational Patterns | p. 127 | Singleton — Intent, Applicability, Structure, Participants, Collaborations |
| Design Patterns (GoF) | Creational Patterns | p. 133 | Singleton — Sample Code, Known Uses, Related Patterns |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
