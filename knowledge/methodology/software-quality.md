# Software Quality

> **Categoria**: methodology
> **Priorita**: CRITICAL
> **ID Grafo**: `software-quality`

---

## Descrizione

La Software Quality e responsabilita di tutti i membri del team, non solo del QA. Si divide in qualita esterna (correttezza, usabilita, affidabilita -- cio che l'utente percepisce) e qualita interna (manutenibilita, leggibilita, testabilita -- cio che riguarda gli sviluppatori). Le tecniche principali includono: ispezioni, testing strutturato, analisi statica del codice. Il principio fondamentale: "Il modo migliore per migliorare la qualita e ridurre i difetti." La prevenzione dei difetti e piu efficace della loro rilevazione a posteriori.

## Quando usarlo

- Dall'inizio del progetto: la qualita non si aggiunge alla fine
- Per ogni fase dello sviluppo: requisiti, design, codifica, test, rilascio
- Quando si valuta l'efficacia del processo di sviluppo (metriche di qualita)
- Per decidere dove investire nel miglioramento: prevenzione, rilevazione o correzione
- In progetti dove l'affidabilita e critica (finanziario, sanitario, aerospaziale, infrastruttura)

## Quando NON usarlo

- Come scusa per processi burocratici che rallentano lo sviluppo senza migliorare la qualita
- Quando la qualita e definita solo come "assenza di bug" (include anche usabilita, performance, ecc.)
- Quando si sacrificano tutte le altre dimensioni per un singolo aspetto (es. solo test coverage)
- Per giustificare l'assenza di test adducendo che "la qualita e responsabilita di tutti" (serve un processo)

## Vantaggi

- Costi ridotti: prevenire difetti costa meno che correggerli dopo il rilascio
- Soddisfazione utente: software affidabile e usabile migliora la fiducia
- Manutenibilita: codice di qualita riduce i costi di evoluzione
- Velocita sostenibile: la qualita permette di mantenere il ritmo nel lungo periodo
- Reputazione: software di qualita migliora la credibilita del team e dell'organizzazione

## Svantaggi

- Investimento iniziale: le pratiche di qualita richiedono tempo e risorse upfront
- Misurazione difficile: la qualita e multidimensionale e difficile da quantificare
- Trade-off: a volte qualita interne e esterne confliggono (es. performance vs. leggibilita)
- Curva di apprendimento: il team deve essere formato sulle pratiche di qualita
- Overhead di processo: troppa enfasi sulla qualita puo rallentare la consegna

## Regole

1. La qualita e responsabilita di tutti: sviluppatori, tester, product manager, operations -- ognuno contribuisce.
2. Prevenire i difetti e piu efficace che rilevarli: investire nella costruzione di qualita, non nell'ispezione postuma.
3. La qualita non e negoziabile al ribasso con la pressione sulle scadenze.
4. Misurare la qualita con metriche oggettive: difetti per KLOC, test coverage, MTBF, tempo di risoluzione.
5. Bilanciare qualita interna (manutenibilita) e qualita esterna (affidabilita percepita) in base al contesto.

## Best Practices

- Adottare un programma di qualita strutturato con obiettivi misurabili
- Usare piu tecniche di qualita complementari: review + testing + analisi statica
- Investire in prevenzione: la correzione di un difetto in produzione costa 10-100x che in fase di design
- Automatizzare i controlli di qualita (CI/CD con linting, test, analisi statica)
- Mantenere un "debt backlog" per il miglioramento continuo della qualita
- Coinvolgere il QA nelle fasi iniziali (requisiti e design), non solo alla fine
- Usare il feedback degli utenti per guidare gli investimenti sulla qualita

## Errori comuni

- Pensare che "testing = qualita" (la qualita include molti altri aspetti)
- Aggiungere qualita alla fine del progetto (e troppo tardi e molto piu costoso)
- Misurare solo metriche facili (righe di codice) invece di metriche significative (difetti per feature)
- Ignorare la qualita interna focalizzandosi solo su quella esterna
- Non investire in prevenzione perche "non si vede subito il risultato"
- Creare una cultura della colpa invece di una cultura del miglioramento
- Considerare la qualita compito esclusivo del QA

## Esempi

### Buon esempio

```java
/**
 * Calcola lo stipendio netto dopo le detrazioni.
 * Il codice e progettato per essere testabile, leggibile e manutenibile.
 * La qualita interna (suddivisione in metodi chiari) facilita la qualita esterna (correttezza).
 */
public class CalcolatoreStipendio {
    private final AliquotaIRS aliquotaIRS;
    private final CalcolatoreContributi contributi;

    public CalcolatoreStipendio(AliquotaIRS aliquotaIRS, CalcolatoreContributi contributi) {
        this.aliquotaIRS = aliquotaIRS;
        this.contributi = contributi;
    }

    public BigDecimal calcolaNetto(BigDecimal lordo) {
        if (lordo == null || lordo.compareTo(BigDecimal.ZERO) < 0) {
            throw new IllegalArgumentException("Lordo non valido: " + lordo);
        }
        BigDecimal irpef = aliquotaIRS.calcola(lordo);
        BigDecimal contributiPrevidenziali = contributi.calcola(lordo);
        return lordo.subtract(irpef).subtract(contributiPrevidenziali);
    }
}
```

Il codice ha qualita interna (metodo chiaro, dipendenze iniettate, validazione input) che garantisce qualita esterna (correttezza del calcolo, testabilita).

### Cattivo esempio

```java
public class Pay {
    public double calc(double x) {
        // formula magica senza contesto
        double a = x * 0.23;
        double b = x * 0.092;
        double c = 0;
        if (x > 50000) c = (x - 50000) * 0.03;
        return x - a - b - c;
    }
}
```

Bassa qualita interna: nomi criptici, valori magici, nessuna validazione, nessuna testabilita, nessuna documentazione. Difficile da mantenere o verificare.

## Checklist

- [ ] La qualita e stata considerata in ogni fase del ciclo di vita
- [ ] Sono state adottate tecniche complementari: review + testing + analisi statica
- [ ] Sono definite metriche di qualita oggettive e misurabili
- [ ] Il team ha ricevuto formazione sulle pratiche di qualita
- [ ] Esiste un processo di prevenzione dei difetti, non solo di rilevazione
- [ ] La qualita interna (leggibilita, testabilita) e valutata insieme a quella esterna
- [ ] Il QA e coinvolto nelle fasi iniziali del progetto
- [ ] La qualita non e stata sacrificata per rispettare le scadenze
- [ ] Esiste un backlog di miglioramento della qualita

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Software Construction](software-construction.md) | padre | La costruzione e dove la qualita viene creata |
| [Code Complete 2](code-complete.md) | padre | Capitoli 20-24 sulla qualita |
| [Code Reviews](code-reviews.md) | complementare | Le review come tecnica principale di qualita |
| [Defensive Programming](defensive-programming.md) | complementare | Difese nel codice come prevenzione difetti |
| [Code Tuning](../performance/code-tuning.md) | complementare | Bilanciare qualita e performance |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Code Complete 2 | 20 (The Software-Quality Landscape) | 471-506 | Panorama della qualita del software |
| Code Complete 2 | 21 (Collaborative Construction) | 507-544 | Costruzione collaborativa per la qualita |
| Code Complete 2 | 22 (Developer Testing) | 545-588 | Testing degli sviluppatori |
| Code Complete 2 | 23 (Debugging) | 589-614 | Debugging strutturato |
| Code Complete 2 | 24 (Refactoring) | 615-654 | Refactoring per migliorare la qualita |
| Code Complete 2 | 27 (Software Quality in Construction) | 737-750 | Qualita nella costruzione |
| Code Complete 2 | 34 (Themes in Software Craftsmanship) | 831-848 | Artigianato e qualita |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
