---
dg-publish: true
graph-id: "extract-class"
category: "refactoring"
tags: [refactoring, clean-code, refactoring-(fowler)]
created: 2026-06-29
---

# Extract Class

> **Categoria**: refactoring
> **Priorita**: HIGH
> **ID Grafo**: `refactoring-extract-class`

---

## Descrizione

Una classe sta facendo lavoro che dovrebbe essere fatto da due classi separate. Crea una nuova classe e sposta i campi e i metodi rilevanti dalla classe originale a quella nuova. Questo refactoring e l'equivalente a livello di classe di Extract Method: suddivide una classe che viola il Single Responsibility Principle in classi piu piccole e coese.

## Quando usarlo

- La classe viola SRP: ha piu di una ragione per cambiare.
- Ci sono sottogruppi di campi e metodi che vengono sempre usati insieme.
- La classe ha troppi campi o troppi metodi (oltre 20-30 e un campanello d'allarme).
- Alcuni metodi della classe non usano tutti i suoi campi.
- La classe e difficile da testare perche ha troppe dipendenze.
- Si identificano concetti distinti all'interno della stessa classe (es. dati di contatto mescolati con dati di pagamento).

## Quando NON usarlo

- La classe e gia piccola e coesa: estrarre ulteriormente aggiungerebbe complessita inutile.
- L'estrazione introdurrebbe accoppiamento eccessivo tra la classe originale e quella estratta.
- La classe gestisce uno stato condiviso che deve rimanere atomico.
- Si potrebbe risolvere con una semplice estrazione di metodo (preferire Extract Method prima).
- Durante sviluppo esplorativo in cui la struttura delle responsabilita non e ancora chiara.

## Vantaggi

- Riduce la complessita di ciascuna classe, rendendola piu facile da capire e mantenere.
- Migliora la testabilita: classi piccole e focalizzate hanno meno dipendenze.
- Rende esplicite le relazioni tra concetti che prima erano impliciti.
- Facilita il riuso: la classe estratta puo essere utilizzata indipendentemente.
- Rende il sistema piu resiliente ai cambiamenti: modifiche a una responsabilita non impattano le altre.

## Svantaggi

- Aumenta il numero totale di classi nel sistema, che puo rendere la navigazione piu complessa.
- Richiede una buona conoscenza del dominio per identificare i confini corretti tra le classi.
- Puo introdurre complessita nelle relazioni (delegazione, composizione) se non fatto con cura.
- Se la separazione e sbagliata, puo portare a Feature Envy (la classe originale usa troppi metodi della classe estratta).

## Regole

1. Una classe deve avere una sola ragione per cambiare (SRP) -- prima di estrarre, identificare le ragioni di cambiamento.
2. Le variabili d'istanza in una classe devono essere usate da tutti i suoi metodi -- se non lo sono, candidate per l'estrazione.
3. La classe estratta non deve diventare un contenitore per metodi che non si sa dove mettere.
4. La classe originale dovrebbe idealmente delegare alla classe estratta, non esporne i dettagli interni.
5. Mantenere alta la coesione: tutto cio che e nella classe estratta dovrebbe servire al suo scopo.

## Best Practices

- Identificare prima le "responsabilita" della classe: una responsabilita e un insieme di comportamenti che cambiano insieme.
- Cercare raggruppamenti naturali: se variabili `name`, `email`, `phone` appaiono sempre insieme, probabilmente formano un concetto (es. `ContactInfo`).
- Preferire composizione su ereditarieta per collegare la classe originale e quella estratta.
- Dopo l'estrazione, verificare che la classe originale non abbia perso la sua identita concettuale.
- Testare prima di estrarre: i test esistenti sono la rete di sicurezza per il refactoring.
- Un buon nome per la nuova classe e spesso un sostantivo che esiste gia nel linguaggio del dominio.

## Errori comuni

- Estrarre troppa roba e ritrovarsi con una classe originale che e solo un contenitore vuoto senza comportamenti.
- Creare classi "helper" o "util" senza una responsabilita di dominio chiara.
- Estrarre classi che richiedono parametri di costruzione dalla classe originale (dipendenza circolare).
- Non aggiornare i riferimenti esterni alla classe originale quando questi dovrebbero puntare alla classe estratta.
- Dimenticare di rendere private le variabili nella classe estratta.

## Esempi

### ✅ Buon esempio

```java
// PRIMA: una classe che fa troppo
public class Employee {
    private String name;
    private String email;
    private String phone;
    private double hourlyRate;
    private double hoursWorked;
    private double taxRate;
    private String bankAccount;
    private String departmentCode;
    private String officeLocation;

    public void sendEmail(String message) { /* usa email */ }
    public void sendSms(String message) { /* usa phone */ }
    public double calculatePay() { return hourlyRate * hoursWorked * (1 - taxRate); }
    public void processPayroll() { /* usa bankAccount */ }
    public String getDepartmentName() { /* usa departmentCode */ }
    public boolean isInOffice() { /* usa officeLocation */ }
}

// DOPO: ogni classe ha una singola responsabilita
public class Employee {
    private String name;
    private ContactInfo contactInfo;
    private Compensation compensation;

    public void sendEmail(String message) {
        contactInfo.sendEmail(message);
    }

    public double calculatePay() {
        return compensation.calculatePay();
    }
}

public class ContactInfo {
    private String email;
    private String phone;

    public void sendEmail(String message) { /* ... */ }
    public void sendSms(String message) { /* ... */ }
}

public class Compensation {
    private double hourlyRate;
    private double hoursWorked;
    private double taxRate;
    private String bankAccount;

    public double calculatePay() {
        return hourlyRate * hoursWorked * (1 - taxRate);
    }
}
```

La classe `Employee` originale aveva tre ragioni per cambiare (policy contatto, policy pagamento, struttura organizzativa). Dopo l'estrazione, `Employee` orchestra le tre responsabilita delegando a classi specializzate. Ogni classe ha alta coesione e un singolo scopo.

### ❌ Cattivo esempio

```java
// ERRATO: classe estratta male, nome generico, accoppiamento improprio
public class Order {
    private List<Item> items;
    private Customer customer;
    private Payment payment;
    private Shipping shipping;
    private InvoiceGenerator invoiceGenerator;

    public double calculateTotal() {
        return items.stream().mapToDouble(Item::getPrice).sum()
             + shipping.getCost()
             - payment.getDiscount();
    }

    public void process() {
        payment.charge(invoiceGenerator); // La classe estratta riceve se stessa!
        shipping.ship(items);
    }
}

public class InvoiceGenerator {
    public void generate(Order order) { // Dipendenza dalla classe originale
        // genera fattura
    }
}
```

L'estrazione di `InvoiceGenerator` non ha migliorato la situazione: `Order` e ancora troppo grande, e `InvoiceGenerator` e accoppiato a `Order` (dipendenza circolare implicita). Inoltre, il calcolo del totale mescola logiche che dovrebbero stare in classi separate. L'estrazione e stata meccanica senza una reale identificazione delle responsabilita.

## Checklist

- [ ] La classe originale viola SRP (ha piu di una ragione per cambiare).
- [ ] Ci sono gruppi di variabili che vengono usati sempre insieme ma non con le altre.
- [ ] La nuova classe ha un nome che esprime chiaramente la sua responsabilita.
- [ ] La nuova classe ha alta coesione interna (tutti i metodi usano tutte le variabili).
- [ ] La classe originale e piu piccola e piu focalizzata dopo l'estrazione.
- [ ] La classe originale delega senza esporre dettagli interni della classe estratta.
- [ ] I test esistenti passano ancora.
- [ ] La classe estratta e testabile indipendentemente.

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[extract-method|Extract Method]] | propedeutico | Prova Extract Method prima; se il metodo ha troppi parametri, passa a Extract Class |
| [[inline-class|Inline Class]] | opposto | Inline Class e l'operazione inversa di Extract Class |
| [[move-method|Move Method]] | complementare | Dopo l'estrazione, spostare metodi nella classe giusta |
| [[hide-delegate|Hide Delegate]] | complementare | Nascondere la classe estratta ai chiamanti esterni |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler, 2nd ed.) | 7 | p.176 | Moving Features -- Extract Class |
| Clean Code (Martin) | 10 | p.135-146 | SRP per classi, coesione, organizzazione |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
