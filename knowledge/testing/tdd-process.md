# TDD Process (Red-Green-Refactor)

> **Categoria**: testing
> **Priorità**: CRITICAL
> **ID Grafo**: `tdd-process`

---

## Descrizione

Il Test-Driven Development (TDD) è un processo di sviluppo software che alterna tre fasi: scrivere un test che fallisce (Red), scrivere il codice minimo necessario per far passare il test (Green), e rifattorizzare il codice mantenendo i test verdi (Refactor). Il ciclo viene ripetuto ogni pochi minuti. TDD è una tecnica di **design**, non una strategia di testing: i test guidano l'evoluzione dell'architettura e delle API del sistema.

## Quando usarlo

- Quando si sviluppa codice nuovo, specialmente con requisiti incerti o in evoluzione
- Quando si vuole un feedback rapido sulla correttezza del design
- Quando si lavora su codebase dove la qualità interna è prioritaria
- Quando si desidera una suite di regressione automatica completa
- In progetti che richiedono refactoring frequente e sicuro
- Per qualsiasi componente con logica non banale (non solo getter/setter)

## Quando NON usarlo

- Per codice esplorativo o prototipi usa-e-getta dove la manutenibilità non serve
- Quando i requisiti sono totalmente sconosciuti e si è ancora in fase di discovery
- Per codice di infrastruttura pura (es. script di deployment one-shot)
- In ambienti dove il tooling di test non è disponibile o è estremamente costoso
- Quando il team non ha ancora competenze di TDD di base (meglio iniziare gradualmente)

## Vantaggi

- **Design driving**: i test guidano un'architettura modulare e disaccoppiata, perché il codice deve essere testabile
- **Documentazione vivente**: i test sono esempi eseguibili che documentano come usare l'API
- **Sicurezza al refactoring**: la suite di test permette modifiche audaci senza paura di regressioni
- **Ritmo sostenibile**: cicli brevi (minuti) mantengono concentrazione e momentum
- **Copertura intenzionale**: ogni riga di produzione ha una ragione d'essere (far passare un test)
- **Debug ridotto**: il feedback immediato rende i bug facili da localizzare (l'ultimo test che hai scritto è il problema)

## Svantaggi

- **Costo iniziale**: scrivere test prima del codice sembra più lento all'inizio
- **Curva di apprendimento**: il pensiero "test-first" richiede pratica e disciplina
- **Falso senso di sicurezza**: test verdi non garantiscono assenza di bug logici o requisiti mancanti
- **Manutenzione test**: i test devono essere rifattorizzati insieme al codice (ma ne vale la pena)
- **Non adatto a tutto**: UI, concorrenza complessa, e sistemi legacy possono essere difficili da testare

## Regole

1. Non scrivere codice di produzione se non per far passare un test che fallisce
2. Non scrivere più test di quanto basti per far fallire il codice (minimo per fallire)
3. Non scrivere più codice di produzione di quanto basti per far passare il test (minimo per passare)
4. Eseguire tutti i test ogni volta: prima della scrittura, dopo la scrittura, e dopo ogni refactoring
5. Se un test non fallisce mai, non sta testando nulla — rimuoverlo o riscriverlo

## Best Practices

- Iniziare ogni nuova funzionalità scrivendo un test che la descrive dal punto di vista del chiamante
- Mantenere i cicli brevi: Red-Green-Refactor in meno di 5 minuti
- Non saltare Refactor: è il passo che produce buon design
- Usare nomi di test descrittivi che spiegano lo scenario e il risultato atteso
- Mantenere i test indipendenti: ogni test può essere eseguito da solo in qualsiasi ordine
- Eseguire i test frequentemente (ogni 30-60 secondi) per mantenere il feedback stretto
- Quando un test è difficile da scrivere, è un sintomo che il design del codice va migliorato

## Errori comuni

- Scrivere test dopo il codice e chiamarlo TDD (è solo testing, non TDD)
- Scrivere troppo codice in una volta invece del minimo necessario per passare il test
- Ignorare la fase Refactor e accumulare debito tecnico
- Test accoppiati all'implementazione invece che al comportamento (test fragili)
- Saltare test perché "ovvi" o "troppo semplici" — ogni test è un investimento
- Scrivere test solo per i path felici e non per i casi limite

## Esempi

### ✅ Buon esempio

```java
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

public class DollarTest {

    @Test
    public void testMultiplication() {
        Dollar five = new Dollar(5);
        five.times(2);
        assertEquals(10, five.amount);
    }
}
```

Il test specifica il comportamento desiderato prima che l'implementazione esista. Il codice di produzione viene scritto solo per far passare questo test. Il test è semplice, leggibile, e testa una singola unita' logica.

### ❌ Cattivo esempio

```java
// Test scritto dopo l'implementazione, testa troppe cose insieme
public class MoneyBadTest {
    @Test
    public void testEverything() {
        Dollar five = new Dollar(5);
        five.times(2);
        assertEquals(10, five.amount);
        assertEquals(5, five.amount); // sovrascrive logica precedente
        
        Money money = new Money(10, "CHF");
        Franc franc = new Franc(10, "CHF");
        assertTrue(money.equals(franc)); // confronta tipi diversi
        
        // nessuna assertione chiara, test confuso
    }
}
```

Questo test mescola concetti diversi, non segue TDD (non guida il design), e verifica troppe cose in un unico metodo, rendendo difficile capire cosa fallisce e perche'.

## Checklist

- [ ] Il test fallisce prima di scrivere codice di produzione
- [ ] Il codice di produzione e' il minimo necessario per far passare il test
- [ ] Dopo il refactoring, tutti i test sono ancora verdi
- [ ] Ogni test verifica un singolo comportamento logico
- [ ] I test sono indipendenti e possono essere eseguiti in qualsiasi ordine
- [ ] Il ciclo Red-Green-Refactor e' stato completato in meno di 5 minuti
- [ ] Non ci sono test che non falliscono mai (test morti)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [TDD Money Example](tdd-money-example.md) | esempio_concreto | Esempio passo-passo di TDD con il problema Money di Beck |
| [TDD Patterns](tdd-patterns.md) | pattern_correlati | Pattern specifici per le fasi Red, Green e Refactor |
| [TDD and xUnit](tdd-xunit.md) | applicazione | Come Beck ha applicato TDD per costruire xUnit |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Test-Driven Development: By Example | Part I - The Money Example | pp. 1-90 | Introduzione e dimostrazione del ciclo TDD |
| Test-Driven Development: By Example | Part II - The xUnit Example | pp. 93-146 | Applicazione di TDD a un testing framework |
| Test-Driven Development: By Example | Part III - Patterns | pp. 149-218 | Catalogo di pattern per TDD |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
