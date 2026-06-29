# Code Tuning

> **Categoria**: performance
> **Priorita**: HIGH
> **ID Grafo**: `code-tuning`

---

## Descrizione

Il Code Tuning e il processo sistematico di ottimizzazione delle performance del software. Il principio guida e: misurare prima, ottimizzare i colli di bottiglia, misurare di nuovo. "L'ottimizzazione prematura e la radice di tutti i mali" (Knuth). La regola 90/10: il 10% del codice consuma il 90% del tempo di esecuzione. Le tecniche includono: srotolamento dei loop (loop unrolling), riduzione della forza (strength reduction), pre-calcolo (pre-computation) e caching.

## Quando usarlo

- Solo dopo aver misurato e identificato i reali colli di bottiglia con un profiler
- Quando le performance misurate non soddisfano i requisiti (SLA, user experience)
- Per codice critico eseguito frequentemente (hot path)
- Dopo che il codice e corretto, testato e funzionante
- Quando l'architettura non puo essere modificata per migliorare le performance

## Quando NON usarlo

- Durante la scrittura iniziale del codice (design prima, ottimizza dopo)
- Senza aver prima profilato il codice (le intuizioni sono spesso sbagliate)
- Quando un miglioramento architetturale (es. caching distribuito) sarebbe piu efficace
- Per codice eseguito raramente (es. script di setup) dove il costo umano supera il beneficio
- Quando compromette la leggibilita o manutenibilita senza un guadagno misurabile
- In fasi early-stage: molti progetti falliscono per codice troppo complesso, non per performance

## Vantaggi

- Performance migliorata: guadagni misurabili nelle aree critiche
- Decisioni basate su dati: la profilazione elimina le congetture
- Focalizzato: si investe tempo solo dove produce il massimo ritorno
- Controllato: ogni modifica e verificata con misurazioni pre/post

## Svantaggi

- Complessita aggiunta: il codice ottimizzato e spesso meno leggibile
- Rischio di bug: le ottimizzazioni possono introdurre errori sottili
- Rendimenti decrescenti: dopo i primi miglioramenti, ogni ulteriore ottimizzazione e piu costosa
- Dipendenza dalla piattaforma: alcune ottimizzazioni funzionano solo su JVM/hardware specifici

## Regole

1. Non ottimizzare mai senza aver profilato -- l'intuizione sulle performance e inaffidabile.
2. Documentare ogni ottimizzazione con i dati di profiling prima e dopo.
3. Mantenere una versione non ottimizzata del codice per confronto e come riferimento.
4. Concentrare gli sforzi sui colli di bottiglia (hot spot) identificati dal profiler.
5. Verificare la correttezza di ogni ottimizzazione con i test esistenti.

## Best Practices

- Usare un profiler (es. JProfiler, VisualVM, YourKit) per identificare i colli di bottiglia
- Applicare la regola 90/10: concentrare l'80% dello sforzo sul 10% del codice che consuma piu tempo
- Preferire miglioramenti algoritmici a micro-ottimizzazioni (es. O(n^2) a O(n log n) vs. loop unrolling)
- Usare caching per risultati di calcoli costanti o frequenti
- Valutare l'uso di strutture dati appropriate (HashMap vs. ArrayList per lookup frequenti)
- Considerare l'ottimizzazione della JVM (GC tuning, JIT compilation) prima del micro-tuning

## Errori comuni

- Ottimizzare basandosi su intuizioni senza profilare
- Applicare micro-ottimizzazioni a tutto il codice invece che ai colli di bottiglia
- Peggiorare l'algoritmo (es. passare da O(n) a O(n^2)) per micro-ottimizzazioni locali
- Ottimizzare codice che verra riscritto a breve
- Non verificare con test che l'ottimizzazione non abbia introdotto bug
- Scambiare manutenibilita per performance senza guadagno misurabile

## Esempi

### Buon esempio

```java
/**
 * Calcola il fattoriale di n usando memoization (caching).
 * Ottimizzazione basata su profilazione che mostrava questo calcolo
 * ripetuto migliaia di volte con gli stessi valori.
 */
public class CalcolatoreFattoriale {
    private final Map<Integer, BigInteger> cache = new HashMap<>();

    public BigInteger fattoriale(int n) {
        if (n < 0) {
            throw new IllegalArgumentException("n deve essere non negativo: " + n);
        }
        return cache.computeIfAbsent(n, this::calcolaFattoriale);
    }

    private BigInteger calcolaFattoriale(int n) {
        BigInteger risultato = BigInteger.ONE;
        for (int i = 2; i <= n; i++) {
            risultato = risultato.multiply(BigInteger.valueOf(i));
        }
        return risultato;
    }
}

// Uso
CalcolatoreFattoriale calc = new CalcolatoreFattoriale();
System.out.println(calc.fattoriale(50));
```

L'ottimizzazione (caching) e mirata a un collo di bottiglia identificato dal profiler, la logica e isolata in una classe dedicata, e la correttezza e preservata.

### Cattivo esempio

```java
// "Ottimizzazione" prematura senza profilazione -- codice illeggibile e fragile
public static int f(int n) {
    // Usa array pre-allocato sperando sia piu veloce
    int[] r = new int[12];
    r[0] = r[1] = 1;
    for (int i = 2; i <= n; i++) {
        r[i] = r[i-1] + r[i-2];
    }
    return r[n];
    // Limitato a n <= 11, usa int (overflow per n > 46),
    // e Fibonacci non era nemmeno un collo di bottiglia!
}
```

Ottimizzazione prematura senza profilazione, codice limitato a piccoli input, overflow non gestito, nessuna documentazione, nessuna verifica che fosse necessario.

## Checklist

- [ ] E stato usato un profiler per identificare i colli di bottiglia
- [ ] Le misurazioni pre-ottimizzazione sono state registrate
- [ ] Le misurazioni post-ottimizzazione mostrano un miglioramento significativo
- [ ] I test di correttezza passano dopo ogni ottimizzazione
- [ ] L'ottimizzazione e documentata con i dati di profiling
- [ ] La versione non ottimizzata e preservata o facilmente recuperabile
- [ ] L'ottimizzazione non ha ridotto significativamente la leggibilita del codice
- [ ] Sono state considerate alternative architetturali prima del micro-tuning

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Software Construction](../methodology/software-construction.md) | padre | Contesto della costruzione in cui avviene il tuning |
| [Code Complete 2](../methodology/code-complete.md) | padre | Capitoli 25-26 sul tuning |
| [Design in Construction](../methodology/design-in-construction.md) | complementare | Bilanciare design pulito e performance |
| [Code Reviews](../methodology/code-reviews.md) | complementare | Verificare che il tuning non abbia introdotto bug |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Code Complete 2 | 25 (Code-Tuning Strategies) | 681-702 | Strategie di tuning: quando e come |
| Code Complete 2 | 26 (Code-Tuning Techniques) | 703-736 | Tecniche specifiche: srotolamento, riduzione forza, ecc. |
| Code Complete 2 | 27 (The Software-Quality Landscape) | 737-750 | Qualita vs. performance |
| Code Complete 2 | 28 (Managing Construction) | 751-786 | Gestione della costruzione |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
