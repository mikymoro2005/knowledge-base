---
dg-publish: true
graph-id: "switch-polymorphism"
category: "principle"
tags: [principle, clean-code, refactoring-(fowler)]
created: 2026-06-29
---

# Switch/Polymorphism

> **Categoria**: principle
> **Priorità**: HIGH
> **ID Grafo**: `switch-polymorphism`

---

## Descrizione

Le istruzioni `switch` (e i costrutti `if/else if` equivalenti) fanno sempre N cose e violano sia il Principio di Singola Responsabilita (SRP) che il Principio di Apertura/Chiusura (OCP). La soluzione e seppellire lo switch in una Abstract Factory, creare oggetti polimorfici e smistare il comportamento attraverso un interfaccia. Le istruzioni switch sono tollerabili solo se: appaiono una volta sola, creano oggetti polimorfici e sono nascoste dietro l'ereditarieta.

## Quando usarlo

- Quando si identifica uno switch/case o if/else if che discrimina sul tipo di un oggetto
- In refactoring di codice legacy con catene di if/else if sul tipo di un enumerativo
- Quando nuovi tipi vengono aggiunti frequentemente e si vuole rispettare OCP
- Per eliminare duplicazione in logiche condizionali che appaiono in piu punti del codice
- In Domain-Driven Design per modellare comportamenti diversi con Value Object polimorfici

## Quando NON usarlo

- Quando lo switch e su valori primitivi non polimorfici (es. enum stato macchina a stati finiti che non varia)
- Quando il numero di casi e stabile e non e destinato a crescere (es. giorni della settimana)
- In linguaggi che non supportano polimorfismo
- Quando la logica di dispatch e semplice e non cambia mai
- Per pattern matching funzionale dove la chiusura al cambiamento e accettabile
- Quando si lavora con gerarchie di classi gia esistenti che non possono essere modificate

## Vantaggi

- Rispetta SRP: ogni classe ha una sola responsabilita
- Rispetta OCP: nuove funzionalita si aggiungono senza modificare codice esistente
- Elimina duplicazione di logica switch in tutto il codice base
- Migliore testabilita: ogni variante puo essere testata indipendentemente
- Piu facile da estendere: aggiungere un nuovo tipo non richiede modifiche ai consumatori
- Incapsula comportamenti diversi in classi separate e coese

## Svantaggi

- Aumenta il numero di classi nel sistema (complessita strutturale)
- Richiede la creazione di una gerarchia di classi o interfacce
- Puo essere eccessivo per logiche condizionali semplici e stabili
- La factory deve comunque contenere uno switch per creare gli oggetti
- Rischio di over-engineering per casi molto semplici
- Difficile da applicare in codebase con vincoli architetturali stringenti

## Regole

1. Le istruzioni switch sono tollerabili solo se: appaiono UNA volta, creano oggetti polimorfici e sono nascoste dietro l'ereditarieta
2. Se vedi uno switch in piu di un punto del codice base, e tempo di rifattorizzare con polimorfismo
3. La factory che contiene lo switch deve essere l'unico punto dove i tipi sono enumerati
4. Usare polimorfismo invece di if/else o switch/case per comportamenti che variano per tipo
5. Lo switch tollerabile e quello che si trova in un Abstract Factory o Factory Method
6. Non permettere a switch di propagarsi oltre la factory layer

## Best Practices

- Identificare pattern switch duplicati come candidati per refactoring polimorfico
- Creare interfacce chiare e minime per il comportamento polimorfico
- Posizionare la factory in un punto centrale e ben visibile dell'architettura
- Preferire l'iniezione di dipendenze per varianti che hanno dipendenze diverse
- Usare il pattern Strategy quando il polimorfismo e su un singolo comportamento
- Valutare l'uso di Visitor quando si deve aggiungere comportamento a gerarchie esistenti
- Documentare la gerarchia polimorfica e la factory in modo chiaro

## Errori comuni

- Avere switch identici in piu punti del codice invece di centralizzarli in una factory
- Lasciare switch sparsi nel codice anche dopo aver introdotto il polimorfismo
- Creare gerarchie di classi troppo profonde o complesse
- Dimenticare di chiudere il sistema: nuovi tipi richiedono modifiche alla factory
- Usare `instanceof` in cascata come alternativa a switch (stesso problema)
- Introdurre dipendenze cicliche nella gerarchia polimorfica
- Non testare adeguatamente la factory e tutti i tipi polimorfici

## Esempi

### ✅ Buon esempio — Polimorfismo con Abstract Factory

