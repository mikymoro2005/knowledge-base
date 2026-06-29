---
dg-publish: true
graph-id: "move-method"
category: "refactoring"
tags: [refactoring, refactoring]
created: 2026-06-29
---

# Move Method

> **Categoria**: refactoring
> **Priorita**: HIGH
> **ID Grafo**: `refactoring-move-method`

---

## Descrizione

Sposta un metodo nella classe in cui utilizza piu caratteristiche (campi o metodi). Se un metodo usa piu elementi di un'altra classe rispetto alla propria, dovrebbe vivere in quella classe. Questo refactoring corregge l'odore di Feature Envy e migliora la coesione tra classi.

## Quando usarlo

- Un metodo usa piu caratteristiche (campi/metodi) di un'altra classe che della propria (Feature Envy).
- Il metodo e referenziato da un'altra classe piu spesso che dalla propria.
- Dopo Extract Method, il metodo estratto naturale dovrebbe stare in un'altra classe.
- Un metodo nella classe A riceve un parametro di tipo B e usa principalmente metodi di B.
- Si vuole migliorare la coesione e ridurre l'accoppiamento tra classi.

## Quando NON usarlo

- Il metodo e polimorfico e spostarlo romperebbe l'ereditarieta.
- Il metodo accede a campi privati della classe sorgente che non possono essere esposti o spostati.
- Lo spostamento introdurrebbe una dipendenza circolare tra classi.
- Il metodo usa equamente caratteristiche di entrambe le classi (in questo caso, valutare se il metodo dovrebbe stare in una terza classe o se la decomposizione delle classi e sbagliata).
- Il metodo fa parte dell'interfaccia pubblica della classe e spostarlo sarebbe un breaking change per i client.

## Vantaggi

- Riduce il Feature Envy, migliorando la distribuzione delle responsabilita.
- Aumenta la coesione: ogni classe ha metodi che operano sui propri dati.
- Riduce l'accoppiamento: la classe sorgente perde una dipendenza dalla classe target.
- Migliora la leggibilita: i metodi sono dove appartengono logicamente.
- Prepara il terreno per ulteriori refactoring come Extract Class.

## Svantaggi

- Puo aumentare l'accoppiamento se la classe sorgente deve ora chiamare un metodo sulla classe target.
- Se il metodo usa caratteristiche di entrambe le classi, lo spostamento potrebbe peggiorare la situazione.
- Richiede di aggiornare tutti i chiamanti del metodo.
- Puo violare l'incapsulamento se il metodo accedeva a dati privati della classe sorgente.
- Potrebbe richiedere di rendere pubblici campi che prima erano privati.

## Regole

1. Esaminare tutte le caratteristiche (campi e metodi) usate dal metodo sulla classe sorgente vs. la classe target.
2. Verificare che il metodo non sia sovrascritto da sottoclassi (se lo e, spostarlo richiede piu attenzione).
3. Dichiarare il metodo nella classe target con la stessa o piu ampia visibilita.
4. Copiare il codice nella classe target, adattando i riferimenti ai campi.
5. Nella classe sorgente, sostituire il corpo del metodo originale con una delega alla classe target, oppure rimuoverlo aggiornando tutti i chiamanti.
6. Compilare e testare dopo ogni passo.

## Best Practices

- Iniziare con metodi piccoli e ben isolati per prendere confidenza con lo spostamento.
- Dopo lo spostamento, verificare che il metodo nella classe sorgente non sia piu necessario come delega.
- Se il metodo usa dati dalla classe sorgente, passarli come parametri piuttosto che esporre campi privati.
- Considerare di spostare anche i metodi correlati che usano gli stessi dati.
- Usare l'IDE per il refactoring automatico di Move Method.

## Errori comuni

- Spostare un metodo polimorfico senza considerare l'impatto sulle sottoclassi.
- Non aggiornare tutti i chiamanti, lasciando il codice rotto.
- Creare una dipendenza circolare: la classe sorgente chiama la classe target che chiama la classe sorgente.
- Esporre troppi campi privati della classe sorgente per far funzionare il metodo nella classe target.
- Lasciare il metodo originale come delega quando tutti i chiamanti potrebbero essere aggiornati direttamente.

