---
dg-publish: true
graph-id: "tdd"
category: "testing"
tags: [testing, clean-code]
created: 2026-06-29
---

# TDD — Test-Driven Development

> **Categoria**: testing
> **Priorità**: CRITICAL
> **ID Grafo**: `tdd`

---

## Descrizione

Metodologia di sviluppo software che inverte l'ordine tradizionale: i test vengono scritti **prima** del codice di produzione. Segue le Three Laws of TDD di Robert C. Martin: (1) non scrivere codice di produzione se non per far passare un test che fallisce, (2) non scrivere più di quanto basta a far fallire il test (e fallimenti di compilazione contano come fallimenti), (3) non scrivere più codice di produzione di quanto basta a far passare il test che fallisce. Ciclo Red-Green-Refactor: scrivi un test che fallisce (Red), scrivi il codice minimo per farlo passare (Green), migliora il codice senza cambiarne il comportamento (Refactor). TDD produce codice testabile, garantisce copertura, e permette refactoring sicuro.

## Quando usarlo

- In ogni progetto dove la qualità è importante — TDD è la pratica standard per codice professionale
- Quando si sviluppa logica di dominio con regole di business (dove i bug costano cari)
- Quando si fa refactoring di codice esistente: scrivere prima i test di caratterizzazione (golden tests)
- Quando si sviluppa una API o libreria: TDD produce un design guidato dall'uso
- Quando si lavora in team: TDD fornisce una rete di sicurezza per modifiche future
- In contesti dove i bug hanno alto impatto: finanza, healthcare, safety-critical

## Quando NON usarlo

- In prototipazione esplorativa dove il comportamento non è ancora noto
- Per UI design e layout — il comportamento dell'UI si testa, il look & feel no
- In contesti di data exploration e analisi (Jupyter notebooks, script di data cleaning)
- Quando si testano framework o librerie di terze parti (non si testa ciò che non si controlla)
- In codebase legacy senza test: prima introdurre test di caratterizzazione, poi TDD per nuovo codice
- Per codice generato automaticamente o boilerplate

## Vantaggi

- **Copertura garantita**: ogni linea di codice di produzione è scritta per far passare un test — quindi ogni linea è testata
- **Design guidato dall'uso**: TDD produce codice che è facile da usare perché i test sono i primi clienti
- **Refactoring sicuro**: la suite di test permette di cambiare il codice senza paura di regressioni
- **Documentazione viva**: i test documentano cosa fa il sistema in modo verificabile e sempre aggiornato
- **Riduzione del debug**: se un test fallisce, l'ultimo cambiamento è la causa — debugging rapido
- **Modularità forzata**: codice difficile da testare è codice mal progettato; TDD svela problemi di design
- **Fiducia**: poter eseguire tutti i test in pochi secondi dà fiducia per deploy frequenti

## Svantaggi

- **Velocità iniziale ridotta**: scrivere prima i test richiede più tempo all'inizio (ma meno debug dopo)
- **Curva di apprendimento**: TDD richiede pratica — i primi mesi si è più lenti
- **Overhead su codice semplice**: per getter/setter o deleghe semplici, TDD è overkill
- **Falsi positivi**: test fragili che falliscono per ragioni irrilevanti (UI, timing, configurazione)
- **Mantenimento**: anche i test vanno mantenuti — se cambia il comportamento, cambiano i test
- **Non è sufficiente**: TDD non garantisce che i test coprano gli scenari giusti (manca la copertura semantica)

## Regole

1. **Three Laws of TDD** (violare una sola di queste significa non fare TDD):
   - Legge 1: Non scrivere codice di produzione se non per far passare un test unitario che fallisce
   - Legge 2: Non scrivere più di quanto basta a far fallire il test (fallimenti di compilazione inclusi)
   - Legge 3: Non scrivere più codice di produzione di quanto basta a far passare il test che fallisce
2. **Red-Green-Refactor**: il ciclo non è completo finché non si refactora il codice (sia produzione che test)
3. **Test indipendenti**: ogni test deve poter eseguire in isolamento, in qualsiasi ordine
4. **FIRST principles**: Fast, Independent, Repeatable, Self-Validating, Timely
5. **Un test per concetto**: ogni test deve verificare una singola cosa — se il nome del test contiene "and", è il segnale che ne testa troppe

## Best Practices

- Dare ai test nomi di frase che descrivono lo scenario e il risultato atteso: `shouldThrowExceptionWhenAmountIsNegative()`
- Usare il pattern Arrange-Act-Assert (AAA) / Given-When-Then
- Mantenere i test piccoli: idealmente 3-10 righe di codice + assertion
- Testare un concetto per test, non un metodo per test — il nome del test deve descrivere un comportamento
- Usare mock per isolare l'unità sotto test dalle dipendenze
- **Non testare codice di terze parti** — testare solo la propria logica
- Eseguire i test frequentemente: idealmente dopo ogni ciclo Red-Green-Refactor
- Refactorare i test come il codice di produzione — test sporchi portano a test abbandonati

## Errori comuni

