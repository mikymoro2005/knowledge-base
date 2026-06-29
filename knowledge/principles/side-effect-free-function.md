---
dg-publish: true
graph-id: "side-effect-free-function"
category: "principle"
tags: [principle, domain-driven-design]
created: 2026-06-29
---

# Side-Effect-Free Function

> **Categoria**: principle
> **Priorità**: CRITICAL
> **ID Grafo**: `principle/side-effect-free-function`

---

## Descrizione

Funzione che restituisce un risultato senza produrre side-effect osservabili sullo stato del sistema. Può essere chiamata un numero arbitrario di volte senza alterare lo stato, rendendola sicura da comporre, incatenare e riordinare. Costituisce uno dei pilastri del Supple Design, poiché facilita il ragionamento sul comportamento del programma. Separa nettamente le queries (che restituiscono dati) dai commands (che modificano stato), seguendo il Command-Query Separation (CQS). Un classico esempio e' una funzione che, invece di modificare l'oggetto corrente, restituisce una nuova istanza con il risultato dell'operazione.

## Quando usarlo

- Quando si implementano Value Objects, dove l'immutabilità e' un requisito fondamentale
- Per operazioni matematiche o di trasformazione di dati nel dominio
- In funzioni di calcolo che possono essere composte o incatenate con altre operazioni
- Quando si vuole rendere il codice piu' facile da testare e da ragionare
- Per ridurre la complessita' cognitiva in porzioni critiche del modello di dominio

## Quando NON usarlo

- In operazioni che devono necessariamente produrre side-effect (scrittura su database, invio email, logging)
- In Entity che richiedono mutazione dello stato interno come parte del loro comportamento
- Quando l'immutabilita' causerebbe problemi di performance significativi (copie massive di dati)
- Nei comandi di Application Service che orchestrano operazioni con side-effect

## Vantaggi

- Massima prevedibilita': lo stesso input produce sempre lo stesso output
- Facilita il testing perche' non richiede setup di stato complesso
- Abilita l'ottimizzazione tramite memoization e caching
- Semplifica il debug perche' non ci sono mutazioni di stato nascoste
- Migliora la thread-safety eliminando race condition sulle variabili
- Permette la composizione e il chaining elegante delle operazioni

## Svantaggi

- Puo' portare a overhead di memoria per la creazione di nuove istanze invece di mutare quelle esistenti
- Non sempre si adatta al modello naturale degli oggetti di dominio che cambiano stato nel tempo
- Richiede disciplina per separare nettamente le funzioni pure dalle operazioni impure
- In Java, l'assenza di strutture dati immutabili built-in richiede librerie aggiuntive o codice boilerplate

## Regole

1. Una funzione side-effect-free non deve modificare alcuno stato esistente ne' avere effetti osservabili all'esterno
2. Se opera su un oggetto, deve restituire una nuova istanza con il risultato dell'operazione
3. Non deve interagire con I/O, database, rete o altri sistemi esterni
4. Il tipo di ritorno deve essere semanticamente significativo e mai void (void implica side-effect)

## Best Practices

- Dichiarare i Value Object come immutabili (campi final, nessun setter pubblico)
- Preferire la restituzione di nuovi oggetti rispetto alla modifica di quelli esistenti
- Separare le query (funzioni pure) dai command (procedure con side-effect) in classi distinte o con naming chiaro
- Utilizzare librerie come Immutables, AutoValue o Record Java per Value Object immutabili
- Documentare esplicitamente quando una funzione e' pura o ha side-effect nel nome o nella documentazione
- Verificare che il tipo di ritorno sia sempre utilizzato dal chiamante per evitare calcoli sprecati

## Errori comuni

- Dichiarare un metodo come "query" ma nascondere side-effect (es. caching lazy, logging, aggiornamento statistiche)
- Mutare l'oggetto corrente invece di restituirne uno nuovo, violando l'immutabilita'
- Mischiare logica di calcolo con logica infrastrutturale nella stessa funzione
- Creare funzioni che restituiscono void, nascondendo side-effect potenzialmente pericolosi

## Esempi

### ✅ Buon esempio

