# TDD Money Example

> **Categoria**: testing
> **Priorita**: HIGH
> **ID Grafo**: `tdd-money-example`

---

## Descrizione

L'esempio Money e' la dimostrazione pratica di TDD presentata da Kent Beck nella prima parte di "Test-Driven Development: By Example". Beck costruisce passo-passo una classe `Money` per gestire valute multiple (Dollari, Franchi) con operazioni di moltiplicazione, uguaglianza, conversione e addizione. Ogni passo segue il ciclo Red-Green-Refactor: si scrive un test che fallisce, si implementa il codice minimo per passarlo, e si rifattorizza. Non c'e' design upfront: l'architettura emerge dai test.

## Quando usarlo

- Per imparare TDD su un esempio concreto e graduale
- Quando si vuole dimostrare a un team come TDD guida il design
- Per illustrare pattern come Fake It, Triangulation, e Obvious Implementation
- Come esercizio di formazione per nuovi sviluppatori al TDD
- Per mostrare come gestire incrementalmente la complessita' (da moltiplicazione a tassi di cambio)

## Quando NON usarlo

- Come template rigido per ogni progetto (l'ordine dei test dipende dal dominio)
- Quando il design e' gia' ben noto e stabile (l'esempio mostra scoperta, non implementazione nota)
- Per progetti dove la modellazione finanziaria e' il core business (l'esempio e' didattico, non produttivo)

## Vantaggi

- **Dimostrazione concreta**: mostra TDD in azione su codice reale, non su esempi astratti
- **Evoluzione guidata dai test**: ogni test aggiunge un requisito preciso e l'implementazione segue
- **Pattern TDD visibili**: Fake It, Triangulation, Obvious Implementation sono mostrati nel contesto
- **Design emergente**: l'architettura (classi, interfacce, factory) emerge organicamente dai bisogni dei test
- **Rifattorizzazione continua**: mostra come il refactoring e' parte integrante del ciclo, non un extra

## Svantaggi

- **Esempio semplificato**: la modellazione finanziaria reale e' piu' complessa (arrotondamenti, precisione)
- **Ordine lineare**: il percorso didattico e' lineare, ma lo sviluppo reale ha piu' ramificazioni
- **Focus su Java**: l'esempio usa Java (e JUnit); i pattern sono universali ma la sintassi no

## Regole

1. Ogni nuovo comportamento inizia con un test che fallisce
2. Mai aggiungere funzionalita' senza un test che la richiede (YAGNI applicato)
3. Dopo ogni test verde, rifattorizzare prima di scrivere il prossimo test
4. Eliminare duplicazione tra test e codice, e all'interno del codice stesso
5. Ogni test deve essere auto-contenuto e indipendente

## Best Practices

- Partire dal caso piu' semplice possibile (es. `Dollar * 2 = 10`)
- Usare Fake It (return costante) quando non si sa ancora generalizzare
- Passare a Triangulation quando serve conferma (due esempi prima di astrarre)
- Usare Obvious Implementation quando la soluzione e' chiara
- Introdurre nuove classi solo quando i test le richiedono esplicitamente
- Mantenere i test piccoli e focalizzati su un singolo comportamento
- Refattorizzare appena si vede duplicazione, anche piccola

## Errori comuni

- Saltare passi e scrivere implementazione complessa prima che i test la richiedano
- Non rifattorizzare tra un test e l'altro, accumulando codice provvisorio
- Scrivere test che dipendono da dettagli implementativi anziche' dal comportamento
- Introdurre design pattern (Factory, AbstractFactory) troppo presto
- Dimenticare di testare i casi limite (valori nulli, zero, negativi)

## Esempi

### ✅ Buon esempio: ciclo TDD per moltiplicazione Dollar

```java
// Step 1 - RED: scrivere il test che fallisce
@Test
public void testMultiplication() {
    Dollar five = new Dollar(5);
    five.times(2);
    assertEquals(10, five.amount);
}

// Step 2 - GREEN: implementazione minima (Fake It)
class Dollar {
    int amount;
    Dollar(int amount) { this.amount = amount; }
    void times(int multiplier) { amount = 5 * 2; } // costante!
}

// Step 3 - REFACTOR: generalizzare
class Dollar {
    int amount;
    Dollar(int amount) { this.amount = amount; }
    void times(int multiplier) { amount *= multiplier; }
}
```

Il ciclo parte da un test specifico, passa con una implementazione finta (costante), e solo dopo viene generalizzata l'implementazione.

### ❌ Cattivo esempio: implementare tutto senza test

```java
// Implementazione completa senza TDD -- design non guidato dai test
public class CurrencyConverter {
    private final Map<String, Map<String, BigDecimal>> rates = new HashMap<>();
    
    public Money convert(Money from, String toCurrency) {
        // logica complessa scritta tutta in una volta, senza test che la guidano
        BigDecimal rate = rates.get(from.getCurrency())
                               .get(toCurrency);
        return new Money(from.getAmount().multiply(rate), toCurrency);
    }
}
```

Questa implementazione e' stata scritta senza test. Non c'e' garanzia che funzioni per i casi base, non c'e' documentazione eseguibile, e il design non e' stato guidato dai bisogni concreti dei test.

## Checklist

- [ ] Il test piu' semplice possibile e' stato scritto per primo
- [ ] Ogni nuovo test fallisce prima dell'implementazione
- [ ] L'implementazione minima e' stata usata per passare il test
- [ ] La duplicazione e' stata rimossa dopo ogni test verde
- [ ] Non ci sono classi o metodi non utilizzati da almeno un test
- [ ] I test coprono: creazione, moltiplicazione, uguaglianza, valuta, addizione, tassi di cambio
- [ ] Ogni test verifica un singolo comportamento logico

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [TDD Process](tdd-process.md) | processo | Il ciclo Red-Green-Refactor su cui si basa l'esempio Money |
| [TDD Patterns](tdd-patterns.md) | pattern_utilizzati | Fake It, Triangulation, Obvious Implementation mostrati nell'esempio |
| [TDD and xUnit](tdd-xunit.md) | framework_test | JUnit come framework usato nell'esempio |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Test-Driven Development: By Example | Part I - The Money Example | pp. 1-90 | L'intero esempio Money passo-passo |
| Test-Driven Development: By Example | Chapter 1 - Multi-Currency Money | pp. 3-15 | Inizio: Dollar moltiplicazione |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