- Scrivere troppi test all'inizio (violazione della Legge 2 — scrivere solo il test per il prossimo comportamento)
- Scrivere tutto il codice di produzione prima di eseguire il test (violazione Legge 3)
- Test che coprono più comportamenti — difficile capire cosa è fallito
- Mock eccessivi: test che mockano tutto e non testano nulla di significativo
- Asserzioni vaghe: usare `assertTrue` quando si dovrebbe usare `assertEquals` o `assertThat`
- Non refactorare i test (dimenticare la fase "Refactor" del ciclo)
- Test lenti: se i test impiegano più di 10 secondi, non vengono eseguiti frequentemente
- Dipendenza da stato globale, database, filesystem, rete — violano la Fast e Independent

## Esempi

### ✅ Buon esempio — TDD completo

```java
// STEP 1: Scrivo il test PRIMA del codice (Red)
public class MoneyTest {

    @Test
    public void shouldCreateMoneyWithAmountAndCurrency() {
        Money money = new Money(100, "USD");
        assertThat(money.getAmount()).isEqualTo(100);
        assertThat(money.getCurrency()).isEqualTo("USD");
    }

    @Test
    public void shouldAddTwoMoneyOfSameCurrency() {
        Money ten = new Money(10, "USD");
        Money twenty = new Money(20, "USD");
        Money result = ten.add(twenty);
        assertThat(result.getAmount()).isEqualTo(30);
        assertThat(result.getCurrency()).isEqualTo("USD");
    }

    @Test
    public void shouldThrowExceptionWhenAddingDifferentCurrencies() {
        Money dollars = new Money(10, "USD");
        Money euros = new Money(10, "EUR");
        assertThrows(IllegalArgumentException.class, () -> dollars.add(euros));
    }
}

// STEP 2: Scrivo SOLO il codice necessario per far passare i test (Green)
public class Money {
    private final int amount;
    private final String currency;

    public Money(int amount, String currency) {
        this.amount = amount;
        this.currency = currency;
    }

    public int getAmount() { return amount; }
    public String getCurrency() { return currency; }

    public Money add(Money other) {
        if (!this.currency.equals(other.currency)) {
            throw new IllegalArgumentException("Currency mismatch");
        }
        return new Money(this.amount + other.amount, this.currency);
    }
}

// STEP 3: Refactor — miglioro senza cambiare comportamento
// (In questo caso il codice è già pulito — il refactoring è stato implicito)
```

Spiegazione: Il test è scritto prima del codice di produzione. Ogni test verifica un singolo comportamento. I nomi dei test seguono `should...When...`. Il codice di produzione è minimo — giusto per far passare i test. Non c'è nulla nel codice che non sia coperto da un test.

### ❌ Cattivo esempio — TDD sbagliato

```java
// Test male strutturati — violate le Three Laws
public class OrderServiceTest {

    @Test
    public void testAllTheThings() {
        // Troppo in un test solo — violazione: un concetto per test
        Order order = new Order();
        order.addItem(new Item("A", 10.0));
        order.addItem(new Item("B", 20.0));
        OrderService service = new OrderService();
        double total = service.calculateTotal(order, true); // Flag argument
        // Cosa sto testando? Più cose in una volta
        assertTrue(total > 0);
        assertEquals(30.0, total, 0.01);
        // Side effect: il test modifica lo stato globale
        Database.clear();
    }

    @Test
    // Nome che non descrive il comportamento
    public void subtotal() {
        // ...
    }

    @Test
    // Dipende da un altro test — viola Independent
    public void checkAfterSubtotal() {
        // Assume che subtotal sia stato eseguito prima
    }
}
```

Spiegazione: Il test "testAllTheThings" mescola più concetti, usa un flag argument, ha asserzioni vaghe (`assertTrue(total > 0)`) e dipende da stato globale (`Database`). Il nome del test non descrive il comportamento. I test non sono indipendenti. Il codice è stato probabilmente scritto prima del test (o il test è stato adattato dopo).

## Checklist

- [ ] Il test è stato scritto PRIMA del codice di produzione?
- [ ] Il test segue le Three Laws of TDD?
- [ ] Il ciclo Red-Green-Refactor è stato completato (Refactor incluso)?
- [ ] Ogni test testa UN SOLO concetto (nome senza "and")?
- [ ] Il nome del test descrive scenario + risultato atteso?
- [ ] Il test segue Arrange-Act-Assert?
- [ ] Il test è veloce (millisecondi)?
- [ ] Il test è indipendente (nessuna dipendenza da stato o ordine)?
- [ ] Il test è auto-validante (passa/fallisce, nessuna ispezione manuale)?
- [ ] Il codice di produzione è minimo (solo quanto basta per far passare i test)?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[code-smells|Code Smells]] | complementare | TDD previene molti smell; gli smell nel codice indicano dove mancano test |
| [[extract-method|Extract Method]] | dipendenza | Refactoring sicuro solo con test — TDD fornisce la rete di sicurezza |
| [[systems|Systems]] | complementare | TDD guida la separazione delle responsabilità e DI (testabilità) |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 9 (Unit Tests) | p. 121-134 | Three Laws, FIRST principles, test design |
| Clean Code | 17 (Smells and Heuristics) | p. 295-296 | G25-G29, regole per test |
| Test-Driven Development (Beck) | Tutto | — | Il libro originale di Kent Beck su TDD |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