```java
// Value Object immutabile con operazioni side-effect-free
public final class Money {
    private final BigDecimal amount;
    private final Currency currency;

    public Money(BigDecimal amount, Currency currency) {
        this.amount = amount;
        this.currency = currency;
    }

    // Restituisce un nuovo Money, non modifica this
    public Money multiply(BigDecimal multiplier) {
        return new Money(this.amount.multiply(multiplier), this.currency);
    }

    // Restituisce un nuovo Money, non modifica this
    public Money add(Money other) {
        if (!this.currency.equals(other.currency)) {
            throw new IllegalArgumentException("Currency mismatch");
        }
        return new Money(this.amount.add(other.amount), this.currency);
    }

    // Funzione pura: stesso input produce sempre stesso output
    public boolean isGreaterThan(Money other) {
        if (!this.currency.equals(other.currency)) {
            throw new IllegalArgumentException("Currency mismatch");
        }
        return this.amount.compareTo(other.amount) > 0;
    }

    // Getter: side-effect-free per definizione
    public BigDecimal getAmount() { return amount; }
    public Currency getCurrency() { return currency; }
}

// Uso: composizione sicura di funzioni pure
Money price = new Money(new BigDecimal("29.99"), Currency.getInstance("USD"));
Money tax = price.multiply(new BigDecimal("0.08"));
Money total = price.add(tax);
// price rimane 29.99 -- non e' stato mutato
```

Spiegazione: `multiply()` e `add()` restituiscono nuove istanze di Money senza modificare l'originale. Questo permette di chiamarle piu' volte in sicurezza, comporle e testarle isolatamente. Il chiamante non deve preoccuparsi di side-effect nascosti.

### ❌ Cattivo esempio

```java
// Value Object mutabile con side-effect nascosti
public class Money {
    private BigDecimal amount;
    private Currency currency;

    public Money(BigDecimal amount, Currency currency) {
        this.amount = amount;
        this.currency = currency;
    }

    // Side-effect: modifica this invece di restituire un nuovo oggetto
    public void multiply(BigDecimal multiplier) {
        this.amount = this.amount.multiply(multiplier);
    }

    // Side-effect: modifica this
    public void add(Money other) {
        this.amount = this.amount.add(other.amount);
    }

    // Side-effect: modifica this (e il nome non lo rivela)
    public void applyDiscount(double percent) {
        this.amount = this.amount.multiply(
            BigDecimal.valueOf(1.0 - percent / 100.0)
        );
    }
}

// Uso: il chiamante deve conoscere i side-effect
Money price = new Money(new BigDecimal("100.00"), Currency.getInstance("USD"));
price.multiply(new BigDecimal("2"));  // price ora e' 200 -- ma potrebbe non essere ovvio
price.applyDiscount(10);              // price ora e' 180 -- l'originale e' perso
// Impossibile tornare indietro senza ricreare l'oggetto da capo
```

Spiegazione: ogni metodo modifica l'istanza corrente rendendo impossibile tornare allo stato precedente. Il chaining delle operazioni e' pericoloso perche' l'ordine conta e ogni chiamata distrugge lo stato precedente. Il codice e' difficile da testare, debuggare e parallelizzare.

## Checklist

- [ ] I Value Object sono immutabili (campi final, nessun setter)
- [ ] Le funzioni di trasformazione restituiscono nuove istanze invece di modificare this
- [ ] Non esistono metodi dichiarati come "query" che producono side-effect
- [ ] Le funzioni pure non interagiscono con I/O, database o reti
- [ ] I metodi con side-effect sono chiaramente identificabili dal nome (es. verbi imperativi)
- [ ] Ogni metodo che restituisce void e' giustificato e documentato per i suoi side-effect

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[assertion-ddd|Assertion (DDD)]] | complementare | Le assertion esplicitano i post-conditions che completano le funzioni pure |
| [[intention-revealing-interface|Intention-Revealing Interface]] | complementare | I nomi devono rivelare se una funzione ha side-effect o e' pura |
| [[closure-of-operations|Closure of Operations]] | correlato | Le closure operations sono naturalmente side-effect-free su Value Object |
| [[standalone-classes|Standalone Classes]] | correlato | Le classi standalone facilitano l'implementazione di funzioni pure |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans, 2003) | 10 | 251-254 | Sezione "Side-Effect-Free Functions" - principio chiave del Supple Design |
| Domain-Driven Design (Evans, 2003) | 10 | 252 | Esempio di separazione tra comandi e query nel modello di dominio |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
