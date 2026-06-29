---
dg-publish: true
graph-id: "humble-object-pattern"
category: "pattern"
tags: [pattern, clean-architecture]
created: 2026-06-29
---

# Humble Object Pattern

> **Categoria**: pattern
> **Priorità**: HIGH
> **ID Grafo**: `humble-object-pattern`

---

## Descrizione

Il pattern Humble Object suddivide un componente difficile da testare in due parti: una parte *humble* (povera, difficile da testare) che contiene solo codice banale e non decisionale, e una parte *testabile* che contiene tutta la logica e le decisioni. Il confine Presenter/View è l'esempio archetipico: la View è l'oggetto humble (si limita a spostare dati nella GUI), mentre il Presenter è completamente testabile (formatta i dati dell'applicazione in un ViewModel composto da stringhe e booleani). Questo pattern si ritrova a ogni confine architetturale: database gateway, data mapper, service listener.

## Quando usarlo

- Quando si vuole rendere testabile un componente che interagisce con ambienti difficili da mockare (GUI, database, framework esterni)
- A ogni confine architetturale per separare logica decisionale da meccanismi di infrastruttura
- Quando si adotta Clean Architecture e si vogliono mantenere i use case indipendenti dai dettagli
- In presenza di UI framework che rendono difficoltoso il testing unitario
- Quando si implementano adapter per sistemi esterni (API, file system, servizi di rete)

## Quando NON usarlo

- In componenti puramente computazionali senza interazioni con l'esterno
- Quando il sistema è talmente piccolo che l'astrazione aggiunge complessità inutile
- In script monouso o prototipi dove la manutenibilità a lungo termine non è prioritaria
- Quando il framework UI utilizzato fornisce già strumenti di testing adeguati e separazione delle responsabilità

## Vantaggi

- Massimizza la porzione di codice testabile in un sistema
- Riduce la dipendenza da framework difficili da mockare
- Favorisce l'adesione alla Dependency Rule nei confini architetturali
- Semplifica i test unitari eliminando la necessità di configurazioni complesse
- Migliora la separazione delle responsabilità

## Svantaggi

- Aumenta il numero di classi e interfacce nel sistema
- Richiede disciplina architetturale per mantenere il confine
- Può introdurre indirezione eccessiva in contesti semplici
- Necessita di aggiornamenti sincronizzati tra parte humble e parte testabile

## Regole

1. La parte *humble* non deve contenere alcuna logica decisionale (if, loop, calcoli)
2. La parte *testabile* non deve dipendere da framework o ambienti difficili da mockare
3. Il confine tra le due parti deve essere definito da un'interfaccia
4. La parte *humble* deve essere così semplice da non richiedere test unitari
5. Ogni confine architetturale nel sistema dovrebbe implementare il pattern Humble Object

## Best Practices

- Definire l'interfaccia di confine prima di implementare le due parti
- Mantenere la parte *humble* al minimo indispensabile: solo "movimento di dati"
- Iniettare la parte *humble* come dipendenza nella parte testabile
- Utilizzare il pattern Presenter/View come modello mentale per ogni confine architetturale
- Testare la parte testabile con mock dell'interfaccia *humble*

## Errori comuni

- Mettere troppa logica nella parte *humble* ("totalmente humbled" la parte principale)
- Creare interfacce troppo granulari che riflettono dettagli implementativi
- Testare la parte *humble* con test d'integrazione costosi invece di mantenerla banale
- Confondere il pattern Humble Object con semplici classi anemiche senza scopo architetturale
- Dimenticare di applicare il pattern a tutti i confini del sistema

## Esempi

### ✅ Buon esempio: Separazione Presenter/View con Humble Object

```java
// === Confine (Interfaccia) ===
public interface OrdersView {
    void showOrders(OrdersViewModel viewModel);
    void showError(String message);
}

// === Value Object (ViewModel) ===
public class OrdersViewModel {
    private final List<OrderRow> rows;
    private final boolean isEmpty;
    private final String totalLabel;

    public OrdersViewModel(List<OrderRow> rows, boolean isEmpty, String totalLabel) {
        this.rows = rows;
        this.isEmpty = isEmpty;
        this.totalLabel = totalLabel;
    }

    public List<OrderRow> getRows() { return rows; }
    public boolean isEmpty() { return isEmpty; }
    public String getTotalLabel() { return totalLabel; }
}

// === Presenter Testabile (nessuna dipendenza da framework) ===
public class OrdersPresenter {
    private final OrdersView view;
    private final OrderRepository repository;
    private final CurrencyFormatter formatter;

    public OrdersPresenter(OrdersView view, OrderRepository repository,
                           CurrencyFormatter formatter) {
        this.view = view;
        this.repository = repository;
        this.formatter = formatter;
    }

    public void loadOrdersForUser(UserId userId) {
        List<Order> orders = repository.findByUserId(userId);
        if (orders.isEmpty()) {
            view.showOrders(new OrdersViewModel(
                List.of(), true, "Nessun ordine presente"
            ));
            return;
        }
        List<OrderRow> rows = orders.stream()
            .map(order -> new OrderRow(
                order.getId().toString(),
                formatter.format(order.getTotal()),
                order.getStatus().getDisplayName()
            ))
            .toList();
        String totalLabel = "Totale: " + formatter.format(
            orders.stream().map(Order::getTotal).reduce(Money::add).orElse(Money.zero())
        );
        view.showOrders(new OrdersViewModel(rows, false, totalLabel));
    }
}

// === View Humble (solo movimento dati nella GUI) ===
public class OrdersSwingView implements OrdersView {
    private final JTable table;
    private final JLabel totalLabel;
    private final JPanel emptyPanel;

    public OrdersSwingView(JTable table, JLabel totalLabel, JPanel emptyPanel) {
        this.table = table;
        this.totalLabel = totalLabel;
        this.emptyPanel = emptyPanel;
    }

    @Override
    public void showOrders(OrdersViewModel viewModel) {
        // Solo movimento dati — nessuna logica decisionale
        if (viewModel.isEmpty()) {
            emptyPanel.setVisible(true);
            table.setVisible(false);
            totalLabel.setText("");
        } else {
            emptyPanel.setVisible(false);
            table.setVisible(true);
            OrdersTableModel model = (OrdersTableModel) table.getModel();
            model.setRows(viewModel.getRows());
            totalLabel.setText(viewModel.getTotalLabel());
        }
    }

    @Override
    public void showError(String message) {
        JOptionPane.showMessageDialog(table, message, "Errore",
                                      JOptionPane.ERROR_MESSAGE);
    }
}
```

Spiegazione: Il Presenter contiene tutta la logica di formattazione ed è completamente testabile senza GUI. La View è *humble*: si limita a spostare i dati del ViewModel nei componenti Swing. Il ViewModel è un semplice value object senza logica.

### ❌ Cattivo esempio: Logica decisionale nella View

```java
// View con logica — difficile da testare
public class BadOrdersPanel extends JPanel {
    private final JTable table;
    private final JLabel totalLabel;
    private final JPanel emptyPanel;
    private final OrderRepository repository;
    private final CurrencyFormatter formatter;

    public BadOrdersPanel(OrderRepository repository, CurrencyFormatter formatter) {
        this.repository = repository;
        this.formatter = formatter;
        this.table = new JTable();
        this.totalLabel = new JLabel();
        this.emptyPanel = new JPanel();
    }

    public void loadOrdersForUser(String userId) {
        // Logica mescolata con UI — difficile da testare
        List<Order> orders = repository.findByUserId(new UserId(userId));

        if (orders.isEmpty()) {
            emptyPanel.setVisible(true);
            table.setVisible(false);
            totalLabel.setText("");
            return;
        }

        // Decisioni e formattazione nella View
        emptyPanel.setVisible(false);
        table.setVisible(true);

        String[][] data = new String[orders.size()][3];
        Money total = Money.zero();
        for (int i = 0; i < orders.size(); i++) {
            Order o = orders.get(i);
            data[i][0] = o.getId().toString();
            data[i][1] = formatter.format(o.getTotal());
            data[i][2] = o.getStatus().getDisplayName();
            total = total.add(o.getTotal());
        }

        totalLabel.setText("Totale: " + formatter.format(total));
        table.setModel(new javax.swing.table.DefaultTableModel(data,
            new String[]{"ID", "Totale", "Stato"}));
    }
}
```

Spiegazione: La logica di business (formattazione, calcolo del totale, decisioni sul flusso) è mescolata con il codice UI. Per testare la formattazione bisognerebbe istanziare un JPanel e interagire con componenti Swing, rendendo i test lenti e fragili.

## Checklist

- [ ] La parte *humble* contiene solo movimento di dati, nessuna logica decisionale
- [ ] La parte testabile è completamente testabile con mock dell'interfaccia *humble*
- [ ] Il confine è definito da un'interfaccia chiara
- [ ] Il ViewModel (se presente) è un value object immutabile
- [ ] Tutti i confini architetturali del sistema implementano Humble Object
- [ ] La parte *humble* è sufficientemente semplice da non richiedere test unitari

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[dependency-inversion-principle|Dependency Inversion Principle]] | IMPLEMENTS | humble-object-pattern separa comportamento testabile da dettagli infrastrutturali, applicando DIP |
| [[presenter-view|Presenter and View]] | RELATED_TO | Presenter-View applica l'Humble Object Pattern al UI layer |
| [[database-gateway|Database Gateway]] | RELATED_TO | Database Gateway applica l'Humble Object Pattern al data layer |
| [[presenter-view|Presenter e View]] | implementazione | Applicazione diretta del pattern Humble Object al confine Presenter/View |
| [[database-gateway|Database Gateway]] | implementazione | Applicazione del pattern al confine con il database |
| [[boundary-anatomy|Boundary Anatomy]] | correlazione | Come i confini architetturali attraversano i componenti |
| [[test-boundary|Test Boundary]] | correlazione | I test come componenti del sistema che sfruttano Humble Object |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 23 | -- | Presentazione del pattern Humble Object e suo ruolo architetturale |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
