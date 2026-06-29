---
dg-publish: true
graph-id: "presenter-view"
category: "pattern"
tags: [pattern, clean-architecture]
created: 2026-06-29
---

# Presenter e View

> **Categoria**: pattern
> **Priorità**: HIGH
> **ID Grafo**: `presenter-view`

---

## Descrizione

Il pattern Presenter e View separa la gestione dell'interfaccia utente in due componenti distinti. Il Presenter accetta dati dall'applicazione (oggetti di dominio come Date, Currency) e li formatta in un ViewModel composto esclusivamente da tipi semplici (stringhe, booleani, enum). Il ViewModel contiene tutto ciò che la schermata necessita: nomi dei pulsanti come stringhe, flag di grigiamento come booleani, numeri formattati. La View è *humble* — si limita a caricare i dati del ViewModel nell'HTML/pagina, senza alcuna decisione. Pattern chiave della Clean Architecture per separare UI dalle regole di business.

## Quando usarlo

- In applicazioni con UI che devono essere testate unitariamente
- Quando si adotta Clean Architecture e si vuole mantenere lo strato UI isolato
- In applicazioni che supportano più interfacce (web, mobile, desktop) con la stessa logica di presentazione
- Quando si vuole ritardare la decisione sul framework UI
- In team separati: chi sviluppa UI e chi sviluppa logica di business

## Quando NON usarlo

- In applicazioni con UI estremamente semplice (poche schermate senza logica di formattazione)
- In prototipi rapidi dove l'investimento architutturale non è giustificato
- Quando il framework UI fornisce già un pattern di data binding equivalente e testabile
- In applicazioni puramente backend senza interfaccia utente

## Vantaggi

- Testabilità completa della logica di presentazione senza UI
- View immutabile e prevedibile — tutto lo stato è nel ViewModel
- Separazione netta tra formattazione (Presenter) e rendering (View)
- Supporto nativo per più interfacce: stesso Presenter, View diverse
- ViewModel esplicito e auto-documentante: descrive cosa una schermata mostra

## Svantaggi

- Aumento del numero di classi per ogni schermata (ViewModel, Presenter, View)
- Overhead di mappatura Presenter -> ViewModel -> View
- Può portare a ViewModel duplicati quando più schermate condividono dati simili
- Richiede disciplina per non far "decidere" la View

## Regole

1. La View non deve contenere alcuna logica decisionale — solo assegnazione di valori
2. Il ViewModel deve contenere solo tipi semplici (String, boolean, enum, numeri)
3. Il Presenter non deve mai restituire oggetti di dominio alla View
4. La View non deve mai chiamare direttamente servizi o use case
5. Il Presenter formatta i dati di dominio nel formato esatto richiesto dalla View

## Best Practices

- Rendere il ViewModel immutabile o di sola lettura dopo la creazione
- Utilizzare enum per stati discreti invece di flag booleani multipli
- Testare il Presenter con mock della View e assert sul ViewModel prodotto
- Mantenere un ViewModel per schermata, non uno globale
- Iniettare formatter (date, valute, numeri) nel Presenter per facilitare i test di localizzazione

## Errori comuni

- Mettere logica di formattazione nella View (if/else sui dati grezzi)
- Creare ViewModel generici (mappe, Object) invece di classi fortemente tipizzate
- Far dipendere la View dal Presenter invece che dall'interfaccia della View
- Dimenticare di gestire stati di errore o caricamento nel ViewModel
- Esporre oggetti di dominio nel ViewModel invece di stringhe formattate

## Esempi

### ✅ Buon esempio: Presenter con ViewModel tipizzato e View umile

