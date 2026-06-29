# Ruthless Testing

> **Categoria**: testing
> **Priorità**: CRITICAL
> **ID Grafo**: `ruthless-testing`

---

## Descrizione

Il testing deve essere spietato ed efficace. Non basta testare i percorsi felici — bisogna cercare attivamente i bug. "Trova i bug una volta sola." La copertura deve basarsi sugli stati del programma, non sulle linee di codice. Testare i contratti del Design by Contract, usare property-based testing, e testare input inaspettati. "La maggior parte degli sviluppatori testa il proprio codice gentilmente e subconsciamente, sapendo già quali input funzioneranno." Bisogna essere spietati.

## Quando usarlo

- Sempre, durante tutto il ciclo di sviluppo
- Quando si scrivono test unitari per componenti con contratti definiti
- Per sistemi che gestiscono input esterni (API, form, file)
- In codebase dove i bug in produzione hanno costi alti
- Quando si refactoring di codice esistente
- Per librerie e componenti riutilizzabili
- In progetti con Design by Contract (DbC)

## Quando NON usarlo

- In prototipi monouso che verranno buttati (ma anche in quel caso, testare i rischi critici)
- Quando il costo del test supera il costo potenziale del bug (valutare il rischio)
- Per UI mockup in fase di esplorazione (meglio usare prototipi)
- Quando i test diventano così fragili da rallentare lo sviluppo più di quanto aiutano

## Vantaggi

- Riduce drasticamente i bug in produzione
- Fornisce una rete di sicurezza per il refactoring
- Documenta il comportamento atteso del sistema
- Migliora il design del codice (codice testabile è codice ben progettato)
- Aumenta la confidenza del team nei deploy
- "Find bugs once" — una volta trovato e testato, non torna più

## Svantaggi

- Richiede tempo e disciplina per essere fatto bene
- Test mal scritti diventano rumore e manutenzione
- Falsa sicurezza: test che passano non significano assenza di bug
- Difficile da introdurre in codebase legacy senza test
- Property-based testing richiede curva di apprendimento

## Regole

1. "Find bugs once." — quando trovi un bug, scrivi un test che lo catturi per sempre.
2. Testa gli stati, non le linee di codice. State coverage > line coverage.
3. Verifica i contratti di Design by Contract: pre-condizioni, post-condizioni, invarianti.
4. Usa property-based testing per scoprire edge case che non hai considerato.
5. Testa input inaspettati: null, stringhe vuote, numeri negativi, overflow, caratteri speciali.
6. "Most developers test their code gently and subconsciously, knowing what inputs will work." — non essere uno di loro.

## Best Practices

- Scrivere i test prima del codice (TDD) per guidare il design
- Separare i test in unitari, integrazione, e2e
- Usare la copertura degli stati (equivalence partitioning, boundary value analysis)
- Introdurre property-based testing (Hypothesis per Python, fast-check per JS)
- Testare gli errori e le eccezioni, non solo il percorso felice
- Mantenere i test veloci e indipendenti
- Eseguire i test automaticamente a ogni commit (CI)
- Mutazione testing per verificare che i test catturino i bug

## Errori comuni

- Testare solo il percorso felice con input validi
- Scrivere test che ripetono la logica del codice (test tautologici)
- Ignorare i test che falliscono ("lo sistemiamo dopo")
- Avere test lenti o dipendenti dall'ordine di esecuzione
- Confondere copertura delle linee con copertura degli stati
- Non testare le condizioni al contorno e gli edge case
- Mockare troppo, perdendo la verifica delle integrazioni reali

## Esempi

### ✅ Buon esempio

```python
from hypothesis import given, strategies as st

# Property-based testing: testa centinaia di input automaticamente
@given(st.lists(st.integers()))
def test_sort_never_loses_elements(items):
    sorted_items = sorted(items)
    # Proprietà: l'array ordinato ha la stessa lunghezza
    assert len(sorted_items) == len(items)
    # Proprietà: ogni elemento originale è nell'array ordinato
    for item in items:
        assert item in sorted_items

# Test di boundary + contract
def test_sqrt_precondition():
    with pytest.raises(ValueError):
        math.sqrt(-1)  # Pre-condizione violata

def test_sqrt_postcondition():
    result = math.sqrt(4)
    assert result >= 0  # Post-condizione: risultato sempre non negativo
```

I test sono spietati: property-based testing scopre edge case impensabili, i test sui contratti verificano che le regole siano rispettate.

### ❌ Cattivo esempio

```python
# Cattivo esempio: test "gentile" che testa solo input ovvi
def test_divide():
    assert divide(10, 2) == 5
    assert divide(0, 5) == 0
    # Manca: divisione per zero, numeri negativi, float, overflow
    # Lo sviluppatore sapeva quali input funzionano e ha testato solo quelli
```

Il test è "gentile" — testa solo ciò che lo sviluppatore sa già funzionare. Non testa la divisione per zero, non testa casi limite, non testa proprietà. Un test passante che dà falsa sicurezza.

## Checklist

- [ ] Ogni bug trovato in produzione ha un test di regressione
- [ ] I test coprono gli stati (equivalence partitioning, boundary values)
- [ ] Property-based testing è usato per logiche complesse
- [ ] I test verificano pre-condizioni e post-condizioni dei contratti
- [ ] Input inaspettati (null, vuoto, malformato) sono testati
- [ ] I test sono automatici, veloci, indipendenti
- [ ] La CI fallisce se i test non passano
- [ ] La copertura è misurata per stati, non solo per linee

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Ubiquitous Automation](ubiquitous-automation.md) | correlato | Test automatici come parte dell'automazione |
| [Software Entropy](software-entropy.md) | correlato | Test spietati prevengono "finestre rotte" |
| [Good-Enough Software](good-enough-software.md) | complementare | Bilanciare rigore dei test con pragmatismo |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| The Pragmatic Programmer | 2 | 10-12 | Ruthless Testing: Test Your Software, or Your Users Will |
| The Pragmatic Programmer | 2 | 10 | "Find bugs once." |
| The Pragmatic Programmer | 2 | 11 | "Most developers test their code gently and subconsciously, knowing what inputs will work." |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
