# Mediator

> **Categoria**: pattern
> **Priorita**: HIGH
> **ID Grafo**: `mediator`

---

## Descrizione

Mediator e un pattern comportamentale che incapsula il modo in cui un insieme di oggetti interagiscono. Promuove l'accoppiamento debole evitando che gli oggetti (Colleagues) si riferiscano esplicitamente l'un l'altro, permettendo di variare le interazioni indipendentemente. Le classi Colleague comunicano esclusivamente attraverso il Mediator, che coordina le interazioni e centralizza la logica di comunicazione.

## Quando usarlo

- Quando un insieme di oggetti comunica in modo complesso e strutturato, creando dipendenze intricate
- Quando si vuole riutilizzare un oggetto difficile perche si riferisce a molti altri oggetti
- Quando la logica di coordinamento tra oggetti e complessa e distribuita, rendendo difficile la manutenzione
- Quando si vuole centralizzare il comportamento che altrimenti sarebbe distribuito tra diverse classi
- In interfacce utente con molti widget che interagiscono tra loro

## Quando NON usarlo

- Quando la comunicazione tra oggetti e semplice e diretta (un oggetto parla con pochi altri)
- Quando il Mediator diventa un God Object che conosce e coordina troppa logica
- Quando le interazioni sono prevalentemente uno-a-uno e non richiedono coordinamento
- Quando la sostituzione del Mediator introduce overhead inutile per comunicazioni semplici

## Vantaggi

- Riduce l'accoppiamento tra le classi Colleague, rendendole piu riutilizzabili
- Centralizza la logica di controllo e coordinamento in un unico punto
- Semplifica i protocolli di comunicazione tra oggetti
- Rende il sistema piu facile da capire, manutenere e estendere
- Permette di variare le interazioni tra oggetti sostituendo il Mediator

## Svantaggi

- Rischio che il Mediator diventi un God Object con troppa logica centralizzata
- Puo introdurre un collo di bottiglia nelle prestazioni se la comunicazione e frequente
- La complessita del Mediator puo crescere rapidamente con l'aumentare dei Colleague gestiti
- Se il Mediator fallisce, tutto il sistema di comunicazione crolla (single point of failure)

## Regole

1. I Colleague non devono comunicare direttamente tra loro, ma solo attraverso il Mediator
2. Il Mediator deve conoscere tutti i Colleague che coordina o ricevere notifiche da loro
3. Ogni Colleague deve conoscere solo il Mediator, non gli altri Colleague
4. Il Mediator definisce l'interfaccia di comunicazione che i Colleague usano per interagire

## Best Practices

- Definire un'interfaccia Mediator astratta per permettere diverse implementazioni di coordinamento
- Mantenere i Colleague semplici, spostando la logica di coordinamento nel Mediator
- Evitare che il Mediator diventi troppo grande: se necessario, suddividere in mediatori specializzati
- Usare il pattern Observer internamente al Mediator per gestire le notifiche dai Colleague
- Documentare chiaramente il protocollo di comunicazione tra Mediator e Colleague

## Errori comuni

- Permettere ai Colleague di comunicare direttamente tra loro, bypassando il Mediator e creando dipendenze nascoste
- Creare un Mediator enorme che gestisce troppe responsabilita, diventando un God Object
- Non definire un'interfaccia astratta per Mediator, rendendo difficile sostituire l'implementazione
- Aggiungere logica di business nei Colleague che dovrebbe essere centralizzata nel Mediator

## Esempi

### Buon esempio

```java
// Mediator interface
public interface DialogDirector {
    void widgetChanged(Widget widget);
    void createWidgets();
}

// Colleague base class
public abstract class Widget {
    protected DialogDirector director;

    public Widget(DialogDirector director) {
        this.director = director;
    }

    public void changed() {
        director.widgetChanged(this);
    }
}

// Concrete Colleague: ListBox
public class ListBox extends Widget {
    private List<String> items = new ArrayList<>();
    private int selection = -1;

    public ListBox(DialogDirector director) {
        super(director);
    }

    public void addItem(String item) {
        items.add(item);
    }

    public void setSelection(int index) {
        if (index >= 0 && index < items.size()) {
            this.selection = index;
            changed(); // Notifica il Mediator
        }
    }

    public String getSelection() {
        if (selection >= 0 && selection < items.size()) {
            return items.get(selection);
        }
        return null;
    }

    public void display() {
        System.out.println("ListBox items: " + items + ", selection: " + getSelection());
    }
}

// Concrete Colleague: EntryField
public class EntryField extends Widget {
    private String text;

    public EntryField(DialogDirector director) {
        super(director);
        this.text = "";
    }

    public void setText(String text) {
        this.text = text;
        changed(); // Notifica il Mediator
    }

    public String getText() {
        return text;
    }

    public void display() {
        System.out.println("EntryField text: " + text);
    }
}

// Concrete Colleague: Button
public class Button extends Widget {
    private String label;

    public Button(DialogDirector director, String label) {
        super(director);
        this.label = label;
    }

    public void click() {
        System.out.println("Button '" + label + "' clicked.");
        changed(); // Notifica il Mediator
    }

    public String getLabel() {
        return label;
    }
}

// Concrete Mediator: FontDialogDirector
public class FontDialogDirector implements DialogDirector {
    private ListBox fontList;
    private EntryField fontName;
    private Button okButton;
    private Button cancelButton;

    @Override
    public void createWidgets() {
        fontList = new ListBox(this);
        fontList.addItem("Arial");
        fontList.addItem("Times New Roman");
        fontList.addItem("Courier New");
        fontList.addItem("Verdana");

        fontName = new EntryField(this);
        okButton = new Button(this, "OK");
        cancelButton = new Button(this, "Cancel");
    }

    @Override
    public void widgetChanged(Widget widget) {
        if (widget == fontList) {
            // Quando la selezione nella ListBox cambia, aggiorna l'EntryField
            fontName.setText(fontList.getSelection());
            System.out.println("[Mediator] ListBox selection changed -> updating EntryField");
        } else if (widget == fontName) {
            // Quando l'EntryField cambia, cerca nella ListBox
            String text = fontName.getText();
            for (int i = 0; i < fontList.getItemsCount(); i++) {
                // In un'implementazione reale, seleziona l'item corrispondente
            }
            System.out.println("[Mediator] EntryField changed -> searching in ListBox");
        } else if (widget == okButton) {
            System.out.println("[Mediator] OK clicked -> applying font: " + fontName.getText());
        } else if (widget == cancelButton) {
            System.out.println("[Mediator] Cancel clicked -> closing dialog");
        }
    }

    public void simulateUserInteraction() {
        System.out.println("\n--- User selects a font from list ---");
        fontList.setSelection(2); // Seleziona "Courier New"

        System.out.println("\n--- User clicks OK ---");
        okButton.click();
    }
}

// Utilizzo
public class MediatorDemo {
    public static void main(String[] args) {
        FontDialogDirector director = new FontDialogDirector();
        director.createWidgets();
        director.simulateUserInteraction();
    }
}
```

