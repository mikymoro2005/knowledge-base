---
dg-publish: true
graph-id: "conceptual-contours"
category: "principle"
tags: [principle, domain-driven-design]
created: 2026-06-29
---

# Conceptual Contours

> **Categoria**: principle
> **Priorita**: HIGH
> **ID Grafo**: `principle/conceptual-contours`

---

## Descrizione

Principio di decomposizione del design lungo le linee di frattura naturali del dominio, in modo che classi e operazioni si incastrino intuitivamente tra loro. Quando il design e' allineato ai contorni concettuali del dominio, i cambiamenti rimangono localizzati all'interno del perimetro di un singolo concetto, senza propagarsi attraverso il sistema. La coerenza interna e' massima e le frontiere tra concetti sono nette. Quando il refactoring si stabilizza in un pattern ricorrente, significa che i contorni sono stati trovati. Un esempio classico e' la gerarchia di Accrual Schedules che emerge come contorno naturale in un dominio finanziario.

## Quando usarlo

- Durante l'analisi del dominio per identificare i confini naturali tra concetti
- Nel refactoring quando si notano pattern che tendono a cambiare insieme o separatamente
- Quando una classe o modulo accumula troppe responsabilita' che appartengono a concetti diversi
- Per guidare la boundary analysis nei Bounded Context
- Quando si vuole massimizzare la coesione interna e minimizzare l'accoppiamento esterno

## Quando NON usarlo

- In sistemi dove i confini del dominio non sono ancora chiari (esplorazione iniziale)
- Quando si sta sperimentando con prototipi e la stabilizzazione non e' ancora avvenuta
- In contesti puramente tecnici o infrastrutturali dove i contorni del dominio non sono rilevanti
- Quando si forza artificialmente una decomposizione che non riflette la comprensione del dominio

## Vantaggi

- I cambiamenti di dominio rimangono localizzati, riducendo l'impatto delle modifiche
- Il codice riflette fedelmente la struttura concettuale del dominio
- Facilita la comprensione perche' i confini corrispondono a concetti familiari
- Riduce l'accoppiamento tra moduli che rappresentano concetti diversi
- Rende il refactoring piu' sicuro perche' i contorni proteggono dalla propagazione delle modifiche

## Svantaggi

- Richiede una profonda comprensione del dominio per identificare i contorni corretti
- Puo' portare a una decomposizione eccessiva se applicato troppo presto
- I contorni possono cambiare con l'evolversi della comprensione del dominio
- Non sempre esiste una corrispondenza biunivoca tra contorni concettuali e struttura del codice

## Regole

1. Decomporre il design lungo i confini naturali dove i concetti cambiano indipendentemente
2. Se un cambiamento si propaga attraverso piu' classi, i contorni probabilmente non sono corretti
3. La coesione interna di un modulo deve essere superiore all'accoppiamento esterno
4. Quando il refactoring si stabilizza in uno schema ricorrente, quel pattern rivela i contorni

## Best Practices

