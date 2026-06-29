# State

> **Categoria**: pattern
> **Priorita**: HIGH
> **ID Grafo**: `state`

---

## Descrizione

State e un pattern comportamentale che permette a un oggetto di alterare il suo comportamento quando il suo stato interno cambia. L'oggetto sembrera cambiare classe. Il pattern definisce un'interfaccia State con metodi per i comportamenti specifici dello stato, ConcreteState per ogni stato possibile, e un Context che delega le richieste allo State corrente. La transizione di stato puo essere gestita dal Context o dagli stessi oggetti State.

## Quando usarlo

- Quando il comportamento di un oggetto dipende dal suo stato e deve cambiare a runtime in base a quello stato
- Quando le operazioni hanno statement condizionali multipli e complessi che dipendono dallo stato dell'oggetto
- Quando si hanno molte condizioni switch/case o if/else che gestiscono diversi stati
- Quando le transizioni di stato devono essere esplicite e centralizzate per manutenibilita

## Quando NON usarlo

- Quando ci sono solo pochi stati (2-3) con transizioni semplici e comportamenti minimi
- Quando lo stato e condiviso tra molti oggetti e le transizioni sono semplici
- Quando il sovraccarico di creare una classe per ogni stato e eccessivo per il problema specifico
- Quando le transizioni di stato dipendono da fattori esterni e non dal contesto stesso
- Quando si puo usare un enum con metodi (Java enum methods) per gestire comportamenti semplici

## Vantaggi

- Localizza il comportamento specifico di ogni stato in classi separate, seguendo Single Responsibility
- Rende esplicite e centralizza le transizioni di stato
- Elimina lunghe catene di condizionali (if/else, switch) per la gestione dello stato
- Migliora la manutenibilita: aggiungere un nuovo stato richiede solo una nuova classe ConcreteState
- Migliora la testabilita: ogni stato puo essere testato indipendentemente
- Semplifica il Context che delega il comportamento allo State corrente

## Svantaggi

- Aumenta il numero di classi nel sistema (una classe per ogni stato)
- La logica di transizione di stato puo essere distribuita tra Context e ConcreteState, creando dipendenze
- Se gli stati condividono molto comportamento, si puo avere duplicazione di codice
- Il pattern puo essere eccessivo per oggetti con comportamento di stato semplice
- La gestione delle transizioni puo diventare complessa se ogni stato deve conoscere gli altri stati

## Regole

1. Ogni stato deve implementare l'interfaccia State che dichiara i metodi per tutti i comportamenti del Context
2. Il Context mantiene un riferimento allo State corrente e delega le chiamate a quello state
3. La transizione di stato deve essere gestita esplicitamente, non implicitamente nei condizionali
4. Ogni ConcreteState deve gestire solo il comportamento pertinente al suo stato

## Best Practices

- Definire l'interfaccia State con TUTTI i possibili metodi che il Context puo chiamare, anche se alcuni stati non li implementano
- Decidere chiaramente chi gestisce le transizioni: il Context (piu centralizzato) o gli State stessi (piu flessibile ma crea dipendenze)
- Considerare l'uso di Flyweight per condividere oggetti State senza stato tra piu Context
- Documentare il diagramma di transizione degli stati per chiarezza
- In Java, valutare l'uso di enum che implementano l'interfaccia State per stati semplici

## Errori comuni

- Non definire tutti i metodi dell'interfaccia State in ogni ConcreteState, lanciando UnsupportedOperationException
- Distribuire la logica di transizione in modo incoerente (a volte nel Context, a volte nello State)
- Creare stati con stato interno che dovrebbe essere nel Context (confondere stato del pattern con stato dei dati)
- Dimenticare di gestire transizioni non valide (es. chiamare un metodo non permesso nello stato corrente)
- Non testare tutte le combinazioni di transizioni di stato

## Esempi

### Buon esempio

