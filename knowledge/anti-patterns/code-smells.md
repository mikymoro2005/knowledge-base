---
dg-publish: true
graph-id: "code-smells"
category: "anti-pattern"
tags: [anti-pattern, clean-code, refactoring-(fowler)]
created: 2026-06-29
---

# Code Smells

> **Categoria**: anti-pattern
> **Priorità**: CRITICAL
> **ID Grafo**: `code-smells`

---

## Descrizione

Catalogo completo dei code smell tratti da Clean Code Capitolo 17, organizzati per categoria. I code smell sono indicatori superficiali che corrispondono a problemi profondi nel codice. Non sono bug dimostrati, ma sintomi che qualcosa potrebbe essere sbagliato: una struttura che viola principi di design, riduce la manutenibilità, o rende il codice fragile. Identificare e correggere gli smell è il primo passo verso codice pulito. Ogni smell ha una o più soluzioni di refactoring associate.

## Quando usarlo

- Durante ogni code review: usare la checklist degli smell come guida
- Prima di ogni commit: eseguire una scansione rapida degli smell più comuni
- Durante la pianificazione di refactoring: identificate gli smell come motivazione
- In sessioni di pair programming: chiamare gli smell per nome durante la discussione
- Nell'onboarding di nuovi sviluppatori: lo schema degli smell è una guida concreta
- Dopo l'implementazione di una nuova feature: verificare che non abbia introdotto smell

## Quando NON usarlo

- In codice prototipale o usa-e-getta (dove il refactoring è overkill)
- In codice legacy che sarà presto sostituito (investire su smell è spreco)
- Quando la correzione di uno smell peggiora l'architettura (es. introdurre complessità eccessiva)
- Come dogma: non tutti gli smell sono dannosi in ogni contesto — valutare il trade-off
- In codebase che non hanno test: refactoring senza test è pericoloso

## Vantaggi

- Linguaggio comune per parlare di qualità del codice: "Questo è un caso di Feature Envy"
- Guida immediata all'azione: ogni smell ha una tecnica di refactoring associata
- Prevenzione prima che i problemi diventino debiti tecnici ingenti
- Catalogo condiviso che permette di discutere oggettivamente la qualità del codice
- Aiuta a formare sviluppatori junior dando loro criteri concreti

## Svantaggi

- Elenco lungo da memorizzare — ma con l'esperienza diventano riconoscimenti automatici
- Rischio di "over-refactoring": correggere smell che non causano problemi reali
- Soggettività: alcuni smell sono controversi (es. flag argument è sempre male?)
- Fissazione sugli smell superficiali può far perdere di vista problemi architetturali più profondi
- Senza test, correggere smell può introdurre regressioni

## Regole

— Le regole sono suddivise per categoria:

### Commenti

1. **C1: Inappropriate Information**: tenere solo informazioni che descrivono il codice e l'intento, non la storia delle modifiche o metadati
2. **C2: Obsolete Comment**: un commento vecchio o errato è peggio di nessun commento—aggiornare o rimuovere
3. **C3: Redundant Comment**: se il codice già spiega cosa fa, il commento è ridondante
4. **C4: Poorly Written Comment**: un commento sciatto è un segno di sciatteria generale
5. **C5: Commented-Out Code**: non lasciare mai codice commentato—usare il version control

### Ambiente

1. **E1**: Build richiede più di un passo
2. **E2**: Test richiedono più di un passo

### Funzioni

1. **F1**: Too Many Arguments — idealmente 0, mai più di 3
2. **F2**: Output Arguments — usare il return invece di modificare argomenti
3. **F3**: Flag Arguments — dividere in due metodi separati
4. **F4**: Dead Function — le funzioni non chiamate vanno rimosse

### Generali

