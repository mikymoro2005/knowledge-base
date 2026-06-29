---
---

# Three Programming Paradigms and Architecture

> **Categoria**: principle
> **Priorita**: HIGH
> **ID Grafo**: `paradigms-architecture`

---

## Descrizione

I tre paradigmi di programmazione definiscono le discipline fondamentali per l'architettura software. La Programmazione Strutturata impone disciplina sul trasferimento diretto del controllo (goto → if/else/while). La Programmazione Orientata agli Oggetti impone disciplina sul trasferimento indiretto del controllo (function pointer → polimorfismo). La Programmazione Funzionale impone disciplina sull'assegnazione (mutabile → immutabile). Ogni paradigma RIMUOVE capacita — sono negativi, ci dicono cosa NON fare. Usiamo il polimorfismo per attraversare i confini architetturali. Usiamo la FP per l'accesso ai dati e l'immutabilita. Usiamo la programmazione strutturata per i fondamenti algoritmici. Tre grandi preoccupazioni architetturali: funzione, separazione dei componenti, gestione dei dati.

## Quando usarlo

- Quando si progetta l'architettura complessiva di un sistema
- Quando si definiscono i confini architetturali tra componenti
- Quando si gestiscono dati e stato in applicazioni complesse
- Quando si scrivono algoritmi che richiedono correttezza dimostrabile
- Quando si vogliono minimizzare gli errori attraverso tecniche di disciplina del codice

## Quando NON usarlo

- Non e un principio applicabile a decisioni tattiche di codifica
- La scelta del linguaggio determina gia l'applicabilita dei paradigmi
- Non e una guida operativa diretta per la struttura del codice

## Vantaggi

- Il polimorfismo (OOP) permette di attraversare confini architetturali senza violare le dipendenze
- L'immutabilita (FP) elimina intere categorie di bug legati allo stato condiviso
- La programmazione strutturata garantisce che il flusso di controllo sia dimostrabilmente corretto
- Ogni paradigma fornisce una lente diversa per risolvere problemi architetturali

## Svantaggi

- La purezza funzionale puo essere inefficiente per operazioni con molto stato
- L'OOP puro puo portare a troppe astrazioni e indirezione
- I paradigmi sono complementari ma possono essere mescolati male
- I linguaggi moderni mescolano paradigmi, rendendo meno netti i confini

## Regole

1. La programmazione strutturata insegna che funzioni piccole e composte sono dimostrabilmente corrette
2. L'OOP e il meccanismo principale per gestire le dipendenze tra moduli (polimorfismo)
3. La FP insegna che l'immutabilita e l'assenza di side effect riducono gli errori
4. Ogni paradigma rimuove capacita: goto, function pointer senza disciplina, variabili mutabili
5. L'architettura software combina i tre: strutturato per algoritmi, OOP per confini, FP per dati

## Best Practices

- Usare il polimorfismo per separare i componenti lungo i confini architetturali
- Applicare l'immutabilita dove possibile, specialmente per dati trasportati tra componenti
- Scrivere funzioni piccole e pure per la logica di business
- Usare Event Sourcing e CQRS per gestire lo stato in modo funzionale
- In Java, preferire record e classi immutabili per i dati, e interfacce polimorfe per i servizi
- Mantenere i metodi corti con un singolo punto di ingresso e uscita (strutturato)
- Evitare variabili mutabili condivise tra contesti diversi

## Errori comuni

- Non usare il polimorfismo per attraversare confini architetturali, creando dipendenze rigide
- Ignorare l'immutabilita e avere stato mutabile condiviso tra componenti
- Scrivere funzioni giganti con goto impliciti (break/continue multipli, return sparsi)
- Credere che un solo paradigma sia sufficiente per tutta l'architettura
- Non riconoscere che i paradigmi sono complementari, non in competizione

## Esempi

### ✅ Buon esempio: Combinazione dei tre paradigmi