## Esempi

### ✅ Buon esempio

```java
// PRIMA: Feature Envy -- OrderReport usa principalmente metodi di Order
public class OrderReport {
    private Order order;

    public String generateSummary() {
        StringBuilder sb = new StringBuilder();
        sb.append("Ordine #").append(order.getId()).append("\n");
        sb.append("Cliente: ").append(order.getCustomerName()).append("\n");
        sb.append("Articoli:\n");
        for (Item item : order.getItems()) {
            sb.append("  - ").append(item.getName())
              .append(" x").append(item.getQuantity())
              .append(": ").append(item.getPrice()).append("\n");
        }
        sb.append("Totale: ").append(order.calculateTotal());
        return sb.toString();
    }
}

// DOPO: il metodo vive dove appartiene
public class Order {
    private String customerName;
    private List<Item> items;

    public String generateSummary() {
        StringBuilder sb = new StringBuilder();
        sb.append("Ordine #").append(getId()).append("\n");
        sb.append("Cliente: ").append(getCustomerName()).append("\n");
        sb.append("Articoli:\n");
        for (Item item : getItems()) {
            sb.append("  - ").append(item.getName())
              .append(" x").append(item.getQuantity())
              .append(": ").append(item.getPrice()).append("\n");
        }
        sb.append("Totale: ").append(calculateTotal());
        return sb.toString();
    }
}

public class OrderReport {
    private Order order;

    public String generateSummary() {
        return order.generateSummary();
    }
}
```

Il metodo `generateSummary` usava quasi esclusivamente caratteristiche di `Order`. Spostandolo in `Order`, la coesione migliora. `OrderReport` ora delega semplicemente, e potrebbe essere eliminato se non serve ad altro.

### ❌ Cattivo esempio

```java
// ERRATO: spostamento che crea dipendenza circolare
public class Customer {
    private String name;
    private Address address;

    // Dopo Move Method, Customer dipende da Order e Order da Customer
    public void sendOrderConfirmation(Order order) {
        String message = "Ciao " + name + ", il tuo ordine #" + order.getId() + " e stato confermato";
        emailService.send(address.getEmail(), message);
    }
}

public class Order {
    private Customer customer;
    private List<Item> items;

    // Ordine chiama Customer che chiama Order
    public void confirm() {
        customer.sendOrderConfirmation(this);
    }
}
```

Lo spostamento di `sendOrderConfirmation` in `Customer` crea una dipendenza circolare: `Order` chiama `Customer.sendOrderConfirmation(this)`, che usa `order.getId()`. Meglio lasciare il metodo in una classe separata `NotificationService` o mantenerlo in `Order` con la dipendenza solo verso `Customer`.

## Checklist

- [ ] Il metodo usa piu caratteristiche della classe target che della propria.
- [ ] Il metodo non e polimorfico (nessuna sottoclasse lo sovrascrive).
- [ ] Il metodo e stato dichiarato nella classe target.
- [ ] Il codice nella classe target compila e i riferimenti sono corretti.
- [ ] Tutti i chiamanti sono stati aggiornati.
- [ ] La classe sorgente non ha dipendenze circolari con la classe target.
- [ ] I test passano.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[extract-method|Extract Method]] | propedeutico | Spesso si estrae un metodo prima di spostarlo |
| [[move-field|Move Field]] | complementare | Spostare anche i campi correlati al metodo |
| [[extract-class|Extract Class]] | alternativa | Se un gruppo di metodi ha Feature Envy verso la stessa classe |
| [[hide-delegate|Hide Delegate]] | complementare | Dopo lo spostamento, nascondere la delega ai client |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler, 2nd ed.) | 7 | p.170 | Moving Features -- Move Method |
| Clean Code (Martin) | 3 | p.46-47 | Feature Envy come odore del codice |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