1. **G1**: Multiple Languages in One File — ridurre al minimo i linguaggi per file
2. **G2**: Obvious Behavior Is Unimplemented — implementare il comportamento che ci si aspetta
3. **G3**: Incorrect Behavior at the Boundaries — testare ogni boundary (confini di ogni funzione, metodo, modulo)
4. **G4**: Overridden Safeties — non disabilitare warning e controlli del compilatore
5. **G5**: Duplication — ogni duplicazione è un'opportunità di astrazione persa
6. **G6**: Code at Wrong Level of Abstraction — tutto in un modulo deve stare allo stesso livello
7. **G7**: Base Classes Depending on Their Derivatives — le classi base non devono conoscere le derivate
8. **G8**: Too Much Information — minimizzare l'esposizione di interfacce e dati (information hiding)
9. **G9**: Dead Code — rimuovere codice ineseguibile
10. **G10**: Vertical Separation — variabili e funzioni vicine a dove sono usate
11. **G11**: Inconsistency — essere coerenti: stessi nomi, stili, convenzioni
12. **G12**: Clutter — rimuovere codice inutilizzato, variabili non usate, interfacce superflue
13. **G13**: Artificial Coupling — non forzare dipendenze dove non esistono relazioni naturali
14. **G14**: Feature Envy — un metodo che usa più dati di un'altra classe che della propria
15. **G15**: Selector Arguments — evitare flag che cambiano il comportamento del metodo
16. **G16**: Obscured Intent — il codice non deve essere ambiguo
17. **G17**: Misplaced Responsibility — le funzioni devono stare dove ha senso per il lettore
18. **G18**: Inappropriate Static — preferire metodi di istanza a metodi statici
19. **G19**: Use Explanatory Variables — scomporre espressioni complesse in variabili con nome
20. **G20**: Function Names Should Say What They Do — il nome deve descrivere l'effetto
21. **G21**: Understand the Algorithm — non fermarsi a "funziona"; capire il perché
22. **G22**: Make Logical Dependencies Physical — le dipendenze logiche devono essere fisiche (import/export)
23. **G23**: Prefer Polymorphism to If/Else — usare polimorfismo invece di switch/if su tipo
24. **G24**: Follow Standard Conventions — usare le convenzioni del linguaggio/team
25. **G25**: Replace Magic Numbers with Named Constants — mai numeri nudi
26. **G26**: Be Precise — essere precisi, non approssimativi: usare il tipo giusto
27. **G27**: Structure Over Convention — preferire strutture di codice che impongono comportamento
28. **G28**: Encapsulate Conditionals — estrarre condizioni booleane in metodi con nome
29. **G29**: Avoid Negative Conditionals — evitare `if (!isNotReady)` — usare `if (isReady)`
30. **G30**: Functions Should Do One Thing — un metodo, una responsabilità
31. **G31**: Hidden Temporal Couplings — se l'ordine di chiamata conta, renderlo esplicito
32. **G32**: Don't Be Arbitrary — ogni decisione di design deve avere una ragione
33. **G33**: Encapsulate Boundary Conditions — incapsulare la logica di confine
34. **G34**: Functions Should Descend Only One Level of Abstraction (SLAP)
35. **G35**: Keep Configurable Data at High Levels — la configurazione nei livelli alti
36. **G36**: Avoid Transitive Navigation — evitare law of Demeter violation: `a.getB().getC().doSomething()`

## Best Practices

- Eseguire l'analisi degli smell ad ogni code review — aggiungerlo alla checklist di review
- Usare tool automatici: SpotBugs, PMD, SonarQube per identificare smell oggettivi
- Correggere gli smell come parte del Boy Scout Rule: "lascia il codice più pulito di come l'hai trovato"
- Iniziare a correggere dal "vicinato": gli smell tendono a raggrupparsi
- Associare ogni smell alla sua tecnica di refactoring specifica
- Mantenere una lista degli smell più frequenti nel team e discuterne in retrospettiva

## Errori comuni

- "Non tocco quello che funziona" — anche se puzza, se non è rotto non si tocca (corto termine, ma il debito cresce)
- Correggere smell senza test — non farlo, è pericoloso
- Applicare la regola meccanicamente: "60 variabili d'istanza" non è sempre male
- Ignorare gli smell di commenti e naming perché "non sono bug" — ma riducono la manutenibilità
- Concentrarsi solo su smell di basso livello (naming) perdendo quelli architetturali (dipendenze, astrazioni)