```java
// STRUTTURATO: algoritmo puro, controllo di flusso disciplinato
public class OrderTotalCalculator {
    public Money calculateTotal(List<OrderLine> lines) {
        // Singolo punto di ingresso e uscita, struttura chiara
        Money total = Money.zero();
        for (OrderLine line : lines) {
            total = total.add(line.getPrice().multiply(line.getQuantity()));
        }
        return total;
    }
}

// OOP: polimorfismo per confini architetturali
public interface PaymentGateway {
    PaymentResult charge(Order order, PaymentDetails details);
}

// Implementazione concreta dietro il confine
public class StripePaymentGateway implements PaymentGateway {
    @Override
    public PaymentResult charge(Order order, PaymentDetails details) {
        // implementazione Stripe
        return PaymentResult.success();
    }
}

// FP: immutabilita per i dati trasportati
public record Order(
    OrderId id,
    CustomerId customerId,
    List<OrderLine> lines,
    OrderStatus status,
    Instant createdAt
) {
    // record immutabile — nessun side effect, thread-safe
    public Order withStatus(OrderStatus newStatus) {
        return new Order(id, customerId, lines, newStatus, createdAt);
    }
}
```

L'algoritmo e strutturato e dimostrabile. Il confine architetturale usa il polimorfismo per invertire la dipendenza. I dati sono immutabili per evitare side effect.

### ❌ Cattivo esempio: Ignorare tutti i paradigmi

```java
// VIOLAZIONE: nessuna disciplina paradigmatica
public class OrderProcessor {
    private Connection conn;               // stato mutabile condiviso
    private static Map<String, Object> cache = new HashMap<>(); // stato globale

    public void process(Object[] data) throws Exception {
        // Nessuna struttura: goto implicito con eccezioni non gestite
        for (Object d : data) {
            // logica mischiata: DB + business + UI
            conn.createStatement().execute("INSERT INTO ...");
            cache.put("last", d);          // side effect nascosto
            if (cache.size() > 100) {
                throw new RuntimeException("Cache full"); // controllo goto-like
            }
        }
        // Nessun polimorfismo: dipende da classi concrete ovunque
        // Nessuna immutabilita: tutto e mutabile e condiviso
    }
}

// Dati mutabili, nessun confine, nessuna struttura
```

Questa classe ignora tutti i paradigmi: stato mutabile globale, nessun confine polimorfo, flusso di controllo goto-like.

## Checklist

- [ ] L'architettura usa il polimorfismo per attraversare i confini architetturali
- [ ] I dati trasportati tra componenti sono immutabili (record, DTO immutabili)
- [ ] Le funzioni algoritmiche sono strutturate (singolo ingresso/uscita, no goto)
- [ ] I componenti dipendono da interfacce, non da implementazioni (OOP)
- [ ] Lo stato mutabile e minimizzato e confinato
- [ ] I side effect sono espliciti e isolati dai calcoli puri

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[polymorphism-dependency-inversion|Polymorphism and Dependency Inversion]] | fondamento | Il polimorfismo come meccanismo per attraversare confini architetturali |
| [[dependency-inversion-principle|Dependency Inversion Principle]] | correlato | DIP implementato tramite polimorfismo (OOP) |
| [[architecture-goal|Architecture Goal]] | correlato | I tre paradigmi contribuiscono a minimizzare lo sforzo |
| [[single-responsibility-principle|Single Responsibility Principle]] | correlato | La programmazione strutturata supporta la decomposizione in moduli coesi |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 3 | — | Structured Programming — disciplina sul trasferimento diretto del controllo |
| Clean Architecture | 4 | — | Object-Oriented Programming — disciplina sul trasferimento indiretto del controllo (polimorfismo) |
| Clean Architecture | 5 | — | Functional Programming — disciplina sull'assegnazione (immutabilita) |
| Clean Architecture | 6 | — | I paradigmi sono negativi (cosa NON fare) |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
