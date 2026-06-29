# TDD and xUnit

> **Categoria**: testing
> **Priorita**: HIGH
> **ID Grafo**: `tdd-xunit`

---

## Descrizione

Nella seconda parte di "Test-Driven Development: By Example", Kent Beck applica TDD per costruire un testing framework xUnit (simile a JUnit). E' un esempio meta-circolare: un testing framework costruito usando se stesso. Beck dimostra che TDD funziona anche per strumenti non banali come un framework di test, e che il testing framework e' solo un altro componente software. Il pattern **Self Shunt** emerge naturalmente: il test stesso implementa l'interfaccia necessaria per testare il framework.

## Quando usarlo

- Come esempio avanzato di TDD per un pubblico che conosce gia' le basi
- Per dimostrare che TDD scala a strumenti complessi come framework di testing
- Per insegnare Self Shunt, un pattern di test dove il test implementa un'interfaccia
- Per mostrare come costruire un testing framework minimo da zero
- Quando si vuole comprendere l'architettura interna di xUnit/JUnit

## Quando NON usarlo

- Come primo esempio di TDD (meglio iniziare con il Money Example, piu' semplice)
- Per team che non conoscono ancora il ciclo Red-Green-Refactor base
- Quando si vuole solo usare JUnit, non costruirlo (l'esempio e' didattico, non pratico)
- Per progetti che non coinvolgono framework di test o tool di sviluppo

## Vantaggi

- **Meta-circolare**: il framework si testa da solo, dimostrando che e' funzionante
- **Design emergente**: l'architettura di xUnit (TestCase, TestResult, TestSuite) emerge dai test
- **Pattern Self Shunt**: emerge naturalmente come soluzione per testare interfacce senza classi separate
- **Dimostrazione concreta**: TDD su un tool reale, non su un problema astratto
- **Documentazione vivente**: i test documentano come usare il framework stesso
- **Portabilita'**: l'architettura xUnit e' stata portata a decine di linguaggi

## Svantaggi

- **Complessita' aggiuntiva**: l'esempio richiede di comprendere sia TDD che l'architettura del framework
- **Non direttamente riutilizzabile**: il framework costruito e' didattico, non per uso produttivo
- **Meta-circolare confuso**: puo' essere difficile da seguire per chi non ha esperienza di TDD
- **Pattern Self Shunt**: non sempre applicabile in contesti con forti separazioni di layer

## Regole

1. Il testing framework e' un componente come qualsiasi altro: va TDD-ato
2. I test del framework devono usare il framework stesso (meta-circolarita')
3. Ogni funzionalita' del framework (test, suite, risultati) deve essere guidata da un test
4. Self Shunt: quando un test deve verificare un'interfaccia, il test la implementa direttamente
5. Non introdurre astrazioni (setUp, tearDown, suite) prima che i test le richiedano

## Best Practices

- Iniziare con il caso piu' semplice: un test che passa o fallisce
- Usare Self Shunt per testare callback e notifiche (es. TestResult)
- Aggiungere TestSuite solo quando serve raggruppare test
- Implementare setUp e tearDown come pattern di refactoring, non come design iniziale
- Mantenere il framework minimo: aggiungere solo cio' che i test richiedono
- I test del framework sono anche esempi di uso per gli sviluppatori che lo adotteranno

## Errori comuni

- Aggiungere funzionalita' al framework senza un test che le richiede
- Creare classi astratte o interfacce complesse troppo presto
- Dimenticare che il framework deve essere testato come qualsiasi altro componente
- Implementare setUp/tearDown come funzionalita' iniziali invece che come refactoring
- Non usare il framework per testare se stesso (perdita del beneficio meta-circolare)

## Esempi

### ✅ Buon esempio: Self Shunt pattern

```java
// Test che implementa un'interfaccia per verificare callback
public class TestResultTest extends TestCase {
    
    private WasRun testWasRun;
    
    @Override
    public void setUp() {
        testWasRun = new WasRun("testMethod");
    }
    
    // Self Shunt: test implementa l'interfaccia TestListener
    public void testNotification() {
        TestResult result = new TestResult();
        result.addListener(this);  // this implementa TestListener
        result.run(testWasRun);
        assertTrue(wasNotified);
    }
    
    // Il test implementa il listener direttamente
    public void startTest(TestCase test) {
        wasNotified = true;
    }
}
```

Il pattern Self Shunt evita di creare una classe listener separata, mantenendo il test auto-contenuto e leggibile.

### ❌ Cattivo esempio: framework costruito senza TDD

```java
// Framework implementato tutto in una volta, senza test
public class TestFramework {
    private List<Test> tests = new ArrayList<>();
    private TestListener listener;
    
    public TestFramework() {
        // Costruzione complessa senza test che la guidino
        this.listener = new DefaultListener();
    }
    
    // API non testata, comportamento non verificato
    public void run() {
        for (Test test : tests) {
            try {
                test.run();
                listener.passed();
            } catch (Exception e) {
                listener.failed(e);
            }
        }
    }
}
```

Senza TDD, l'architettura del framework non e' emersa dai bisogni concreti. Manca la documentazione eseguibile, e non c'e' garanzia che ogni componente funzioni correttamente. "If you're writing a framework, TDD it. The tests document usage."

## Checklist

- [ ] Il framework e' costruito con TDD (test prima del codice di produzione)
- [ ] Il framework testa se stesso (meta-circolarita')
- [ ] Self Shunt e' usato dove appropriato per interfacce di callback
- [ ] TestSuite e' stato aggiunto solo quando richiesto da un test
- [ ] setUp e tearDown sono pattern di refactoring, non design iniziale
- [ ] Ogni funzionalita' del framework ha almeno un test che la documenta
- [ ] I test sono anche esempi di utilizzo per gli sviluppatori del framework

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [TDD Process](tdd-process.md) | processo_applicato | Ciclo Red-Green-Refactor usato per costruire xUnit |
| [TDD Money Example](tdd-money-example.md) | esempio_precedente | Primo esempio TDD di Beck, propedeutico a xUnit |
| [TDD Patterns](tdd-patterns.md) | pattern_utilizzati | Self Shunt e altri pattern usati nell'esempio xUnit |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Test-Driven Development: By Example | Part II - The xUnit Example | pp. 93-146 | Costruzione di xUnit con TDD |
| Test-Driven Development: By Example | Chapter 18 - xUnit | pp. 95-103 | Inizio: primo test per il framework |
| Test-Driven Development: By Example | Chapter 28 - xUnit Patterns | pp. 189-198 | Pattern Self Shunt e altri per testing framework |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
