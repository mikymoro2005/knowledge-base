---
---

# Single Responsibility Principle (SRP) — Actor Version

> **Categoria**: principle
> **Priorita**: CRITICAL
> **ID Grafo**: `srp-actors`

---

## Descrizione

L'SRP NON riguarda "una funzione fa una cosa sola". L'SRP architetturale afferma: "Un modulo dovrebbe essere responsabile verso uno, e un solo, attore." Esempio: la classe Employee con calculatePay() (attore CFO), reportHours() (attore COO/HR) e save() (attore CTO/DBA) viola l'SRP. Il problema e la duplicazione accidentale quando regularHours() e condiviso tra attori con esigenze divergenti. Soluzione: separare il codice per attore. L'SRP corrisponde al CCP (Common Closure Principle) a livello di componenti e all'Asse di Cambiamento a livello architetturale.

## Quando usarlo

- Quando una classe o modulo serve piu attori (stakeholder, ruoli, sistemi)
- Quando la stessa logica e usata da diversi attori con requisiti potenzialmente divergenti
- Quando si progettano componenti e si vuole identificare l'Asse di Cambiamento
- Quando si notano metodi che cambiano per ragioni diverse nella stessa classe
- Quando si verifica duplicazione accidentale di codice condiviso tra attori

## Quando NON usarlo

- Quando l'attore e uno solo e la separazione aumenterebbe la complessita senza beneficio
- Quando il codice e strettamente coeso e serve un unico scopo (es. utility matematiche)
- In contesti puramente funzionali dove non ci sono side effects tra attori diversi

## Vantaggi

- Elimina la duplicazione accidentale causata dalla condivisione di codice tra attori
- Riduce il rischio che una modifica per un attore rompa funzionalita per un altro attore
- Rende le classi piu piccole, focalizzate e facili da testare
- Allinea la struttura del codice con l'organizzazione del team (Conway's Law)
- Migliora la tracciabilita tra requisiti e implementazione

## Svantaggi

- Puo portare a molti file e classi piccole
- Rende piu complesso trovare dove e implementata una funzionalita cross-cutting
- Richiede una chiara identificazione degli attori all'inizio del progetto
- Puo essere applicato in modo troppo granulare e perdere di vista il quadro generale

## Regole

1. Un modulo deve essere responsabile verso uno e un solo attore
2. Se due attori diversi hanno esigenze diverse sulla stessa logica, la logica va separata
3. La duplicazione accidentale (codice apparentemente uguale ma con motivazioni diverse) e un sintomo di violazione SRP
4. Identificare gli attori non solo come utenti umani ma come qualsiasi fonte di cambiamento (attori sistemistici: CFO, COO, CTO)

## Best Practices

- Identificare gli attori chiedendosi: "Chi richiederebbe una modifica a questo metodo?"
- Separare metodi che servono attori diversi in classi diverse
- Usare classi Facade per fornire una vista unificata quando necessario
- Applicare SRP a tutti i livelli: metodi (do-one-thing), classi (attore unico), componenti (CCP)
- Codificare la logica condivisa solo quando gli attori hanno le stesse esigenze; duplicare quando le esigenze divergono

## Errori comuni

- Credere che SRP sia "una classe fa una cosa sola" (e do-one-thing, non SRP)
- Mettere logica di calcolo, reportistica e persistenza nella stessa classe (Employee anti-pattern)
- Condividere codice tra attori per evitare duplicazione, creando dipendenze nascoste
- Ignorare attori non umani (sistemi esterni, moduli software) come fonti di cambiamento
- Avere una classe che cambia per motivi diversi ma non si sa a quali attori corrispondono

## Esempi

### ✅ Buon esempio: Classi separate per attore

