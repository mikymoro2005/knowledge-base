# TDD Patterns

> **Categoria**: testing
> **Priorita**: HIGH
> **ID Grafo**: `tdd-patterns`

---

## Descrizione

I TDD Patterns sono un catalogo di tecniche ricorrenti per eseguire efficacemente il ciclo Red-Green-Refactor. Kent Beck li organizza in tre gruppi: pattern per decidere quali test scrivere (test pattern), pattern per uscire dalla barra rossa (Red Bar patterns), pattern per arrivare alla barra verde (Green Bar patterns), e pattern per il refactoring. I pattern piu' noti sono **Fake It** (fingere l'implementazione), **Triangulation** (generalizzare da piu' esempi), e **Obvious Implementation** (scrivere direttamente la soluzione).

## Quando usarlo

- Fake It: quando non si ha ancora abbastanza informazioni per generalizzare
- Triangulation: quando si vuole confermare che la soluzione e' corretta prima di astrarre
- Obvious Implementation: quando la soluzione e' chiara e si puo' scrivere direttamente
- Child Test: quando un test complesso puo' essere scomposto in sotto-test piu' semplici
- Mock Object: quando il codice sotto test dipende da componenti esterni o costosi
- Self Shunt: quando si vuole testare un'interfaccia senza creare classi separate

## Quando NON usarlo

- Fake It permanentemente: e' un pattern transitorio, va generalizzato al prossimo test
- Triangulation per tutto: alcune astrazioni sono ovvie e non richiedono tre esempi
- Obvious Implementation quando si e' insicuri: meglio Fake It o Triangulation
- Mock Object per tutto: abusare di mock rende i test fragili e accoppiati all'implementazione
- Self Shunt quando la logica di test diventa troppo complessa

## Vantaggi

- **Fake It**: riduce l'ansia, permette di passare al verde velocemente e rifattorizzare dopo
- **Triangulation**: porta a generalizzazioni piu' robuste, basate su evidenze multiple
- **Obvious Implementation**: risparmia tempo quando la soluzione e' chiara e semplice
- **Mock Object**: isola il codice sotto test, velocizza l'esecuzione, controlla le dipendenze
- **Child Test**: rende i problemi complessi gestibili scomponendoli in piccoli passi

## Svantaggi

- **Fake It** protratto: puo' portare a codice artificioso che non riflette il design reale
- **Triangulation** eccessivo: puo' far scrivere piu' test del necessario
- **Mock Object** eccessivo: test fragili che rompono al cambio di implementazione
- **Self Shunt**: il test diventa piu' complesso della soluzione

## Regole

1. Quando in dubbio su come implementare, iniziare con Fake It e generalizzare al prossimo test
2. Usare Triangulation quando si hanno almeno due casi concreti sufficientemente diversi
3. Usare Obvious Implementation solo quando la soluzione e' mentalmente chiara e semplice
4. Non mantenere Fake It oltre il secondo test che lo richiede
5. I mock devono essere usati per interfacce, non per classi concrete

## Best Practices

- Alternare Fake It e Obvious Implementation in base alla confidenza
- Quando un test rosso persiste, tornare a Fake It
- Scrivere prima i test per i casi piu' semplici (One Step Test)
- Usare Explanation Test per documentare decisioni di design complesse
- Preferire Self Shunt a Mock Object quando possibile (piu' semplice)
- Dopo il Green, rimuovere i mock e rifattorizzare verso oggetti reali

## Errori comuni

- Rimanere bloccati in Fake It per troppi cicli, senza mai generalizzare
- Usare Triangulation quando un semplice Obvious Implementation basterebbe
- Creare mock per oggetti che non hanno comportamento esterno (es. Value Object)
- Scrivere test troppo grandi (One Step Test violato) e poi faticare a passarli
- Dimenticare di rifattorizzare dopo il pattern Green

## Esempi

### ✅ Buon esempio: Fake It verso generalizzazione

```java
// Test 1 - RED
@Test
public void testPlusReturnsSum() {
    Sum sum = five.plus(five);  // five = Dollar(5)
    assertEquals(new Dollar(10), sum.augend);
}

// GREEN - Fake It
public Sum plus(Money addend) {
    return new Sum(this, this); // costante: augend = five, addend = five
}

// Test 2 - RED (nuovo caso)
@Test
public void testPlusReturnsSumWithDifferentAddend() {
    Sum sum = five.plus(three);
    assertEquals(new Dollar(5), sum.augend);
}

// REFACTOR - Generalizzazione
public Sum plus(Money addend) {
    return new Sum(this, addend); // ora generalizzato
}
```

Il pattern Fake It parte con una costante e viene generalizzato solo quando un secondo test lo richiede.

### ❌ Cattivo esempio: Obvious Implementation usata troppo presto

```java
// Si tenta di scrivere l'implementazione completa subito
public Sum plus(Money addend) {
    // logica complessa con tassi di cambio, conversioni, arrotondamenti
    // scritta tutta in una volta senza test che la guidano
    Money converted = bank.convert(addend, this.currency);
    return new Sum(this, converted);
}
```

L'implementazione "ovvia" e' diventata complessa e rischia di essere sbagliata. Meglio iniziare con Fake It e aggiungere complessita' gradualmente con test che la richiedono.

## Checklist

- [ ] Fake It usato solo come ponte temporaneo verso la generalizzazione
- [ ] Triangulation applicata con almeno due esempi significativi
- [ ] Obvious Implementation usata solo per logica semplice e chiara
- [ ] Mock Object usato per interfacce, non per classi concrete
- [ ] Self Shunt non e' diventato piu' complesso del codice sotto test
- [ ] Dopo ogni pattern Green, e' stato fatto refactoring
- [ ] I test Child Test coprono tutti i sotto-comportamenti del test padre

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [TDD Process](tdd-process.md) | processo_correlato | Il ciclo Red-Green-Refactor in cui questi pattern si inseriscono |
| [TDD Money Example](tdd-money-example.md) | esempio_concreto | Dimostrazione pratica di Fake It, Triangulation e Obvious Implementation |
| [TDD and xUnit](tdd-xunit.md) | framework_test | Self Shunt pattern usato da Beck per testare xUnit |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Test-Driven Development: By Example | Part III - Patterns for TDD | pp. 149-218 | Catalogo completo dei pattern TDD |
| Test-Driven Development: By Example | Chapter 25 - Red Bar Patterns | pp. 151-162 | Pattern per la fase Red (One Step Test, Starter Test, Explanation Test) |
| Test-Driven Development: By Example | Chapter 26 - Testing Patterns | pp. 163-176 | Pattern per i test (Child Test, Mock Object, Self Shunt) |
| Test-Driven Development: By Example | Chapter 27 - Green Bar Patterns | pp. 177-187 | Pattern per la fase Green (Fake It, Triangulate, Obvious Implementation) |
| Test-Driven Development: By Example | Chapter 28 - xUnit Patterns | pp. 189-198 | Pattern specifici per testing framework |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
