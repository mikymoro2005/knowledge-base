---
---

# Big Refactorings

> **Categoria**: refactoring
> **Priorita**: MEDIUM
> **ID Grafo**: `refactoring-big-refactorings`

---

## Descrizione

Quattro trasformazioni su larga scala che richiedono settimane o mesi di lavoro incrementale: Tease Apart Inheritance (separare gerarchie intrecciate), Convert Procedural Design to Objects (trasformare codice procedurale in orientato agli oggetti), Separate Domain from Presentation (separare logica di business dall'interfaccia utente), e Extract Hierarchy (estrarre una gerarchia da una classe con troppi condizionali). A differenza dei refactoring piccoli, questi richiedono pianificazione, coordinazione e un approccio incrementale con checkpoint frequenti.

## Quando usarlo

- **Tease Apart Inheritance**: una gerarchia di classi fa due lavori contemporaneamente (es. classi che variano per tipo E per piattaforma)
- **Convert Procedural Design to Objects**: codice con dati separati dalla logica (es. classi record + classi "manager" statiche con switch)
- **Separate Domain from Presentation**: classi GUI (Swing, JavaFX, JSP) contengono logica di business mescolata alla presentazione
- **Extract Hierarchy**: una classe ha troppi condizionali basati su un type code, rendendo il codice ingestibile
- Quando il debito tecnico accumulato impedisce di aggiungere nuove funzionalita

## Quando NON usarlo

- Quando il software e prossimo alla dismissione
- Quando il team non ha il supporto della direzione per un investimento di settimane/mesi
- Quando non ci sono test adeguati per garantire che il comportamento non cambi
- Quando si puo ottenere lo stesso risultato con refactoring piccoli e progressivi
- In codice che verra riscritto da zero a breve

## Vantaggi

- Migliora radicalmente la manutenibilita del codice a lungo termine
- Rimuove barriere architetturali che impediscono l'aggiunta di nuove funzionalita
- Riduce il costo di ogni futura modifica
- Allinea l'architettura del codice al dominio del problema
- Rende il team piu produttivo nel medio-lungo periodo

## Svantaggi

- Richiede investimento significativo di tempo senza produrre nuove funzionalita visibili
- Rischio di regressione su larga scala
- Difficile da vendere agli stakeholder (business value non immediato)
- Puo introdurre instabilita durante il periodo di transizione
- Richiede coordinazione tra piu sviluppatori e branch

## Regole

1. **Mai fare big refactoring senza una solida suite di test**: ogni passo deve essere verificabile
2. **Procedere incrementalmente**: ogni giorno deve finire con codice funzionante (non ci si puo permettere codebase rotta per settimane)
3. **Utilizzare i piccoli refactoring come mattoni**: ogni big refactoring e composto da dozzine di piccoli refactoring
4. **Non mescolare big refactoring con nuove funzionalita**: fare prima il refactoring, poi aggiungere funzionalita
5. **Avere un chiaro criterio di completamento**: sapere quando fermarsi

## Best Practices

- Dedicare il 10-20% del tempo del team al refactoring continuo per evitare di arrivare a big refactoring
- Creare un branch dedicato per il big refactoring se il team e abbastanza grande
- Documentare l'architettura target prima di iniziare
- Eseguire integration tests frequenti (CI/CD) per rilevare regressioni
- Coinvolgere tutto il team: il big refactoring e un'impresa collettiva

## Errori comuni

- Tentare di riscrivere tutto da zero invece di rifattorizzare incrementalmente
- Non avere test sufficienti e procedere "al buio"
- Lasciare il codebase in uno stato instabile per troppo tempo
- Non avere un chiaro target architetturale, rifattorizzando senza direzione
- Confondere "big refactoring" con "riscrittura totale" (sono approcci diversi)
- Non comunicare con gli stakeholder, creando aspettative errate sul time-to-market

## Esempi

### Tease Apart Inheritance

```java
// Prima: gerarchia intrecciata (ogni nuova piattaforma richiede nuove classi per ogni tipo)
public abstract class Shape {}
public class VectorShape extends Shape {}
public class RasterShape extends Shape {}
public class VectorCircle extends VectorShape {}
public class RasterCircle extends RasterShape {}

// Dopo: due gerarchie separate con delega
public interface Renderer {
    void drawCircle(Point center, int radius);
    void drawSquare(Point topLeft, int side);
}

public abstract class Shape {
    protected Renderer renderer;
    // logica comune delle forme
}

public class Circle extends Shape {
    public void draw() {
        renderer.drawCircle(this.center, this.radius);
    }
}
```

### Separate Domain from Presentation

```java
// Prima: logica di business nella GUI
public class InvoiceWindow extends JFrame {
    private JTextField totalField;
    private JButton calculateButton;

    public InvoiceWindow() {
        calculateButton.addActionListener(e -> {
            double subtotal = Double.parseDouble(subtotalField.getText());
            double tax = subtotal * 0.22;
            double total = subtotal + tax;
            totalField.setText(String.format("%.2f", total));
        });
    }
}

// Dopo: dominio separato dalla presentazione
public class Invoice {
    private List<LineItem> items;

    public double calculateTotal() {
        double subtotal = items.stream()
            .mapToDouble(LineItem::getAmount)
            .sum();
        double tax = subtotal * 0.22;
        return subtotal + tax;
    }
}

public class InvoiceWindow extends JFrame {
    private Invoice invoice;
    private JTextField totalField;

    public InvoiceWindow(Invoice invoice) {
        this.invoice = invoice;
        calculateButton.addActionListener(e -> {
            totalField.setText(String.format("%.2f", invoice.calculateTotal()));
        });
    }
}
```

### Extract Hierarchy

```java
// Prima: una classe che fa tutto con condizionali sul tipo
public class Vehicle {
    private String type; // "car", "truck", "motorcycle"
    private int wheels;
    private double maxSpeed;
    private double cargoCapacity;

    public double getMaxSpeed() {
        if ("car".equals(type)) return maxSpeed;
        if ("truck".equals(type)) return maxSpeed * 0.8;
        if ("motorcycle".equals(type)) return maxSpeed * 1.2;
        throw new IllegalArgumentException();
    }

    public double getCargoCapacity() {
        if ("car".equals(type)) return 500;
        if ("truck".equals(type)) return cargoCapacity;
        if ("motorcycle".equals(type)) return 50;
        throw new IllegalArgumentException();
    }
}

// Dopo: gerarchia con polimorfismo
public abstract class Vehicle {
    public abstract double getMaxSpeed();
    public abstract double getCargoCapacity();
}

public class Car extends Vehicle {
    private double maxSpeed;
    public double getMaxSpeed() { return maxSpeed; }
    public double getCargoCapacity() { return 500; }
}

public class Truck extends Vehicle {
    private double maxSpeed;
    private double cargoCapacity;
    public double getMaxSpeed() { return maxSpeed * 0.8; }
    public double getCargoCapacity() { return cargoCapacity; }
}

public class Motorcycle extends Vehicle {
    private double maxSpeed;
    public double getMaxSpeed() { return maxSpeed * 1.2; }
    public double getCargoCapacity() { return 50; }
}
```

## Checklist

- [ ] Identificata la necessita di un big refactoring (costo delle modifiche cresce esponenzialmente)
- [ ] Suite di test completa esistente (o creata prima di iniziare)
- [ ] Architettura target documentata e condivisa dal team
- [ ] Piano incrementale con checkpoint giornalieri di codice funzionante
- [ ] Nessuna nuova funzionalita pianificata durante il periodo di refactoring
- [ ] CI/CD configurato per eseguire test completi a ogni commit
- [ ] Team allineato sugli obiettivi e sui criteri di completamento
- [ ] Comunicazione con gli stakeholder sulle tempistiche e sull'impatto

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[replace-conditional-with-polymorphism|Replace Conditional with Polymorphism]] | building-block | Usato in Extract Hierarchy e Tease Apart Inheritance |
| [[extract-class|Extract Class]] | building-block | Separa responsabilita in classi distinte |
| [[separate-domain-from-presentation|Separate Domain from Presentation]] | specific | Pattern architetturale MVC/MVP/MVVM |
| [[extract-hierarchy|Extract Hierarchy]] | specific | Big refactoring per estrarre gerarchia |
| [[tease-apart-inheritance|Tease Apart Inheritance]] | specific | Big refactoring per separare gerarchie intrecciate |
| [[convert-procedural-design-to-objects|Convert Procedural Design to Objects]] | specific | Big refactoring per OO |
| [[composition-over-inheritance|Composition Over Inheritance]] | related | Principio guida per molte trasformazioni |
| [[single-responsibility-principle|Single Responsibility Principle]] | related | Principio guida per Separate Domain from Presentation |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler, 2nd ed.) | 12 | -- | Big Refactorings |
| Refactoring (Fowler, 1st ed.) | 12 | -- | Big Refactorings |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