Buon esempio: I Widget (Colleague) non si conoscono tra loro. Ogni Widget sa solo del DialogDirector. Quando un widget cambia, notifica il director che coordina le azioni appropriate. Il FontDialogDirector centralizza la logica di coordinamento: quando la ListBox cambia selezione, aggiorna l'EntryField. I Widget sono riutilizzabili in diversi contesti perche non hanno dipendenze tra loro.

### Cattivo esempio

```java
// Cattivo esempio: dipendenze dirette tra widget
public class BadFontDialog {
    private BadListBox fontList;
    private BadEntryField fontName;
    private BadButton okButton;

    public BadFontDialog() {
        fontList = new BadListBox();
        fontName = new BadEntryField();
        okButton = new BadButton();

        // Ogni widget deve conoscere tutti gli altri - accoppiamento stretto!
        fontList.setEntryField(fontName);
        fontName.setListBox(fontList);
        okButton.setListBox(fontList);
        okButton.setEntryField(fontName);
    }
}

class BadListBox {
    private BadEntryField entryField; // Dipendenza diretta!

    public void setEntryField(BadEntryField entryField) {
        this.entryField = entryField;
    }

    public void onSelect(String item) {
        entryField.setText(item); // Conosce direttamente l'EntryField
    }
}

class BadEntryField {
    private BadListBox listBox; // Dipendenza diretta!

    public void setListBox(BadListBox listBox) {
        this.listBox = listBox;
    }

    public void setText(String text) {
        // Logica...
    }

    public void onTextChange(String text) {
        listBox.searchItem(text); // Conosce direttamente la ListBox
    }
}

class BadButton {
    private BadListBox listBox; // Dipendenza diretta!
    private BadEntryField entryField; // Dipendenza diretta!

    public void setListBox(BadListBox listBox) { this.listBox = listBox; }
    public void setEntryField(BadEntryField entryField) { this.entryField = entryField; }

    public void onClick() {
        String font = entryField.getText();
        listBox.selectItem(font);
    }
}
```

Cattivo esempio: Ogni widget ha riferimenti diretti agli altri widget, creando una rete di dipendenze complessa e fragile. Aggiungere un nuovo widget (es. CheckBox "Usa grassetto") richiede la modifica di tutti i widget esistenti. I widget non sono riutilizzabili in altri contesti perche sono accoppiati a widget specifici. Il codice e difficile da testare, manutenere e debuggare.

## Checklist

- [ ] I Colleague comunicano solo attraverso il Mediator, mai direttamente tra loro
- [ ] Il Mediator ha un'interfaccia astratta che permette implementazioni diverse
- [ ] I Colleague hanno un riferimento solo al Mediator e non ad altri Colleague
- [ ] Il Mediator non e un God Object: ha responsabilita limitate e ben definite
- [ ] La logica di coordinamento e centralizzata nel Mediator, non distribuita nei Colleague
- [ ] I Colleague sono riutilizzabili in contesti diversi con diversi Mediator
- [ ] Le notifiche dai Colleague al Mediator seguono un protocollo chiaro e documentato
- [ ] Se il Mediator diventa troppo complesso, viene suddiviso in mediatori piu piccoli

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[open-closed-principle|Open Closed Principle]] | IMPLEMENTS | mediator incapsula comportamenti variabili, permettendo estensioni senza modifiche |
| [[switch-polymorphism|Switch Statements / Polymorphism]] | IMPLEMENTS | mediator sostituisce logiche condizionali con polimorfismo |
| [[observer|Observer]] | RELATED_TO | Mediator può usare Observer per notificare i Colleague |
| [Observer](observer.md) | implementa | Mediator puo usare Observer internamente per gestire le notifiche dai Colleague |
| Facade | simile | Facade semplifica l'interfaccia di un sottosistema, Mediator coordina le interazioni tra oggetti |
| [Command](command.md) | si combina | Command puo incapsulare le richieste che il Mediator invia ai Colleague |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | 5.5 | 273-282 | Pattern description, structure, and consequences |
| Design Patterns (GoF) | 5.5 | 280-282 | Sample code: DialogDirector, ListBox, EntryField |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