```java
// Interfaccia State
public interface TCPState {
    void open(TCPConnection connection);
    void close(TCPConnection connection);
    void acknowledge(TCPConnection connection, String packet);
    void send(TCPConnection connection, String data);
}

// ConcreteState: TCPEstablished
public class TCPEstablished implements TCPState {
    private static TCPEstablished instance = new TCPEstablished();

    private TCPEstablished() {}

    public static TCPState getInstance() {
        return instance;
    }

    @Override
    public void open(TCPConnection connection) {
        System.out.println("[Established] Connection already open.");
    }

    @Override
    public void close(TCPConnection connection) {
        System.out.println("[Established] Closing connection...");
        // Transizione a Closed
        connection.changeState(TCPClosed.getInstance());
    }

    @Override
    public void acknowledge(TCPConnection connection, String packet) {
        System.out.println("[Established] Acknowledging packet: " + packet);
    }

    @Override
    public void send(TCPConnection connection, String data) {
        System.out.println("[Established] Sending data: " + data);
        // Dopo l'invio, aspetta un acknowledgment (rimane in Established)
    }
}

// ConcreteState: TCPListen
public class TCPListen implements TCPState {
    private static TCPListen instance = new TCPListen();

    private TCPListen() {}

    public static TCPState getInstance() {
        return instance;
    }

    @Override
    public void open(TCPConnection connection) {
        System.out.println("[Listen] Accepting incoming connection...");
        connection.changeState(TCPEstablished.getInstance());
    }

    @Override
    public void close(TCPConnection connection) {
        System.out.println("[Listen] Closing listener...");
        connection.changeState(TCPClosed.getInstance());
    }

    @Override
    public void acknowledge(TCPConnection connection, String packet) {
        System.out.println("[Listen] Cannot acknowledge - no connection established.");
    }

    @Override
    public void send(TCPConnection connection, String data) {
        System.out.println("[Listen] Cannot send - no connection established.");
    }
}

// ConcreteState: TCPClosed
public class TCPClosed implements TCPState {
    private static TCPClosed instance = new TCPClosed();

    private TCPClosed() {}

    public static TCPState getInstance() {
        return instance;
    }

    @Override
    public void open(TCPConnection connection) {
        System.out.println("[Closed] Opening connection...");
        connection.changeState(TCPEstablished.getInstance());
    }

    @Override
    public void close(TCPConnection connection) {
        System.out.println("[Closed] Already closed.");
    }

    @Override
    public void acknowledge(TCPConnection connection, String packet) {
        System.out.println("[Closed] Cannot acknowledge - connection is closed.");
    }

    @Override
    public void send(TCPConnection connection, String data) {
        System.out.println("[Closed] Cannot send - connection is closed.");
    }
}

// Context
public class TCPConnection {
    private TCPState state;
    private String remoteAddress;

    public TCPConnection(String remoteAddress) {
        this.remoteAddress = remoteAddress;
        this.state = TCPClosed.getInstance();
        System.out.println("TCPConnection created for " + remoteAddress + " (state: CLOSED)");
    }

    public void open() {
        state.open(this);
        System.out.println("  State is now: " + state.getClass().getSimpleName());
    }

    public void close() {
        state.close(this);
        System.out.println("  State is now: " + state.getClass().getSimpleName());
    }

    public void acknowledge(String packet) {
        state.acknowledge(this, packet);
    }

    public void send(String data) {
        state.send(this, data);
    }

    public void changeState(TCPState newState) {
        this.state = newState;
    }

    public String getRemoteAddress() {
        return remoteAddress;
    }
}

// Utilizzo
public class StateDemo {
    public static void main(String[] args) {
        TCPConnection conn = new TCPConnection("192.168.1.1");

        // Tentativo di inviare da chiuso
        System.out.println("\n--- Try to send while CLOSED ---");
        conn.send("Hello");

        // Aprire connessione
        System.out.println("\n--- Opening connection ---");
        conn.open();

        // Inviare dati
        System.out.println("\n--- Sending data ---");
        conn.send("Hello World");

        // Acknowledgement
        System.out.println("\n--- Receiving ACK ---");
        conn.acknowledge("PACKET-123");

        // Chiudere
        System.out.println("\n--- Closing ---");
        conn.close();

        // Tentativo di inviare da chiuso di nuovo
        System.out.println("\n--- Try to send while CLOSED ---");
        conn.send("Another message");
    }
}
```

Buon esempio: Ogni stato TCP e una classe separata (singleton Flyweight) che implementa l'interfaccia TCPState. Il Context (TCPConnection) delega tutte le chiamate allo stato corrente. Le transizioni di stato sono esplicite e gestite dagli stati stessi. Il comportamento inappropriato per lo stato corrente (es. send su Closed) viene gestito con un messaggio appropriato. Aggiungere un nuovo stato (es. TCPWaiting) richiede solo una nuova classe.

