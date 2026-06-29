---
dg-publish: true
graph-id: "concurrency"
category: "performance"
tags: [performance, clean-code]
created: 2026-06-29
---

# Concurrency

> **Categoria**: performance
> **Priorità**: HIGH
> **ID Grafo**: `concurrency`

---

## Descrizione

La concorrenza è una strategia di disaccoppiamento che separa il **cosa** viene eseguito dal **quando** viene eseguito. Migliora la struttura del codice (disaccoppiando ciò che è simultaneo) e lo throughput (sfruttando più core/risorse). Introdurre concorrenza è complesso: i problemi di threading sono difficili da riprodurre e debugare. Richiede principi di difesa rigorosi: SRP per i thread, scope limitato dei dati condivisi, uso di copie dei dati, e thread il più indipendenti possibile. Il codice concorrente va testato con aggressività su configurazioni diverse.

## Quando usarlo

- Quando il sistema deve elaborare più richieste simultaneamente (web server, API gateway)
- Quando un'operazione bloccante (I/O, rete, disk) non deve fermare l'intero sistema
- Quando si vuole sfruttare architetture multi-core per migliorare il throughput
- Quando si modella un dominio intrinsecamente concorrente (trading, sensor reading, giochi multiplayer)
- Quando la latenza percepita deve essere ridotta (UI responsive durante operazioni in background)
- Quando si disaccoppia la struttura del codice separando "cosa fare" da "quando farlo"

## Quando NON usarlo

- Per problemi puramente computazionali senza I/O threaded — spesso single-thread è più semplice e veloce
- Quando la concorrenza è introdotta prematuramente (YAGNI) e non ce n'è necessità misurata
- In sistemi dove non c'è una ragione chiara per condividere dati tra thread
- Quando il team non ha esperienza con concorrenza — i bug di threading sono subdoli
- In contesti dove la semplicità del codice è prioritaria rispetto al throughput marginale

## Vantaggi

- Disaccoppiamento strutturale: il codice "cosa fare" è separato dal "quando farlo"
- Miglioramento del throughput: sfruttamento di CPU multi-core e I/O parallelo
- Migliore reattività: l'UI rimane interattiva durante operazioni pesanti
- Miglior modellazione del dominio: sistemi concorrenti reali sono modellati più fedelmente
- Scalabilità orizzontale: prepara il terreno per distribuzione su più macchine

## Svantaggi

- Complessità drastica: debugging concorrente è ordini di grandezza più difficile
- Race conditions: errori imprevedibili e non deterministici
- Deadlock, livelock, starvation: problemi che possono bloccare l'intero sistema
- Overhead: context switching, sincronizzazione, meccanismi di lock hanno costo
- Difficoltà di test: i test concorrenti sono non deterministici e fragili

## Regole

1. **SRP per i thread**: separare la logica di concorrenza dalla logica di business — un oggetto thread sa solo di concorrenza, non di business
2. **Limitare lo scope dei dati condivisi**: più thread condividono dati, più la probabilità di race condition cresce esponenzialmente
3. **Usare copie dei dati quando possibile**: copiare oggetti elimina la condivisione (trade-off: memoria vs sincronizzazione)
4. **Rendere i thread il più indipendenti possibile**: thread che non condividono nulla non hanno race condition
5. **Mantenere le sezioni sincronizzate il più piccole possibile**: ridurre la finestra di esposizione alla race condition

## Best Practices

- Conoscere la libreria thread-safe: `ConcurrentHashMap`, `BlockingQueue`, `AtomicInteger`, `CopyOnWriteArrayList` (Java)
- Conoscere i modelli di esecuzione: Producer-Consumer, Readers-Writers, Dining Philosophers
- Usare Executor framework invece di thread espliciti: `ExecutorService`, `Future`, `CompletableFuture`
- Preferire immutabilità: oggetti immutabili sono inherently thread-safe
- Per test: rendere il codice concorrente "pluggable" (configurabile) e "tunable" (diversi thread pool size)
- Testare con più thread del numero di processori disponibili (per sollecitare i conflitti)
- Testare su diverse piattaforme (OS, architetture)

## Errori comuni

