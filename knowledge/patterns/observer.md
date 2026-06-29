# Observer

> **Categoria**: pattern
> **Priorita**: HIGH
> **ID Grafo**: `observer`

---

## Descrizione

Observer e un pattern comportamentale che definisce una dipendenza uno-a-molti tra oggetti, in modo che quando un oggetto (Subject) cambia stato, tutti i suoi dipendenti (Observer) vengano notificati e aggiornati automaticamente. Il Subject mantiene una lista di Observer e l'interfaccia Observer definisce update(). Il pattern supporta due modalita di notifica: push (il Subject invia i dati) e pull (l'Observer richiede i dati). Observer e il fondamento del pattern architetturale MVC (Model-View-Controller).

## Quando usarlo

- Quando un cambiamento a un oggetto richiede cambiamenti ad altri oggetti e non si sa quanti oggetti devono cambiare
- Quando un oggetto deve notificare altri oggetti senza assumere nulla sulla loro identita o numero
- Quando si vuole implementare un meccanismo di event-listener o publish-subscribe
- Quando si vuole mantenere la consistenza tra oggetti correlati senza accoppiarli strettamente
- Nell'implementazione di MVC dove il Model e il Subject e le View sono Observer

## Quando NON usarlo

- Quando le notifiche sono troppo frequenti e causano aggiornamenti a catena inefficienti
- Quando gli Observer devono essere notificati in un ordine specifico (il pattern non garantisce ordine)
- Quando il Subject deve conoscere i dettagli specifici degli Observer (si perde il vantaggio dell'accoppiamento debole)
- Quando si possono usare meccanismi piu moderni come reattive streams (RxJava, Project Reactor) o event bus
- Quando il ciclo di notifica puo causare dipendenze circolari e aggiornamenti infiniti

## Vantaggi

- Accoppiamento debole tra Subject e Observer: il Subject conosce solo l'interfaccia astratta Observer
- Supporta la comunicazione broadcast: un Subject puo notificare molti Observer
- Gli Observer possono essere aggiunti o rimossi a runtime senza modificare il Subject
- Rispetta l'Open-Closed Principle: nuovi Observer possono essere aggiunti senza modificare il Subject
- Permette la riutilizzazione indipendente di Subject e Observer

## Svantaggi

- Gli Observer vengono notificati in ordine casuale (non deterministico)
- Puo causare aggiornamenti a cascata se gli Observer a loro volta modificano il Subject
- La gestione della memoria e complessa: se l'Observer viene eliminato ma non deregistrato, si ha un dangling reference
- Le notifiche frequenti possono degradare le prestazioni se molti Observer fanno lavoro pesante
- Difficolta nel debugging a causa della catena di notifiche implicita

## Regole

1. Il Subject deve mantenere una lista di Observer e fornire metodi attach() e detach()
2. L'interfaccia Observer deve dichiarare update() che viene chiamato dal Subject quando lo stato cambia
3. Il Subject deve notificare tutti gli Observer registrati chiamando update() su ciascuno
4. Gli Observer non devono modificare il Subject durante update() per evitare aggiornamenti ricorsivi
5. La gestione della memoria deve prevenire riferimenti pendenti (Observer deregistrati ma ancora referenziati)

## Best Practices

- Preferire la modalita pull (l'Observer richiede i dati dal Subject) per ridurre l'accoppiamento sui parametri
- Utilizzare EventListenerList o CopyOnWriteArrayList per evitare ConcurrentModificationException durante la notifica
- Implementare weak references per gli Observer per prevenire memory leak
- Considerare l'uso di un ChangeManager (Mediator specializzato) per gestire relazioni Subject-Observer complesse
- Assicurarsi che il Subject notifichi solo dopo che lo stato e completamente consistente
- Per scenari complessi, considerare l'uso di PropertyChangeSupport (JavaBeans) o librerie reattive

## Errori comuni

- Non deregistrare gli Observer quando non servono piu, causando memory leak (observers fantasma)
- Modificare il Subject durante la notifica degli Observer, causando aggiornamenti ricorsivi e stack overflow
- Assumere un ordine specifico di notifica degli Observer (il pattern non lo garantisce)
- Notificare gli Observer mentre lo stato del Subject e inconsistente (a meta di un aggiornamento)
- Creare dipendenze circolari dove Observer A modifica Subject che notifica Observer B che modifica Subject...

## Esempi

### Buon esempio

```java
// Interfaccia Observer
public interface Observer {
    void update(Subject subject);
}

// Subject
public abstract class Subject {
    private List<Observer> observers = new ArrayList<>();

    public void attach(Observer observer) {
        if (!observers.contains(observer)) {
            observers.add(observer);
        }
    }

    public void detach(Observer observer) {
        observers.remove(observer);
    }

    public void notifyObservers() {
        // Copia difensiva per evitare ConcurrentModificationException
        List<Observer> copy;
        synchronized (this) {
            copy = new ArrayList<>(observers);
        }
        for (Observer observer : copy) {
            observer.update(this);
        }
    }
}

// Concrete Subject: Dati del foglio elettronico
public class SpreadsheetData extends Subject {
    private Map<String, Double> cellData = new HashMap<>();

    public void setCellValue(String cellRef, double value) {
        cellData.put(cellRef, value);
        System.out.println("Subject: Cell " + cellRef + " set to " + value);
        notifyObservers(); // Notifica tutti gli observer del cambiamento
    }

    public double getCellValue(String cellRef) {
        return cellData.getOrDefault(cellRef, 0.0);
    }

    public String generateReport() {
        StringBuilder sb = new StringBuilder("Spreadsheet Report:\n");
        for (Map.Entry<String, Double> entry : cellData.entrySet()) {
            sb.append(entry.getKey()).append(": ").append(entry.getValue()).append("\n");
        }
        return sb.toString();
    }
}

// Concrete Observer: BarChart
public class BarChartView implements Observer {
    private String name;

    public BarChartView(String name) {
        this.name = name;
    }

    @Override
    public void update(Subject subject) {
        if (subject instanceof SpreadsheetData) {
            SpreadsheetData data = (SpreadsheetData) subject;
            System.out.println("  [BarChart '" + name + "'] Data updated, redrawing chart...");
            // Pull: l'Observer richiede i dati che gli servono
            for (String cell : new String[]{"A1", "A2", "A3"}) {
                double val = data.getCellValue(cell);
                System.out.println("    Bar for " + cell + ": " + "#".repeat((int) val));
            }
        }
    }
}

// Concrete Observer: PieChart
public class PieChartView implements Observer {
    private String name;

    public PieChartView(String name) {
        this.name = name;
    }

    @Override
    public void update(Subject subject) {
        if (subject instanceof SpreadsheetData) {
            SpreadsheetData data = (SpreadsheetData) subject;
            System.out.println("  [PieChart '" + name + "'] Data changed, recalculating proportions...");
            double total = data.getCellValue("A1") + data.getCellValue("A2") + data.getCellValue("A3");
            if (total > 0) {
                System.out.println("    A1: " + (data.getCellValue("A1") / total * 100) + "%");
                System.out.println("    A2: " + (data.getCellValue("A2") / total * 100) + "%");
                System.out.println("    A3: " + (data.getCellValue("A3") / total * 100) + "%");
            }
        }
    }
}

// Concrete Observer: TableView
public class TableView implements Observer {
    @Override
    public void update(Subject subject) {
        if (subject instanceof SpreadsheetData) {
            SpreadsheetData data = (SpreadsheetData) subject;
            System.out.println("  [TableView] Data refreshed:");
            System.out.println("    " + data.generateReport().replace("\n", "\n    "));
        }
    }
}

// Utilizzo
public class ObserverDemo {
    public static void main(String[] args) {
        SpreadsheetData model = new SpreadsheetData();

        // Creazione delle views (observer)
        BarChartView barChart = new BarChartView("Sales");
        PieChartView pieChart = new PieChartView("Distribution");
        TableView table = new TableView();

        // Registrazione degli observer
        model.attach(barChart);
        model.attach(pieChart);
        model.attach(table);

        // Modifica del model - tutte le views vengono notificate
        System.out.println("=== Updating A1 = 30 ===");
        model.setCellValue("A1", 30);

        System.out.println("\n=== Updating A2 = 50 ===");
        model.setCellValue("A2", 50);

        // Rimozione di un observer a runtime
        System.out.println("\n=== Removing PieChart, updating A3 = 20 ===");
        model.detach(pieChart);
        model.setCellValue("A3", 20);
    }
}
```

Buon esempio: Il Subject (SpreadsheetData) non conosce i dettagli degli Observer, sa solo che implementano update(). Gli Observer usano la modalita pull: ricevono il Subject e richiamano i metodi getter per ottenere i dati necessari. Nuove viste (Observer) possono essere aggiunte senza modificare il Subject. Gli Observer possono essere rimossi a runtime. La notifica usa una copia difensiva della lista per sicurezza.

### Cattivo esempio

```java
// Cattivo esempio: accoppiamento stretto tra modello e viste
public class BadSpreadsheetModel {
    private Map<String, Double> cellData = new HashMap<>();
    private BadBarChart barChart;    // Dipendenza concreta!
    private BadPieChart pieChart;    // Dipendenza concreta!
    private BadTable table;          // Dipendenza concreta!

    public BadSpreadsheetModel(BadBarChart barChart, BadPieChart pieChart, BadTable table) {
        this.barChart = barChart;
        this.pieChart = pieChart;
        this.table = table;
    }

    public void setCellValue(String cellRef, double value) {
        cellData.put(cellRef, value);
        // Deve aggiornare ogni vista individualmente - conosce i tipi concreti!
        barChart.updateBar(cellRef, value);  // Conosce i dettagli di BarChart
        pieChart.updateProportions(cellData); // Conosce i dettagli di PieChart
        table.refreshTable(cellData);         // Conosce i dettagli di Table
    }

    public double getCellValue(String cellRef) {
        return cellData.getOrDefault(cellRef, 0.0);
    }
}
```

Cattivo esempio: BadSpreadsheetModel e fortemente accoppiato alle viste concrete (BadBarChart, BadPieChart, BadTable). Ogni nuova vista richiede la modifica del modello. Non si possono aggiungere o rimuovere viste a runtime. Il modello conosce i metodi specifici di ogni vista (updateBar, updateProportions, refreshTable). Violazione dell'Open-Closed Principle: ogni nuova vista richiede modifica del modello.

## Checklist

- [ ] Il Subject mantiene una lista di Observer e fornisce attach()/detach()
- [ ] L'interfaccia Observer definisce update() che il Subject chiama per notificare
- [ ] Il Subject notifica solo quando lo stato e completamente consistente
- [ ] Gli Observer non modificano il Subject durante update() (no aggiornamenti ricorsivi)
- [ ] Non ci sono memory leak: gli Observer vengono deregistrati quando non servono piu
- [ ] La notifica e thread-safe (copia difensiva della lista o synchronized)
- [ ] Nuovi Observer possono essere aggiunti senza modificare il Subject
- [ ] La modalita di notifica (push vs pull) e scelta in modo appropriato

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[open-closed-principle|Open Closed Principle]] | IMPLEMENTS | observer incapsula comportamenti variabili, permettendo estensioni senza modifiche |
| [[switch-polymorphism|Switch Statements / Polymorphism]] | IMPLEMENTS | observer sostituisce logiche condizionali con polimorfismo |
| [[mediator|Mediator]] | RELATED_TO | Mediator può usare Observer per notificare i Colleague |
| [Mediator](mediator.md) | implementa | Mediator puo usare Observer per gestire le notifiche tra colleghi |
| MVC Architecture | fondamento | Observer e il meccanismo alla base del pattern MVC |
| [Singleton](../creational/singleton.md) | si combina | ChangeManager (Mediator per Observer) e spesso implementato come Singleton |
| [Chain of Responsibility](chain-of-responsibility.md) | alternativa | Mentre Observer notifica tutti, Chain of Responsibility passa la richiesta fino al primo handler |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | 5.7 | 293-303 | Pattern description, structure, and consequences |
| Design Patterns (GoF) | 5.7 | 301-303 | Sample code: Subject, Observer hierarchy, ChangeManager |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
