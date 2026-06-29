# Software Construction

> **Categoria**: methodology
> **Priorita**: CRITICAL
> **ID Grafo**: `software-construction`

---

## Descrizione

La Software Construction e l'attivita centrale dello sviluppo software, distinta dall'architettura (cosa costruire) e dalla manutenzione (modificare dopo il rilascio). Comprende la progettazione dettagliata, la codifica, il debugging e i test developer-side (unit test, integration test). Il principio fondamentale: "Piu accuratamente costruisci, meno devi debuggare." Le pratiche chiave includono divide et impera, information hiding, e accoppiamento lasco.

## Quando usarlo

- In ogni progetto software come attivita principale del team di sviluppo
- Quando si vuole ridurre il costo del debugging investendo nella qualita della costruzione
- Per guidare le decisioni di design a livello di classe, metodo e modulo
- Quando si forma un team su pratiche di codifica strutturate e disciplinate

## Quando NON usarlo

- Come sostituto di una fase di progettazione architetturale ad alto livello
- Quando il problema non e ancora compreso abbastanza per essere suddiviso
- Per attivita di manutenzione su codice legacy non strutturato (richiede refactoring preventivo)
- Quando l'organizzazione non supporta pratiche di engineering disciplinate

## Vantaggi

- Costi ridotti: investire nella costruzione riduce i costi di test e manutenzione
- Qualita prevedibile: pratiche strutturate portano a risultati riproducibili
- Manutenibilita: codice costruito con information hiding e piu facile da modificare
- Chiarezza: il team ha un linguaggio comune sulle pratiche di costruzione

## Svantaggi

- Disciplina richiesta: non funziona senza impegno del team sulle pratiche
- Curva di apprendimento: richiede formazione sulle tecniche di costruzione
- Overhead iniziale: pianificare la costruzione richiede tempo prima di scrivere codice
- Non adatta a team che preferiscono approcci puramente agili/emergenti

## Regole

1. Dividere il problema in parti gestibili (divide et impera) -- ogni classe deve avere una sola responsabilita.
2. Nascondere i dettagli implementativi (information hiding) -- esporre solo cio che e necessario.
3. Mantenere l'accoppiamento lasco tra moduli -- dipendere da interfacce, non da implementazioni.
4. Progettare per il cambiamento -- anticipare che i requisiti evolveranno.
5. Verificare la costruzione mentre si costruisce -- testare subito, non tutto alla fine.

## Best Practices

- Usare lo sviluppo incrementale con build frequenti
- Applicare il refactoring come pratica continua, non come evento separato
- Mantenere il codice "fresco" -- il codice non letto diventa rapidamente obsoleto
- Scrivere unit test prima o durante la codifica, non dopo
- Usare convenzioni di naming consistenti in tutto il progetto
- Strutturare i metodi per essere leggibili dall'alto verso il basso

## Errori comuni

- Iniziare a scrivere codice senza una chiara suddivisione del problema
- Esporre dettagli interni delle classi (getter/setter senza necessita)
- Creare dipendenze circolari tra moduli
- Ignorare il testing fino alla fine del ciclo di sviluppo
- Non rifattorizzare il codice quando diventa complesso
- Sopravvalutare la propria capacita di anticipare tutto il design all'inizio

## Esempi

### Buon esempio

```java
/**
 * Servizio per la gestione degli ordini. Incapsula la logica di business
 * e dipende da interfacce, non da implementazioni concrete.
 */
public class OrdineService {
    private final OrdineRepository repository;
    private final Notificatore notificatore;

    public OrdineService(OrdineRepository repository, Notificatore notificatore) {
        this.repository = repository;
        this.notificatore = notificatore;
    }

    public Ordine creaOrdine(Carrello carrello, Cliente cliente) {
        if (carrello == null || carrello.articoli().isEmpty()) {
            throw new IllegalArgumentException("Carrello vuoto o nullo");
        }
        Ordine ordine = new Ordine(cliente, carrello.calcolaTotale());
        ordine.aggiungiArticoli(carrello.articoli());
        repository.salva(ordine);
        notificatore.notificaOrdineCreato(ordine);
        return ordine;
    }
}
```

La classe ha una singola responsabilita, dipende da interfacce iniettate, usa information hiding (i dettagli del calcolo del totale sono nel carrello), e gestisce i casi limite.

### Cattivo esempio

```java
public class OrdineManager {
    private Connection conn;
    public void processaOrdine(int idCliente, String articoli, double totale) {
        // Logica di validazione mescolata con SQL mescolata con notifica
        try {
            conn = DriverManager.getConnection("jdbc:...");
            Statement stmt = conn.createStatement();
            stmt.execute("INSERT INTO ordini VALUES (" + idCliente + ", ...)");
            // invio email qui
            System.out.println("Ordine processato per " + idCliente);
        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}
```

Miscele responsabilita diverse (validazione, persistenza, notifica), usa dipendenze concrete (Connection), query SQL non parametrizzate vulnerabili a injection, e gestione errori inadeguata.

## Checklist

- [ ] Ogni classe ha una singola responsabilita ben definita
- [ ] I dettagli implementativi sono nascosti dietro interfacce
- [ ] I moduli hanno accoppiamento lasco (dipendenze minime e attraverso interfacce)
- [ ] Il codice e suddiviso in metodi piccoli e focalizzati
- [ ] I nomi di classi, metodi e variabili sono descrittivi e consistenti
- [ ] Gli unit test coprono i casi principali e i casi limite
- [ ] Non ci sono dipendenze circolari tra moduli
- [ ] Il codice non contiene commenti oscuri o codice morto

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Code Complete 2](code-complete.md) | padre | Risorsa principale sulla costruzione del software |
| [Design in Construction](design-in-construction.md) | approfondisce | Design iterativo durante la costruzione |
| [Code Tuning](../performance/code-tuning.md) | complementare | Ottimizzazione delle performance nella costruzione |
| [Defensive Programming](defensive-programming.md) | complementare | Pratiche di protezione del codice |
| [Code Reviews](code-reviews.md) | complementare | Verifica del codice costruito |
| [Software Quality](software-quality.md) | complementare | Qualita come obiettivo della costruzione |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Code Complete 2 | 1 (Welcome to Software Construction) | 3-14 | Definizione di costruzione |
| Code Complete 2 | 2 (Metaphors for Software Development) | 15-34 | Metafore per comprendere la costruzione |
| Code Complete 2 | 3 (Measure Twice, Code Once) | 37-68 | Prerequisiti della costruzione |
| Code Complete 2 | 4 (Key Construction Decisions) | 69-86 | Decisioni chiave |
| Code Complete 2 | 5 (Design in Construction) | 87-126 | Design come parte della costruzione |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