```java
// Interfaccia polimorfica
public interface Employee {
    double calculatePay();
    String reportHours();
    void save();
}

// Implementazioni concrete
public class CommissionedEmployee implements Employee {
    private final double sales;
    private final double commissionRate;

    public CommissionedEmployee(double sales, double commissionRate) {
        this.sales = sales;
        this.commissionRate = commissionRate;
    }

    @Override
    public double calculatePay() {
        return sales * commissionRate;
    }

    @Override
    public String reportHours() {
        return "Commissioned: no fixed hours";
    }

    @Override
    public void save() {
        // persist commissioned employee
    }
}

public class HourlyEmployee implements Employee {
    private final double hoursWorked;
    private final double hourlyRate;

    public HourlyEmployee(double hoursWorked, double hourlyRate) {
        this.hoursWorked = hoursWorked;
        this.hourlyRate = hourlyRate;
    }

    @Override
    public double calculatePay() {
        return hoursWorked * hourlyRate;
    }

    @Override
    public String reportHours() {
        return "Hourly: " + hoursWorked + " hours";
    }

    @Override
    public void save() {
        // persist hourly employee
    }
}

public class SalariedEmployee implements Employee {
    private final double annualSalary;

    public SalariedEmployee(double annualSalary) {
        this.annualSalary = annualSalary;
    }

    @Override
    public double calculatePay() {
        return annualSalary / 12;
    }

    @Override
    public String reportHours() {
        return "Salaried: 40 hours/week";
    }

    @Override
    public void save() {
        // persist salaried employee
    }
}

// Abstract Factory — l'unico switch tollerabile
public class EmployeeFactory {

    public Employee createEmployee(EmployeeRecord record) {
        return switch (record.getType()) {
            case "COMMISSIONED" -> new CommissionedEmployee(
                record.getSales(), record.getCommissionRate()
            );
            case "HOURLY" -> new HourlyEmployee(
                record.getHoursWorked(), record.getHourlyRate()
            );
            case "SALARIED" -> new SalariedEmployee(
                record.getAnnualSalary()
            );
            default -> throw new IllegalArgumentException(
                "Unknown employee type: " + record.getType()
            );
        };
    }
}

// Client — usa polimorfismo senza conoscere i tipi concreti
public class PayrollService {
    private final EmployeeFactory employeeFactory;

    public PayrollService(EmployeeFactory employeeFactory) {
        this.employeeFactory = employeeFactory;
    }

    public void processPayroll(List<EmployeeRecord> records) {
        for (EmployeeRecord record : records) {
            Employee employee = employeeFactory.createEmployee(record);
            double pay = employee.calculatePay();
            String hours = employee.reportHours();
            employee.save();
            System.out.println("Pay: " + pay + " | Hours: " + hours);
        }
    }
}
```

Lo switch appare UNA volta nella factory. Ogni tipo di employee e una classe separata che rispetta SRP. Aggiungere un nuovo tipo (es. `InternEmployee`) richiede solo una nuova classe e un nuovo case nella factory. Nessun altro codice deve cambiare.

### ❌ Cattivo esempio — Switch sparsi nel codice

```java
public class PayrollService {

    public double calculatePay(String employeeType, EmployeeRecord record) {
        switch (employeeType) {
            case "COMMISSIONED":
                return record.getSales() * record.getCommissionRate();
            case "HOURLY":
                return record.getHoursWorked() * record.getHourlyRate();
            case "SALARIED":
                return record.getAnnualSalary() / 12;
            default:
                throw new IllegalArgumentException("Unknown type");
        }
    }

    public String reportHours(String employeeType, EmployeeRecord record) {
        switch (employeeType) {
            case "COMMISSIONED":
                return "Commissioned: no fixed hours";
            case "HOURLY":
                return "Hourly: " + record.getHoursWorked() + " hours";
            case "SALARIED":
                return "Salaried: 40 hours/week";
            default:
                throw new IllegalArgumentException("Unknown type");
        }
    }

    public void saveEmployee(String employeeType, EmployeeRecord record) {
        switch (employeeType) {
            case "COMMISSIONED":
                // save commissioned
                break;
            case "HOURLY":
                // save hourly
                break;
            case "SALARIED":
                // save salaried
                break;
            default:
                throw new IllegalArgumentException("Unknown type");
        }
    }
}
```

Tre switch identici in tre metodi diversi. Ogni nuovo tipo richiede modifiche in TUTTI e tre i punti. Il codice viola sia SRP (la classe fa troppo) che OCP (non e chiusa per modifiche). Altamente fragile.

## Checklist

- [ ] Ogni istruzione switch e nascosta in una factory o factory method?
- [ ] Lo switch appare in un solo punto del codice base?
- [ ] Nuovi tipi possono essere aggiunti senza modificare client esistenti?
- [ ] Ogni variante ha la propria classe che rispetta SRP?
- [ ] L'interfaccia polimorfica e minimale e coesa?
- [ ] La factory e testata per tutti i casi possibili?
- [ ] Non ci sono switch duplicati nel codice base?
- [ ] Il pattern non introduce over-engineering per casi semplici?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|SRP]] | violato da | Switch viola SRP perche fa N cose |
| [[open-closed-principle|OCP]] | violato da | Switch viola OCP perche richiede modifiche per nuove funzionalita |
| [[function-arguments|Function Arguments]] | correlato | Polimorfismo elimina flag booleani nei parametri |
| [[exceptions-over-error-codes|Exceptions Over Error Codes]] | correlato | Eliminare switch riduce anche error code enum |
| [[data-object-anti-symmetry|Data Object Anti-Symmetry]] | correlato | Polimorfismo e oggetti che espongono comportamento |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 3 | 37-39 | Switch statements violate SRP and OCP |
| Clean Code | 3 | 38 | Bury switch in an Abstract Factory |
| Clean Code | 3 | 39 | Switch tolerable only once, creating polymorphic objects |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
