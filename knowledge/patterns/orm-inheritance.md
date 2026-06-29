# ORM Inheritance Patterns

## 1. Descrizione

I pattern di **ORM Inheritance** definiscono come rappresentare una gerarchia di classi a oggetti (ereditarieta) in un database relazionale. Poiche i database relazionali non supportano nativamente l'ereditarieta, e necessario un mapping che traduca la gerarchia in tabelle. Fowler identifica tre strategie principali:

1. **Single Table Inheritance (STI)**: Una singola tabella per l'intera gerarchia di classi. Include una colonna discriminante (type) che indica la classe specifica. Le colonne non utilizzate da una sottoclasse contengono NULL.

2. **Class Table Inheritance (CTI)**: Una tabella per classe nella gerarchia. La classe base ha una tabella con i campi comuni, ogni sottoclasse ha una tabella con i campi specifici, unite da JOIN.

3. **Concrete Table Inheritance (Concrete TI)**: Una tabella per ogni classe concreta nella gerarchia. Ogni tabella contiene tutte le colonne (ereditate + proprie), senza tabelle per le classi astratte.

Ogni strategia ha trade-off diversi tra performance, semplicita di query, e normalizzazione.

## 2. Quando usarlo

- Si ha una gerarchia di classi nel Domain Model che deve essere persistita
- Si utilizzano classi astratte e polimorfismo nel modello di dominio
- Si vuole una strategia chiara per gestire l'ereditarieta con un ORM
- L'applicazione ha entita che condividono attributi comuni ma differiscono in alcuni aspetti
- Si lavora con JPA/Hibernate che supporta tutte le strategie con @Inheritance

**Scelta della strategia:**
- **STI**: quando le sottoclassi differiscono principalmente per comportamento, non per dati (poche colonne specifiche)
- **CTI**: quando le sottoclassi hanno molti attributi specifici e si vuole normalizzazione
- **CTI (Concrete)**: quando le sottoclassi sono completamente diverse e la classe base e principalmente un'interfaccia

## 3. Quando NON usarlo