## Esempi

### ✅ Buon esempio — Assenza di smell

```java
// Niente commenti superflui, nomi chiari, nessuna duplicazione
public class OrderService {
    private final TaxCalculator taxCalculator;
    private final InvoiceRepository invoiceRepository;

    public OrderService(TaxCalculator taxCalculator, InvoiceRepository invoiceRepository) {
        this.taxCalculator = taxCalculator;
        this.invoiceRepository = invoiceRepository;
    }

    public Invoice generateInvoice(Order order) {
        Money subtotal = order.calculateSubtotal();
        Money tax = taxCalculator.calculate(subtotal, order.getCustomer().getRegion());
        Money total = subtotal.add(tax);
        Invoice invoice = new Invoice(order.getId(), order.getCustomer(), total);
        invoiceRepository.save(invoice);
        return invoice;
    }
}
```

Spiegazione: Codice pulito — nomi che rivelano intento, constructor injection, un solo livello di astrazione, nessuna duplicazione, nessun commento ridondante.

### ❌ Cattivo esempio — Smell multipli

```java
/* HISTORY: 2024-01-01 John: Added feature
 * 2024-03-15 Jane: Fixed bug #1234
 * 2024-06-20 John: Refactored */
public class Data { // Nome generico
    public String id; // Variabile pubblica — viola information hiding
    public String customerID; // Inconsistenza nel naming: id vs ID
    public String x; // Criptico — G16

    // Flag argument — F3
    public void process(boolean flag, int ty, String dt) throws Exception {
        // Gestito con catch generale — G4: overridden safeties
        try {
            if (flag) {
                ty = ty + 10; // Magic number — G25
                dt = dt.replace("-", "/");
            }

            for (int i = 0; i < ty; i++) {
                // C1: Inappropriate comment
                System.out.println("// stampa " + dt + " per " + i);
            }
        } catch (Exception e) {
            e.printStackTrace(); // G4: ingoiare eccezione
        }
    }
}
```

Spiegazione: Questo codice contiene: (C1) informazioni inappropriate nei commenti, (C2) obsolete comment, (G8) variabile pubblica, (G11) naming inconsistency, (G16) obscured intent, (F3) flag argument, (G25) magic number, (G4) overridden safeties.

## Checklist

- [ ] Non ci sono commenti obsoleti, ridondanti, o codice commentato
- [ ] Build esegue in un singolo comando
- [ ] Test eseguiti in un singolo comando
- [ ] Nessuna funzione con più di 3 parametri
- [ ] Nessun flag argument
- [ ] Nessuna duplicazione evidente
- [ ] Nomi che rivelano intento (non abbreviazioni criptiche)
- [ ] Variabili sempre vicine a dove sono usate
- [ ] Nessuna variabile/parametro/funzione morta (dead code)
- [ ] Numeri magici sostituiti da costanti nominate
- [ ] Condizionali complessi incapsulati in metodi
- [ ] Assenza di transit navigation (`a.b().c().d()`)
- [ ] Ogni funzione fa una sola cosa
- [ ] Le dipendenze logiche sono fisiche (import espliciti)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[extract-method|Extract Method]] | risolve | Risolve G30 (Functions should do one thing), G34 (SLAP) |
| [[extract-class|Extract Class]] | risolve | Risolve G6 (Wrong abstraction level), G8 (Too much information) |
| [[rename-variable|Rename Variable]] | risolve | Risolve G16 (Obscured intent), G19 (Explanatory variables) |
| [[systems|Systems]] | correlato | Risolve G22 (Logical vs physical dependencies) |
| [[tdd|TDD]] | complementare | TDD aiuta a prevenire molti smell prima che appaiano |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 17 (Smells and Heuristics) | p. 285-306 | Catalogo completo: C1-C5, E1-E3, F1-F4, G1-G36 |
| Clean Code | 3 (Functions) | p. 35-48 | Funzioni piccole, one thing, SLAP, parametri |
| Clean Code | 4 (Comments) | p. 49-64 | Commenti: quando e come |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