### Cattivo esempio

```java
// Cattivo esempio: gestione dello stato con if-else monolitici
public class BadTCPConnection {
    private static final int CLOSED = 0;
    private static final int LISTEN = 1;
    private static final int ESTABLISHED = 2;

    private int state = CLOSED;
    private String remoteAddress;

    public BadTCPConnection(String remoteAddress) {
        this.remoteAddress = remoteAddress;
    }

    public void open() {
        if (state == CLOSED) {
            System.out.println("[CLOSED] Opening connection...");
            state = ESTABLISHED;
        } else if (state == LISTEN) {
            System.out.println("[LISTEN] Accepting incoming connection...");
            state = ESTABLISHED;
        } else if (state == ESTABLISHED) {
            System.out.println("[ESTABLISHED] Already open.");
        } else {
            System.out.println("Unknown state!");
        }
        System.out.println("  State is now: " + stateName(state));
    }

    public void close() {
        if (state == ESTABLISHED) {
            System.out.println("[ESTABLISHED] Closing...");
            state = CLOSED;
        } else if (state == LISTEN) {
            System.out.println("[LISTEN] Closing listener...");
            state = CLOSED;
        } else if (state == CLOSED) {
            System.out.println("[CLOSED] Already closed.");
        }
        System.out.println("  State is now: " + stateName(state));
    }

    public void send(String data) {
        if (state == ESTABLISHED) {
            System.out.println("[ESTABLISHED] Sending: " + data);
        } else if (state == LISTEN || state == CLOSED) {
            System.out.println("Cannot send in state " + stateName(state));
        }
    }

    public void acknowledge(String packet) {
        if (state == ESTABLISHED) {
            System.out.println("[ESTABLISHED] ACK: " + packet);
        } else if (state == LISTEN || state == CLOSED) {
            System.out.println("Cannot ACK in state " + stateName(state));
        }
    }

    private String stateName(int state) {
        switch (state) {
            case CLOSED: return "CLOSED";
            case LISTEN: return "LISTEN";
            case ESTABLISHED: return "ESTABLISHED";
            default: return "UNKNOWN";
        }
    }
}
```

Cattivo esempio: Il comportamento dipendente dallo stato e distribuito in ogni metodo attraverso if-else. Aggiungere un nuovo stato (es. WAITING) richiede la modifica di TUTTI i metodi (violazione di Open-Closed). La logica di transizione e mescolata con la logica di business. I condizionali diventano sempre piu complessi con l'aggiunta di nuovi stati. Non c'e separazione delle responsabilita.

## Checklist

- [ ] L'interfaccia State dichiara tutti i metodi che il Context puo chiamare
- [ ] Ogni ConcreteState e una classe separata con comportamento specifico dello stato
- [ ] Il Context delega le chiamate allo State corrente senza condizionali
- [ ] Le transizioni di stato sono esplicite e gestite in modo coerente
- [ ] Non ci sono condizionali if/else o switch che testano lo stato nel Context
- [ ] Nuovi stati possono essere aggiunti senza modificare gli stati esistenti
- [ ] Il diagramma di transizione degli stati e documentato
- [ ] Le transizioni non valide sono gestite appropriatamente

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[open-closed-principle|Open Closed Principle]] | IMPLEMENTS | state incapsula comportamenti variabili, permettendo estensioni senza modifiche |
| [[switch-polymorphism|Switch Statements / Polymorphism]] | IMPLEMENTS | state sostituisce logiche condizionali con polimorfismo |
| [[strategy|Strategy]] | ALTERNATIVE_TO | Strategy cambia algoritmo dall'esterno, State cambia comportamento in base allo stato interno |
| [Strategy](strategy.md) | simile | State e simile a Strategy ma gli stati conoscono le transizioni, mentre Strategy no |
| [Flyweight](../structural/flyweight.md) | si combina | Flyweight permette di condividere oggetti State senza stato tra piu Context |
| [Singleton](../creational/singleton.md) | si combina | I ConcreteState sono spesso implementati come Singleton perche non hanno stato |
| [Memento](memento.md) | si combina | Memento puo salvare e ripristinare lo stato corrente del Context |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | 5.8 | 305-313 | Pattern description, structure, and consequences |
| Design Patterns (GoF) | 5.8 | 311-313 | Sample code: TCPConnection, TCPState |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