- Utilizzare l'analisi delle influenze di dominio per identificare cosa cambia insieme
- Applicare il principio di Common Closure dei pacchetti (classi che cambiano insieme stanno insieme)
- Validare i contorni con Domain Expert: se il contorno ha senso per loro, e' corretto
- Usare Bounded Context come contorno organizzativo primario nei progetti DDD
- Rielaborare i contorni iterativamente man mano che la comprensione del dominio matura
- Prestare attenzione ai "concetti cheat" che attraversano i contorni (trasversalita')

## Errori comuni

- Forzare una decomposizione basata su aspetti tecnici invece che su contorni del dominio
- Creare troppi moduli piccoli che frammentano concetti che dovrebbero stare insieme
- Ignorare i contorni naturali e raggruppare per strato tecnico (service, entity, repository)
- Non rivedere i contorni quando la comprensione del dominio evolve
- Introdurre dipendenze che attraversano i contorni naturali

## Esempi

### Buon esempio

```java
// Contorno naturale: il concetto di "Accrual Schedule" nel dominio finanziario
// Tutte le classi condividono lo stesso contorno concettuale
public abstract class AccrualSchedule {
    public abstract Money calculateAccruedInterest(Principal principal, Date startDate, Date endDate);
    public abstract Money calculateAccruedFee(Principal principal, Date startDate, Date endDate);
}

public class SimpleAccrualSchedule extends AccrualSchedule {
    private final InterestRate rate;
    private final DayCountConvention convention;

    public SimpleAccrualSchedule(InterestRate rate, DayCountConvention convention) {
        this.rate = rate;
        this.convention = convention;
    }

    @Override
    public Money calculateAccruedInterest(Principal principal, Date startDate, Date endDate) {
        double yearFraction = convention.calculateYearFraction(startDate, endDate);
        return principal.multiply(rate.asBigDecimal()).multiply(BigDecimal.valueOf(yearFraction));
    }

    @Override
    public Money calculateAccruedFee(Principal principal, Date startDate, Date endDate) {
        // logica specifica per le fee in questo schedule
    }
}

public class AmortizingAccrualSchedule extends AccrualSchedule {
    // Contorno diverso: gestisce l'ammortamento del principale
    @Override
    public Money calculateAccruedInterest(Principal principal, Date startDate, Date endDate) {
        // logica che considera il piano di ammortamento
    }

    @Override
    public Money calculateAccruedFee(Principal principal, Date startDate, Date endDate) {
        // logica fee con ammortamento
    }
}
```

Spiegazione: la gerarchia `AccrualSchedule` emerge come contorno naturale del dominio finanziario. Ogni variazione (Simple, Amortizing) riflette un diverso pattern di calcolo ma tutte condividono lo stesso contorno concettuale. I cambiamenti ai calcoli degli interessi rimangono all'interno di questo contorno senza propagarsi ad altre parti del sistema.

### Cattivo esempio

```java
// Decomposizione forzata che ignora i contorni naturali
// Ogni concetto e' artificialmente separato per ragioni tecniche

// Classe "Schedule" troppo generica che cerca di coprire troppi concetti
public class Schedule {
    private String type; // "SIMPLE", "AMORTIZING", "BOND"
    private Map<String, Object> parameters;

    public Money calculate(String calculationType, Principal principal, Date startDate, Date endDate) {
        if ("SIMPLE".equals(type)) {
            if ("INTEREST".equals(calculationType)) {
                // ... logica per interesse semplice
            } else if ("FEE".equals(calculationType)) {
                // ... logica per fee semplice
            }
        } else if ("AMORTIZING".equals(type)) {
            // ... logica completamente diversa
        }
        return Money.ZERO;
    }
}

// Altrove nel codice, logica di calcolo fee sparsa
public class FeeCalculator {
    public Money calculateFee(Schedule schedule, Principal principal) {
        return schedule.calculate("FEE", principal, null, null);
    }
}
```

Spiegazione: la classe `Schedule` e' un contenitore generico con parametri a mappa e logica condizionale sparsa. Ignora i contorni naturali del dominio (rate, accrual period, ammortamento) raggruppando concetti diversi in un'unica classe. I cambiamenti si propagano perche' non c'e' separazione tra i diversi tipi di schedule.

## Checklist

- [ ] Ogni concetto di dominio ha un contorno chiaro e una classe/modulo corrispondente
- [ ] I cambiamenti a un concetto non si propagano ad altri moduli
- [ ] La coesione interna di ogni modulo e' alta
- [ ] I contorni sono stati validati con domain expert
- [ ] Non esistono "god class" che coprono piu' contorni concettuali
- [ ] I contorni vengono rivisti quando la comprensione del dominio evolve

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[intention-revealing-interface|Intention-Revealing Interface]] | correlato | I contorni naturali guidano come nominare interfacce e operazioni |
| [[standalone-classes|Standalone Classes]] | correlato | I contorni ben definiti producono classi con poche dipendenze esterne |
| [[large-scale-structure|Large-Scale Structure]] | complementare | I contorni concettuali si integrano nella Large-Scale Structure del sistema |
| [[distillation|Distillation]] | correlato | La distillazione aiuta a identificare i contorni separando Core Domain dal resto |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans, 2003) | 10 | 258-261 | Sezione "Conceptual Contours" - principio del Supple Design |
| Domain-Driven Design (Evans, 2003) | 10 | 260 | Esempio di Accrual Schedules come contorno naturale nel dominio finanziario |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