- Non esiste una vera gerarchia nel dominio (non forzare l'ereditarieta dove non serve)
- Si puo usare composizione invece di ereditarieta (spesso e preferibile)
- Le sottoclassi hanno attributi completamente diversi senza quasi sovrapposizione
- I requisiti di performance impongono il minimo numero di JOIN o di colonne NULL
- Si lavora con un database legacy che ha gia uno schema non adatto all'ereditarieta
- La gerarchia e molto profonda e complessa

## 4. Vantaggi

**Single Table Inheritance:**
- **Semplicita**: una sola tabella, nessun JOIN
- **Performance**: le query sono rapide (nessun JOIN)
- **Polimorfismo facile**: type discriminator permette query polimorfiche semplici
- **Refactoring**: aggiungere o rimuovere sottoclassi non richiede modifiche allo schema
- **Facile reporting**: tutti i dati sono in un unico posto

**Class Table Inheritance:**
- **Normalizzazione**: nessuna colonna NULL, ogni tabella ha solo i campi pertinenti
- **Integrita referenziale**: ogni campo e nella tabella giusta
- **Facile estensione**: aggiungere una sottoclasse significa aggiungere una tabella
- **Allineamento OOP**: ogni classe concreta ha una tabella corrispondente
- **Meno spazio**: niente NULL, solo dati effettivi

**Concrete Table Inheritance:**
- **Performance singola entita**: ogni query colpisce una sola tabella
- **Nessun NULL**: ogni tabella ha solo i campi necessari
- **Indipendenza**: le sottoclassi non dipendono da tabelle comuni
- **Facile partizionamento**: ogni tabella puo essere ottimizzata indipendentemente

## 5. Svantaggi

**Single Table Inheritance:**
- **Colonne NULL**: molte colonne saranno NULL per ogni riga, sprecando spazio
- **Limite di colonne**: database come MySQL hanno limite di colonne per tabella
- **Accoppiamento**: modificare una sottoclasse aggiunge colonne che impattano tutte le righe
- **Vincoli NOT NULL complessi**: non si possono applicare NOT NULL a campi specifici di sottoclasse
- **Crescita tabella**: la tabella diventa grande con molte colonne

**Class Table Inheritance:**
- **JOIN multipli**: le query richiedono JOIN tra tabella base e sottoclasse
- **Performance**: JOIN per ogni lettura, peggiore con gerarchie profonde
- **Complessita**: piu tabelle da gestire e manutenere
- **Costi di inserimento**: ogni inserimento richiede scrittura su piu tabelle
- **Polimorfismo meno efficiente**: le query polimorfiche richiedono LEFT JOIN o UNION

**Concrete Table Inheritance:**
- **Duplicazione**: i campi comuni sono ripetuti in ogni tabella
- **Query polimorfiche difficili**: richiedono UNION per query su tutta la gerarchia
- **Mantenimento**: modificare un campo comune richiede modifiche a tutte le tabelle
- **Nessuna chiave primaria univoca**: ID possono confliggere tra tabelle
- **Mancanza di integrita**: nessuna garanzia che un ID esista nella tabella giusta

## 6. Regole

- Scegliere la strategia di ereditarieta prima di iniziare a scrivere il mapping
- STI e la scelta predefinita per gerarchie semplici con poche differenze di campi
- CTI e preferibile quando le sottoclassi hanno molti attributi specifici
- Concrete TI va usata solo quando le sottoclassi sono veramente autonome
- Il discriminatore in STI deve essere stabile (non cambiare nome classe)
- Le query polimorfiche devono essere testate per performance
- Documentare la strategia scelta e le motivazioni

## 7. Best Practices

- Per STI, aggiungere un **indice sulla colonna discriminante** per filtrare per tipo
- Per CTI, ottimizzare i JOIN con **indici sulle foreign key** (ID condiviso)
- Preferire **TABLE_PER_CLASS** (Concrete TI) solo quando giustificato da requisiti specifici
- Utilizzare **@DiscriminatorColumn** con valori chiari e consistenti (non nomi di classe Java)
- Per gerarchie profonde, considerare la **composizione** come alternativa all'ereditarieta
- Limitare l'uso di **polimorfiche query** su gerarchie grandi
- Testare sempre le **performance delle query** con JOIN multipli (CTI)
- Considerare **MappedSuperclass** se non serve polimorfismo query (non e' vera ereditarieta ORM)

## 8. Errori comuni

- Scegliere STI per gerarchie con molte colonne specifiche (esplosione di NULL)
- Scegliere CTI per gerarchie semplici (JOIN inutili per pochi campi)
- Non definire un discriminatore stabile (usare nomi di classe Java che possono cambiare)
- Dimenticare gli indici sulle colonne discriminante o sulle FK
- Usare TABLE_PER_CLASS con ID condivisi che causano conflitti
- Caricare troppi dati con JOIN multipli in CTI
- Non considerare l'impatto sulle query future (es. aggiungere nuove sottoclassi)
- Forzare l'ereditarieta dove la composizione sarebbe piu appropriata

## 9. Esempi

### Buona implementazione — Tutte e tre le strategie con JPA

```java
// ========================================
// STRATEGIA 1: SINGLE TABLE INHERITANCE (STI)
// ========================================

// Una tabella per tutta la gerarchia
@Entity
@Table(name = "billing_accounts")
@Inheritance(strategy = InheritanceType.SINGLE_TABLE)
@DiscriminatorColumn(name = "account_type", discriminatorType = DiscriminatorType.STRING)
@DiscriminatorValue("BASE")
public class BillingAccount {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false)
    private String accountNumber;

    @Column(nullable = false)
    private String customerName;

    @Column(nullable = false)
    private BigDecimal balance;

    // Metodi di business
    public void deposit(BigDecimal amount) {
        this.balance = this.balance.add(amount);
    }

    public void withdraw(BigDecimal amount) {
        if (this.balance.compareTo(amount) < 0) {
            throw new InsufficientFundsException("Insufficient balance");
        }
        this.balance = this.balance.subtract(amount);
    }
}

// Sottoclasse con pochi campi specifici — ideale per STI
@Entity
@DiscriminatorValue("PREMIUM")
public class PremiumAccount extends BillingAccount {

    @Column // NULL per account non premium
    private BigDecimal cashbackRate;

    @Column // NULL per account non premium
    private Integer freeTransactions;

    public void applyCashback(BigDecimal transactionAmount) {
        if (cashbackRate != null) {
            BigDecimal cashback = transactionAmount.multiply(cashbackRate);
            deposit(cashback);
        }
    }
}

@Entity
@DiscriminatorValue("BUSINESS")
public class BusinessAccount extends BillingAccount {

    @Column
    private String companyRegistrationNumber;

    @Column
    private BigDecimal overdraftLimit;

    @Column
    private BigDecimal monthlyFee;

    @Override
    public void withdraw(BigDecimal amount) {
        BigDecimal available = this.balance.add(
            overdraftLimit != null ? overdraftLimit : BigDecimal.ZERO);
        if (available.compareTo(amount) < 0) {
            throw new InsufficientFundsException("Business account overdraft exceeded");
        }
        super.withdraw(amount);
    }
}

// ========================================
// STRATEGIA 2: CLASS TABLE INHERITANCE (CTI)
// ========================================

@Entity
@Table(name = "players")
@Inheritance(strategy = InheritanceType.JOINED)
public class Player {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false)
    private String name;

    @Column(nullable = false)
    private String email;

    @Column
    private LocalDate registrationDate;
}

@Entity
@Table(name = "tennis_players")
@PrimaryKeyJoinColumn(name = "player_id")
public class TennisPlayer extends Player {

    @Column(nullable = false)
    private String handedness;

    @Column
    private String favoriteSurface;

    private int atpRanking;
}

@Entity
@Table(name = "soccer_players")
@PrimaryKeyJoinColumn(name = "player_id")
public class SoccerPlayer extends Player {

    @Column(nullable = false)
    private String position;

    @Column
    private String preferredFoot;

    private int goalsScored;
}

// ========================================
// STRATEGIA 3: CONCRETE TABLE INHERITANCE
// ========================================

@Entity
@Table(name = "vehicles")
@Inheritance(strategy = InheritanceType.TABLE_PER_CLASS)
public abstract class Vehicle {

    @Id
    private Long id;

    @Column(nullable = false)
    private String manufacturer;

    @Column(nullable = false)
    private String model;

    @Column
    private int year;

    @Column(nullable = false)
    private BigDecimal price;
}

@Entity
@Table(name = "cars")
public class Car extends Vehicle {

    private int doors;
    private String bodyType;
    private boolean hasSunroof;
}

@Entity
@Table(name = "motorcycles")
public class Motorcycle extends Vehicle {

    private boolean hasSidecar;
    private String engineType;
}
```

### Cattiva implementazione — Scelta errata della strategia

```java
// ERRORE: STI per gerarchia con molti campi specifici

@Entity
@Inheritance(strategy = InheritanceType.SINGLE_TABLE)
@DiscriminatorColumn(name = "product_type")
public abstract class Product {
    @Id private Long id;
    private String name;
    private BigDecimal price;
}

@Entity
@DiscriminatorValue("BOOK")
public class Book extends Product {
    private String isbn;          // NULL per DVD
    private String author;        // NULL per DVD
    private int pages;           // NULL per DVD
    private String publisher;    // NULL per DVD
    private String genre;        // NULL per DVD
}

@Entity
@DiscriminatorValue("DVD")
public class Dvd extends Product {
    private int durationMinutes;  // NULL per Book
    private String director;      // NULL per Book
    private String studio;        // NULL per Book
    private String language;      // NULL per Book
    private String regionCode;    // NULL per Book
    private String subtitles;     // NULL per Book
}

// ERRORE: No discriminator column stabile
// @DiscriminatorValue("com.example.model.Book")
// Se la classe viene rinominata o spostata, il mapping si rompe

// ERRORE: MappedSuperclass usato quando serve polimorfismo
@MappedSuperclass
public abstract class Payment { }
public class CreditCardPayment extends Payment { }
// Non funziona: em.createQuery("SELECT p FROM Payment p") // Errore

// ERRORE: TABLE_PER_CLASS con ID che confliggono
@Entity
@Inheritance(strategy = InheritanceType.TABLE_PER_CLASS)
public abstract class Document { @Id private Long id; }
@Entity public class Invoice extends Document { }
@Entity public class Receipt extends Document { }
// Le tabelle invoice e receipt possono avere ID duplicati
```

## 10. Checklist

- [ ] La strategia di ereditarieta e stata scelta in base alla quantita di campi specifici delle sottoclassi
- [ ] STI: colonna discriminante stabile e indicizzata
- [ ] CTI: indici sulle foreign key (PrimaryKeyJoinColumn) per JOIN efficienti
- [ ] Concrete TI: strategia di generazione ID che evita conflitti
- [ ] Le query polimorfiche sono state testate per performance
- [ ] Non ci sono troppe colonne NULL (se STI) che indicano una strategia sbagliata
- [ ] I nomi delle classi non sono usati come discriminanti (usare valori stabili)
- [ ] Si e valutata la composizione come alternativa all'ereditarieta
- [ ] Le sottoclassi non hanno comportamenti che richiedono JOIN costosi in CTI
- [ ] La gerarchia non e troppo profonda (massimo 2-3 livelli)
- [ ] Il mapping e coerente con i requisiti di business e non solo di performance
- [ ] Le migration del database sono state pianificate per cambiamenti di gerarchia

## 11. Collegamenti

- **Data Mapper**: implementa le strategie di ereditarieta ORM — [data-mapper.md](data-mapper.md)
- **Domain Model**: utilizza l'ereditarieta come pattern di modellazione — [domain-model.md](domain-model.md)
- **Lazy Load**: interagisce con le strategie di ereditarieta (es. proxy su gerarchia) — [lazy-load.md](lazy-load.md)
- **Unit of Work**: gestisce la persistenza di oggetti in gerarchie — [unit-of-work.md](unit-of-work.md)
- **Active Record**: implementazioni che supportano STI (es. Rails ActiveRecord STI) — [active-record.md](active-record.md)
- **Service Layer**: coordina operazioni su oggetti polimorfici — [service-layer.md](service-layer.md)

## 12. Fonti

- Fowler, Martin. *Patterns of Enterprise Application Architecture*. Addison-Wesley, 2002. Chapter 12: Object-Relational Structural Patterns (pp. 215-231). ISBN: 978-0321127426.
- Bauer, Christian & King, Gavin. *Java Persistence with Hibernate*. Manning, 2015. (Capitolo sul mapping dell'ereditarieta con JPA/Hibernate.)
- DeMichiel, Linda. *JSR 338: Java Persistence API 2.2*. Java Community Process, 2017. (Specifica ufficiale JPA per le strategie di ereditarieta.)
