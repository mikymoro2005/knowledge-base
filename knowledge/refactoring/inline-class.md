---
---

# Inline Class

> **Categoria**: refactoring
> **Priorita**: MEDIUM
> **ID Grafo**: `refactoring-inline-class`

---

## Descrizione

Una classe non sta facendo abbastanza per giustificare la sua esistenza. Sposta tutte le sue caratteristiche (campi e metodi) in un'altra classe ed elimina la classe originale. E l'operazione inversa di Extract Class e corregge l'odore di Lazy Class (classe pigra).

## Quando usarlo

- Una classe ha pochi campi e pochi metodi, e la sua responsabilita potrebbe essere assorbita da un'altra classe.
- Dopo vari refactoring (Extract Class, Move Method), una classe e rimasta con pochissimo comportamento.
- Una classe esiste solo come "container" ma non aggiunge valore semantico.
- La classe viene usata da un solo chiamante e la separazione non e piu giustificata.
- La classe e diventata un semplice "wrapper" senza logica aggiuntiva.

## Quando NON usarlo

- La classe rappresenta un concetto di dominio distinto che merita di esistere, anche se piccolo.
- La classe e parte di un'interfaccia pubblica e inlinearla sarebbe un breaking change.
- La classe ha un comportamento che potrebbe essere esteso in futuro (prepararsi all'estensione).
- La separazione e ancora utile per ragioni di testabilita o chiarezza.
- La classe e utilizzata da piu classi client, e inlinearla creerebbe duplicazione.

## Vantaggi

- Riduce il numero di classi, semplificando la navigazione del codice.
- Elimina classi "pigre" che non giustificano la loro esistenza.
- Riduce l'indirezione non necessaria e il numero di deleghe.
- Semplifica la gerarchia di classi e le relazioni di composizione.
- Elimina la necessita di tenere aggiornato un file/classe inutili.

## Svantaggi

- Puo aumentare la dimensione della classe target, riducendone la coesione.
- Rischio di ricreare una classe troppo grande (lunga) se si inlineano troppe classi.
- Rimuove un confine concettuale che potrebbe essere necessario in futuro.
- Puo rendere meno chiaro cosa appartiene a quale responsabilita.
- Elimina un punto di estensione: creare una nuova classe e piu costoso che inlinearla.

## Regole

1. Identificare la classe target in cui spostare tutti i campi e metodi della classe da inlineare.
2. Spostare tutti i campi dalla classe da eliminare alla classe target.
3. Spostare tutti i metodi, verificando che i riferimenti siano corretti.
4. Ridurre i metodi della classe da eliminare a semplici deleghe alla classe target, se necessario.
5. Aggiornare tutti i riferimenti alla classe da eliminare per puntare alla classe target.
6. Eliminare la classe originale.
7. Compilare e testare.

## Best Practices

- Verificare che la classe da inlineare non abbia comportamenti che la classe target non puo esprimere concettualmente.
- Iniziare spostando i campi, poi i metodi che li usano.
- Se la classe da inlineare ha relazioni con altre classi, assicurarsi che la classe target possa gestirle.
- Dopo l'inlining, valutare se i campi e metodi spostati sono coerenti con la responsabilita della classe target.
- Considerare di rinominare la classe target se la nuova responsabilita e diversa dall'originale.

## Errori comuni

- Inlineare una classe che e utilizzata da piu classi, creando duplicazione di codice.
- Non aggiornare tutti i riferimenti, lasciando il codice con import o costrutti che non compilano.
- Spostare metodi nella classe target che introducono dipendenze improprie (Feature Envy).
- Inlineare una classe che dovrebbe invece essere eliminata perche il suo comportamento e obsoleto.
- Dimenticare di testare le interazioni tra i metodi spostati e quelli esistenti nella classe target.

## Esempi

### ✅ Buon esempio

```java
// PRIMA: Lazy Class -- `PhoneNumber` non aggiunge abbastanza valore
public class Customer {
    private String name;
    private PhoneNumber phone;

    public String getFormattedPhone() {
        return phone.format();
    }
}

public class PhoneNumber {
    private String number;

    public String format() {
        return number.replaceAll("(\\d{3})(\\d{3})(\\d{4})", "($1) $2-$3");
    }
}

// DOPO: PhoneNumber inlineato in Customer
public class Customer {
    private String name;
    private String phoneNumber;

    public String getFormattedPhone() {
        return phoneNumber.replaceAll("(\\d{3})(\\d{3})(\\d{4})", "($1) $2-$3");
    }
}
```

`PhoneNumber` era una classe pigra che wrappava una stringa con un singolo metodo di formattazione. Il suo comportamento e stato inlineato in `Customer`, eliminando la classe inutile e riducendo l'indirezione. Se in futuro la formattazione del telefono diventasse piu complessa, si potrebbe rieseguire Extract Class.

### ❌ Cattivo esempio

```java
// ERRATO: inlineare una classe che rappresenta un concetto di dominio valido
public class Order {
    private String orderId;
    private Address shippingAddress;
    private Address billingAddress;

    public void ship() {
        System.out.println("Spedizione a: " + shippingAddress.getFullAddress());
    }

    public void bill() {
        System.out.println("Fattura a: " + billingAddress.getFullAddress());
    }
}

public class Address {
    private String street;
    private String city;
    private String zipCode;

    public String getFullAddress() {
        return street + ", " + city + " " + zipCode;
    }
}

// ERRATO: inlining di Address in Order
public class Order {
    private String orderId;
    private String shippingStreet;
    private String shippingCity;
    private String shippingZipCode;
    private String billingStreet;
    private String billingCity;
    private String billingZipCode;

    public void ship() {
        System.out.println("Spedizione a: " + shippingStreet + ", " + shippingCity + " " + shippingZipCode);
    }

    public void bill() {
        System.out.println("Fattura a: " + billingStreet + ", " + billingCity + " " + billingZipCode);
    }

    // Se serve formattazione diversa, bisogna duplicare la logica
    public String getShippingAddressFormatted() {
        return shippingStreet + ", " + shippingCity + " " + shippingZipCode;
    }

    public String getBillingAddressFormatted() {
        return billingStreet + ", " + billingCity + " " + billingZipCode;
    }
}
```

`Address` e un concetto di dominio valido e riutilizzato in piu punti (shipping e billing). Inlinearlo in `Order` duplica i campi, rende il codice meno leggibile e rimuove un'astrazione utile. Ogni volta che serve un indirizzo formattato, la logica deve essere duplicata. L'inlining ha peggiorato la situazione invece di migliorarla.

## Checklist

- [ ] La classe da eliminare ha pochissimo comportamento (Lazy Class).
- [ ] La classe da eliminare e usata da un solo chiamante (o da pochi).
- [ ] Tutti i campi sono stati spostati nella classe target.
- [ ] Tutti i metodi sono stati spostati o riscritti nella classe target.
- [ ] Tutti i riferimenti alla classe eliminata sono stati aggiornati.
- [ ] La classe target non e diventata troppo grande o meno coesa.
- [ ] I test passano dopo l'inlining.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[extract-class|Extract Class]] | opposto | Inline Class e l'operazione inversa di Extract Class |
| [[inline-method|Inline Method]] | analogo | Stessa logica applicata a livello di metodo |
| [[hide-delegate|Hide Delegate]] | alternativo | Se la classe non e pigra ma ha solo troppi metodi di delega, nasconderli meglio |
| [[move-method|Move Method]] | complementare | Spostare i metodi della classe da eliminare nella classe target |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler, 2nd ed.) | 7 | p.186 | Moving Features -- Inline Class |
| Clean Code (Martin) | 17 | p.292 | G25: Replace Magic Numbers, discussione su Lazy Class |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
