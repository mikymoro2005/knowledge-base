# Design in Construction

> **Categoria**: methodology
> **Priorita**: HIGH
> **ID Grafo**: `design-in-construction`

---

## Descrizione

Il Design in Construction riconosce che una parte significativa della progettazione avviene durante la codifica, non solo prima. I problemi di design sono spesso "wicked problems" (problemi mal definiti) che si chiariscono mentre si lavora alla soluzione. Combina approcci top-down (scomposizione gerarchica) e bottom-up (costruzione di primitive riutilizzabili). L'information hiding e il pilastro portante. "Il design e un processo iterativo di creazione di soluzioni sufficientemente buone a problemi mal definiti."

## Quando usarlo

- Quando si inizia a codificare e ci si accorge che emergono dettagli di design non previsti
- Per problemi complessi che richiedono esplorazione delle soluzioni durante l'implementazione
- Quando si applicano tecniche di refactoring per migliorare il design esistente
- Per progetti in cui i requisiti non sono completamente definiti a priori
- Quando si lavora con sistemi che evolvono rapidamente

## Quando NON usarlo

- Quando l'architettura ad alto livello non e ancora stata definita (serve prima una baseline)
- Per domini critici dove ogni dettaglio di design deve essere validato prima della codifica
- Come giustificazione per "cowboy coding" senza alcuna pianificazione
- Quando il team non ha esperienza sufficiente per riconoscere quando il design e "abbastanza buono"

## Vantaggi

- Flessibilita: permette di adattare il design alla realta emergente durante la codifica
- Feedback immediato: il codice rivela problemi di design non evidenti sulla carta
- Praticita: evita la paralisi da analisi (analysis paralysis)
- Incrementale: il design migliora con ogni iterazione di refactoring

## Svantaggi

- Rischio di design insufficiente se non bilanciato con una pianificazione iniziale
- Difficile da documentare (il design emerge, non si puo prefissare completamente)
- Richiede disciplina nel refactoring per evitare il degrado del design
- Puo portare a soluzioni troppo specifiche senza visione d'insieme

## Regole

1. L'information hiding e il principio piu importante del design -- ogni componente deve nascondere una singola decisione di design.
2. L'accoppiamento deve essere il minimo necessario per far funzionare il sistema.
3. La coesione interna di ogni modulo deve essere alta (forte relazione tra i suoi elementi).
4. Progettare per il cambiamento: identificare le aree piu volatili e isolarle.
5. Un buon design e semplice, non "intelligente" -- la semplicita e il massimo del design sofisticato.

## Best Practices

- Usare l'incapsulamento per proteggere gli invarianti interni
- Applicare le astrazioni per nascondere la complessita
- Preferire la composizione all'ereditarieta per la riusabilita
- Progettare le interfacce minime: esporre solo cio che serve
- Usare diagrammi informali (lavagna, carta) per esplorare design alternativi
- Validare il design con prototipi veloci prima di impegnarsi in implementazioni complete
- Applicare il principio del male minore: scegliere design che semplificano i cambiamenti futuri

## Errori comuni

- Over-engineering: anticipare bisogni futuri che non si materializzeranno mai
- Under-engineering: non pensare abbastanza al design prima di scrivere codice
- Ignorare l'information hiding: esporre dettagli interni che legano i client all'implementazione
- Disegnare classi troppo grandi: violazione della Single Responsibility Principle
- Usare l'ereditarieta per riuso invece che per polimorfismo
- Creare interfacce "grasse" che espongono troppi metodi

## Esempi

### Buon esempio

```java
/**
 * Astrazione per la persistenza di ordini.
 * L'interfaccia espone solo operazioni minime necessarie.
 * L'implementazione concreta e nascosta ai client.
 */
public interface OrdineRepository {
    Optional<Ordine> findById(String id);
    void salva(Ordine ordine);
    void elimina(String id);
}

/**
 * Implementazione concreta nascosta dietro l'interfaccia.
 * I dettagli (database, file system, cache) sono isolati.
 */
class OrdineRepositoryDatabase implements OrdineRepository {
    private final DataSource dataSource;

    public OrdineRepositoryDatabase(DataSource dataSource) {
        this.dataSource = dataSource;
    }

    @Override
    public Optional<Ordine> findById(String id) {
        // Implementazione JDBC o JPA nascosta al chiamante
    }

    @Override
    public void salva(Ordine ordine) {
        // ... implementazione
    }

    @Override
    public void elimina(String id) {
        // ... implementazione
    }
}
```

Il design usa interfaccia minima, information hiding (i dettagli di persistenza sono incapsulati), e dipendenza da astrazione (DataSource) anziche implementazione concreta.

### Cattivo esempio

```java
public class OrdineService {
    // Espone dettagli implementativi -- viola information hiding
    public Connection connection;
    public String ultimoErrore;
    public String[] cacheOrdini;

    public void elaboraOrdine(String id) {
        // Logica mista a dettagli di persistenza
        try {
            Statement stmt = connection.createStatement();
            ResultSet rs = stmt.executeQuery("SELECT * FROM ordini WHERE id='" + id + "'");
            // business logic qui...
        } catch (SQLException e) {
            ultimoErrore = e.getMessage();
        }
    }
}
```

Campi pubblici che espongono dettagli interni, business logic mescolata con persistenza, nessuna astrazione, vulnerabilita a SQL injection, design fragile e non testabile.

## Checklist

- [ ] Ogni classe nasconde una singola decisione di design (information hiding)
- [ ] Le interfacce sono minime: espongono solo cio che i client richiedono
- [ ] I moduli hanno alta coesione e basso accoppiamento
- [ ] Il design e il piu semplice possibile, non piu complesso
- [ ] Le aree volatili sono isolate dietro interfacce stabili
- [ ] Composizione preferita all'ereditarieta dove possibile
- [ ] Il design permette di testare ogni modulo in isolamento
- [ ] Il codice e stato rifattorizzato per migliorare il design rispetto alla prima versione

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Software Construction](software-construction.md) | padre | La costruzione come contesto del design incrementale |
| [Code Complete 2](code-complete.md) | padre | Il capitolo 5 sul design in costruzione |
| [Defensive Programming](defensive-programming.md) | complementare | Design che protegge da errori |
| [Code Reviews](code-reviews.md) | complementare | Validazione del design attraverso revisioni |
| [Code Tuning](../performance/code-tuning.md) | complementare | Bilanciare design pulito e performance |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Code Complete 2 | 5 (Design in Construction) | 87-126 | Design come attivita durante la codifica |
| Code Complete 2 | 6 (Working Classes) | 127-162 | Classi ben progettate |
| Code Complete 2 | 7 (High-Quality Routines) | 163-194 | Routine di alta qualita |
| Code Complete 2 | 8 (Defensive Programming) | 195-228 | Programming difensivo come tecnica di design |
| Code Complete 2 | 14 (Organizing Straight-Line Code) | 319-338 | Organizzazione del codice lineare |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