```java
// CFO: regole di business per la finanza (payroll)
public class PayrollCalculator {
    private final EmployeeRepository employeeRepo;

    public PayrollCalculator(EmployeeRepository employeeRepo) {
        this.employeeRepo = employeeRepo;
    }

    public Paycheck calculatePay(Long employeeId) {
        Employee employee = employeeRepo.findById(employeeId);
        // regole finanziarie per il calcolo dello stipendio
        return new Paycheck(employee.getSalary(),
            TaxCalculator.calculate(employee.getSalary()));
    }
}

// COO/HR: reportistica ore lavorate
public class HourlyReportService {
    private final TimeTrackingRepository timeRepo;

    public HourlyReportService(TimeTrackingRepository timeRepo) {
        this.timeRepo = timeRepo;
    }

    public Report generateHourlyReport(Long employeeId, LocalDate from, LocalDate to) {
        List<TimeEntry> entries = timeRepo
            .findByEmployeeAndPeriod(employeeId, from, to);
        // regole HR per il report delle ore
        return new Report(entries);
    }
}

// CTO/DBA: persistenza
public class EmployeePersistenceService {
    private final EmployeeRepository employeeRepo;

    public EmployeePersistenceService(EmployeeRepository employeeRepo) {
        this.employeeRepo = employeeRepo;
    }

    public void saveEmployee(Employee employee) {
        employeeRepo.save(employee);
    }

    public Employee findEmployee(Long id) {
        return employeeRepo.findById(id);
    }
}
```

Tre attori diversi, tre classi separate. Cambiare le regole di calcolo dello stipendio (CFO) non influenza il report ore (COO/HR) o la persistenza (CTO).

### ❌ Cattivo esempio: Employee class con tre attori

```java
// VIOLAZIONE SRP: tre attori (CFO, COO, CTO) nella stessa classe
public class Employee {
    private String name;
    private double salary;
    private List<TimeEntry> timeEntries;

    // CFO: regole di calcolo stipendio
    public Paycheck calculatePay() {
        double base = salary;
        // CFO modifica queste regole regolarmente
        // Rischio: COO o CTO potrebbero rompere questo codice
        return new Paycheck(base);
    }

    // COO/HR: report ore lavorate (USA la stessa regularHours di calculatePay!)
    public Report reportHours() {
        int hours = regularHours(); // DIPENDENZA CONDIVISA!
        // COO vuole formati diversi per il report
        // CFO vuole regole diverse per regularHours!
        return new Report(hours);
    }

    // CTO/DBA: persistenza
    public void save() {
        // Salva su database
    }

    // Logica condivisa tra CFO e COO: FONTE DI DUPLICAZIONE ACCIDENTALE!
    private int regularHours() {
        // CFO: calcola ore normali per lo stipendio
        // COO: calcola ore normali per il report
        // I due potrebbero divergere nel tempo!
        return 40;
    }
}
```

Tre attori diversi (CFO, COO/HR, CTO/DBA) convergono sulla stessa classe. La modifica di `regularHours()` per un attore puo rompere la funzionalita per l'altro. La classe ha tre ragioni per cambiare.

## Checklist

- [ ] Ogni classe ha un solo attore (persona o sistema) che richiederebbe modifiche
- [ ] Non ci sono metodi che servono attori diversi nella stessa classe
- [ ] La logica condivisa tra attori non e fonte di duplicazione accidentale
- [ ] Ogni metodo nella classe e coerente con un unico attore di riferimento
- [ ] Una modifica richiesta da un attore non impatta il codice di altri attori
- [ ] Le classi sono organizzate per attore, non per tipo di operazione (CRUD)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[component-principles|Component Principles]] | complementare | CCP: versione a livello di componenti dello SRP |
| [[do-one-thing|Do One Thing]] | correlato | Funzioni che fanno una cosa sola sono parte dell'implementazione dello SRP a livello di metodo |
| [[architecture-goal|Architecture Goal]] | correlato | Separare per attore riduce lo sforzo di modifica |
| [[packaging-principles|Packaging Principles]] | correlato | Package by Feature aiuta a separare il codice per attore di business |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 7 | — | SRP: responsabilita verso un solo attore, Employee esempio, duplicazione accidentale |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