- Ignorare SRP per i thread: un oggetto che sa sia di threading che di business
- Mutex/lock troppo grandi (sincronizzare tutto): si perde il beneficio della concorrenza
- Deadlock per lock annidati in ordine diverso tra thread
- Dimenticare di gestire `InterruptedException` correttamente
- Usare variabili condivise senza sincronizzazione (visibility problem — assenza di happens-before)
- Assumere che le operazioni siano atomiche (es. `count++` non è atomico)
- Thread pool di dimensione sbagliata (troppi thread → context switching overhead; troppo pochi → sottoutilizzo CPU)
- Non gestire la terminazione pulita dei thread (resource leak)

## Esempi

### ✅ Buon esempio

```java
// SRP: classe che si occupa SOLO di concorrenza
public class RequestProcessor {
    private final ExecutorService executor;
    private final BlockingQueue<Request> queue;

    public RequestProcessor(int threadCount) {
        this.executor = Executors.newFixedThreadPool(threadCount);
        this.queue = new LinkedBlockingQueue<>();
    }

    public void start() {
        // Producer
        executor.submit(this::consumeRequests);
    }

    private void consumeRequests() {
        while (!Thread.currentThread().isInterrupted()) {
            try {
                Request request = queue.take(); // Bloccante, ma non consuma CPU
                executor.submit(() -> processRequest(request));
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                break;
            }
        }
    }

    // Business logic separata
    public void addRequest(Request request) {
        queue.offer(request);
    }

    public void shutdown() {
        executor.shutdown();
    }

    private void processRequest(Request request) {
        // Pura logica di business — niente lock, niente sincronizzazione
        System.out.println("Processing: " + request.getId() + " on thread " +
            Thread.currentThread().getName());
    }
}

// Dati immutabili per thread safety
public record Request(long id, String payload) {}
```

Spiegazione: La classe `RequestProcessor` separa la logica di concorrenza (ExecutorService, BlockingQueue) dalla business logic (`processRequest`). Usa thread pool e code thread-safe. `Request` è immutabile (record). Il Producer mette richieste in coda, il Consumer le processa su thread del pool.

### ❌ Cattivo esempio

```java
// SRP violato: classe che mescola concorrenza e business
public class BadCounter {
    private int count = 0;
    private final Object lock = new Object();
    private Thread[] threads;

    public void startCounting() {
        threads = new Thread[10];
        for (int i = 0; i < 10; i++) {
            threads[i] = new Thread(() -> {
                for (int j = 0; j < 1000; j++) {
                    // Lock annidato inopportuno
                    synchronized (lock) {
                        count++; // Unica operazione, ma paghiamo lock per ogni incremento
                        System.out.println("Count: " + count); // I/O in sezione critica!
                    }
                }
            });
            threads[i].start();
        }
    }

    // Deadlock potenziale: lock in ordine diverso
    public synchronized void methodA(BadCounter other) {
        synchronized (other) { /* ... */ }
    }

    public synchronized void methodB(BadCounter other) {
        synchronized (other) { /* ... */ } // STESSO ordine, ma se chiamato da fuori...
    }
}
```

Spiegazione: Uso esplicito di thread invece di Executor. La sezione sincronizzata contiene I/O (`println`), rallentando tutto. `methodA` e `methodB` sono a rischio deadlock se invocati in modo circolare. La classe mescola conteggio (business) e sincronizzazione (concorrenza). `count++` avrebbe potuto usare `AtomicInteger` senza lock.

## Checklist

- [ ] La logica di concorrenza è separata dalla logica di business? (SRP per thread)
- [ ] I dati condivisi tra thread hanno scope minimo (preferibilmente nessuno)?
- [ ] Sono state usate copie di dati dove possibile per evitare condivisione?
- [ ] Le sezioni sincronizzate sono le più piccole possibili?
- [ ] Sono state usate strutture dati thread-safe invece di sincronizzazione manuale?
- [ ] Il codice è testato con thread count diverso dal numero di core?
- [ ] Il sistema è configurabile (thread pool size, coda, scheduling)?
- [ ] Deadlock, starvation e race condition sono stati esclusi per design?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[tdd|TDD]] | complementare | TDD per il codice business, test specifici per la concorrenza |
| [[code-smells|Code Smells]] | correlato | G10: Vertical Separation, G15: Selector Arguments |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 13 (Concurrency) | p. 177-216 | Principi, modelli, difesa, test del codice concorrente |
| Java Concurrency in Practice | Tutto | — | Riferimento definitivo per concorrenza Java |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