```java
// === ViewModel: tutto ciò che la schermata necesita ===
public class OrderDetailViewModel {
    private final String orderId;
    private final String customerName;
    private final String orderDate;       // Già formattata come stringa
    private final String totalAmount;      // Già formattata come stringa
    private final boolean isShipped;
    private final boolean isCancelButtonEnabled;
    private final String statusLabel;
    private final String statusColor;      // Hex colore, deciso dal Presenter

    public OrderDetailViewModel(String orderId, String customerName,
                                 String orderDate, String totalAmount,
                                 boolean isShipped, boolean isCancelButtonEnabled,
                                 String statusLabel, String statusColor) {
        this.orderId = orderId;
        this.customerName = customerName;
        this.orderDate = orderDate;
        this.totalAmount = totalAmount;
        this.isShipped = isShipped;
        this.isCancelButtonEnabled = isCancelButtonEnabled;
        this.statusLabel = statusLabel;
        this.statusColor = statusColor;
    }

    // Getters...
}

// === Interfaccia View ===
public interface OrderDetailView {
    void showOrder(OrderDetailViewModel viewModel);
    void showError(String message);
    void showLoading();
}

// === Presenter Testabile ===
public class OrderDetailPresenter {
    private final OrderDetailView view;
    private final GetOrderUseCase getOrderUseCase;
    private final DateTimeFormatter dateFormatter;
    private final CurrencyFormatter currencyFormatter;

    public OrderDetailPresenter(OrderDetailView view,
                                 GetOrderUseCase getOrderUseCase,
                                 DateTimeFormatter dateFormatter,
                                 CurrencyFormatter currencyFormatter) {
        this.view = view;
        this.getOrderUseCase = getOrderUseCase;
        this.dateFormatter = dateFormatter;
        this.currencyFormatter = currencyFormatter;
    }

    public void loadOrder(String orderId) {
        view.showLoading();
        try {
            Order order = getOrderUseCase.execute(new OrderId(orderId));
            OrderStatus status = order.getStatus();

            boolean canCancel = status == OrderStatus.PENDING
                             || status == OrderStatus.CONFIRMED;
            String statusColor = switch (status) {
                case PENDING    -> "#FFA500";
                case CONFIRMED  -> "#0000FF";
                case SHIPPED    -> "#00AA00";
                case DELIVERED  -> "#008800";
                case CANCELLED  -> "#FF0000";
            };

            OrderDetailViewModel vm = new OrderDetailViewModel(
                order.getId().toString(),
                order.getCustomer().getName(),
                dateFormatter.format(order.getOrderDate()),
                currencyFormatter.format(order.getTotal()),
                status == OrderStatus.SHIPPED || status == OrderStatus.DELIVERED,
                canCancel,
                status.getDisplayName(),
                statusColor
            );
            view.showOrder(vm);
        } catch (Exception e) {
            view.showError("Errore caricamento ordine: " + e.getMessage());
        }
    }
}

// === View Humble (Android) ===
public class OrderDetailActivity extends AppCompatActivity
                                 implements OrderDetailView {
    private TextView orderIdText;
    private TextView customerText;
    private TextView dateText;
    private TextView amountText;
    private View shippedBadge;
    private Button cancelButton;
    private View statusIndicator;
    private View loadingView;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_order_detail);
        // Binding...
    }

    @Override
    public void showOrder(OrderDetailViewModel vm) {
        // Solo assegnazione — nessuna logica
        orderIdText.setText(vm.getOrderId());
        customerText.setText(vm.getCustomerName());
        dateText.setText(vm.getOrderDate());
        amountText.setText(vm.getTotalAmount());
        shippedBadge.setVisibility(vm.isShipped() ? VISIBLE : GONE);
        cancelButton.setEnabled(vm.isCancelButtonEnabled());
        statusIndicator.setBackgroundColor(Color.parseColor(vm.getStatusColor()));
        loadingView.setVisibility(GONE);
    }

    @Override
    public void showError(String message) {
        Toast.makeText(this, message, Toast.LENGTH_LONG).show();
        loadingView.setVisibility(GONE);
    }

    @Override
    public void showLoading() {
        loadingView.setVisibility(VISIBLE);
    }
}
```

Spiegazione: Il Presenter riceve un oggetto `Order` dal dominio, lo formatta in un `OrderDetailViewModel` con tutti i valori già pronti per il rendering. La View Android si limita ad assegnare i valori ai widget. Il Presenter è testabile con mock della View senza Android framework.

### ❌ Cattivo esempio: Logica di presentazione nella View

```java
// View con logica di presentazione — difficile da testare
public class BadOrderDetailActivity extends AppCompatActivity {
    private GetOrderUseCase getOrderUseCase;
    private TextView statusText;
    private Button cancelButton;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_bad_order);

        String orderId = getIntent().getStringExtra("order_id");
        getOrderUseCase = ((MyApp) getApplication()).getOrderUseCase();

        // Logica di presentazione mescolata con il ciclo di vita Android
        new AsyncTask<Void, Void, Order>() {
            @Override
            protected Order doInBackground(Void... params) {
                return getOrderUseCase.execute(new OrderId(orderId));
            }

            @Override
            protected void onPostExecute(Order order) {
                // Decisioni e formattazione nella View
                OrderStatus status = order.getStatus();
                String statusColor;
                switch (status) {
                    case PENDING:
                        statusColor = "#FFA500";
                        cancelButton.setEnabled(true);
                        break;
                    case CONFIRMED:
                        statusColor = "#0000FF";
                        cancelButton.setEnabled(true);
                        break;
                    case SHIPPED:
                        statusColor = "#00AA00";
                        cancelButton.setEnabled(false);
                        break;
                    default:
                        statusColor = "#000000";
                        cancelButton.setEnabled(false);
                }
                statusText.setText(status.getDisplayName());
                statusText.setTextColor(Color.parseColor(statusColor));
            }
        }.execute();
    }
}
```

Spiegazione: La logica di formattazione e le decisioni UI sono mescolate con il codice Android. Per testare che il pulsante di cancellazione sia abilitato per ordini `PENDING`, bisogna eseguire un test di integrazione Android. Il Presenter mancante rende il codice non testabile unitariamente.

## Checklist

- [ ] La View non contiene logica decisionale (if/else/switch)
- [ ] Il ViewModel contiene solo tipi semplici: String, boolean, enum
- [ ] Il Presenter non espone mai oggetti di dominio alla View
- [ ] Ogni schermata ha il proprio ViewModel dedicato
- [ ] Il Presenter è testabile con mock della View
- [ ] Gli stati di caricamento, errore e successo sono coperti dal ViewModel
- [ ] Formatter di date, valute e numeri sono iniettati nel Presenter

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[dependency-inversion-principle|Dependency Inversion Principle]] | IMPLEMENTS | presenter-view separa comportamento testabile da dettagli infrastrutturali, applicando DIP |
| [[humble-object-pattern|Humble Object Pattern]] | RELATED_TO | Presenter-View applica l'Humble Object Pattern al UI layer |
| [[humble-object-pattern|Humble Object Pattern]] | fondamento | Il pattern Presenter/View è l'esempio archetipico di Humble Object |
| [[database-gateway|Database Gateway]] | correlazione | Applicazione dello stesso principio ad altri confini architetturali |
| [[test-boundary|Test Boundary]] | correlazione | I test sfruttano la separazione Presenter/View per testabilità |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 23 | -- | Presentazione del pattern Presenter e View e del ViewModel |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
