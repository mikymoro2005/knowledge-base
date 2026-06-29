---
dg-publish: true
graph-id: "dry"
category: "principle"
tags: [principle, clean-code]
created: 2026-06-29
---

# Don't Repeat Yourself

> **Categoria**: principle
> **Priorità**: CRITICAL
> **ID Grafo**: `dry`

---

## Descrizione

La duplicazione è la radice di tutti i mali nel software. Ogni elemento di conoscenza deve avere una rappresentazione unica, univoca e autorevole all'interno del sistema. DRY (Don't Repeat Yourself) impone che la stessa logica, informazione o conoscenza non venga duplicata in più punti. La duplicazione gonfia il codice, crea molti punti in cui correggere bug e aumenta il rischio di omissioni.

## Quando usarlo

- In ogni fase di scrittura del codice, dal design all'implementazione
- Durante il refactoring: ogni volta che si individua codice simile o identico in più punti
- Nella progettazione di API e interfacce
- Nella definizione di regole di business, validazioni, e logica di dominio
- Nella configurazione e nelle definizioni di schema (schema SQL, validazioni, serializzazione)
- Quando si scrivono test: evitare duplicazione di setup, assertions, e logica di test

## Quando NON usarlo

- Quando l'estrazione prematura di duplicazione porterebbe a un'astrazione sbagliata (è meglio aspettare la terza occorrenza — Rule of Three)
- Quando la somiglianza è accidentale, non concettuale: due pezzi di codice sembrano uguali ma rispondono a concetti diversi
- Quando l'estrazione violerebbe il Single Responsibility Principle o creerebbe dipendenze innaturali
- Nella configurazione dove la duplicazione è esplicita e intenzionale per evitare astrazioni eccessive

## Vantaggi

- Manutenibilità: modificare la logica in un solo punto aggiorna tutto il sistema
- Affidabilità: elimina il rischio di dimenticare di aggiornare una delle copie duplicate
- Coerenza: il comportamento è uniforme in tutto il sistema
- Riduzione della dimensione del codebase
- Facilità di testing: testare una volta la logica centralizzata
- Chiarezza: ogni concetto vive in un punto preciso

## Svantaggi

- Può portare a over-engineering se applicato troppo presto (prima che la duplicazione sia confermata)
- Astrazioni forzate per eliminare duplicazione possono ridurre la leggibilità
- Può creare dipendenze accoppiate tra parti del sistema che dovrebbero rimanere indipendenti
- La "Rule of Three" è spesso ignorata, portando a estrazioni premature

## Regole

1. Ogni pezzo di conoscenza deve avere una rappresentazione unica e autorevole
2. Non duplicare logica di business: estrarla in funzioni, classi o servizi condivisi
3. Non duplicare dati: evitare di memorizzare la stessa informazione in più formati o posizioni
4. Non duplicare configurazione: usare costanti, enum o file di configurazione centralizzati
5. Non duplicare documentazione nel codice: se il codice è chiaro, i commenti duplicano la spiegazione
6. Applicare Rule of Three: aspettare tre occorrenze prima di estrarre un'astrazione

## Best Practices

- Usare il pattern Strategy per incapsulare comportamenti variabili e riutilizzarli
- Centralizzare regole di validazione in un unico layer o in Value Object
- Usare template method pattern per algoritmi che variano in parti specifiche
- Estrarre costanti magiche (numeri, stringhe) in costanti nominate
- Usare strumenti di analisi statica (detector di duplicazione) per trovare codice clonato
- Preferire composizione a ereditarietà per condividere comportamento

## Errori comuni

- Copia-incolla di codice tra classi o moduli diversi
- Duplicazione di logica di validazione in controller, service e repository
- Stessa formula/calcolo copiato in più punti (es. calcolo IVA)
- Stringhe duplicate in messaggi di errore, label, query
- Stessa logica di business in linguaggi diversi (backend + frontend) senza un layer condiviso
- Due funzioni che fanno la stessa cosa con nomi diversi

## Esempi

### ✅ Buon esempio

```java
// Conoscenza centralizzata: lo sconto vive in un solo posto
public class DiscountPolicy {
    private static final BigDecimal LOYALTY_THRESHOLD = new BigDecimal("1000");
    private static final BigDecimal LOYALTY_DISCOUNT_RATE = new BigDecimal("0.15");

    public static BigDecimal calculateDiscount(Customer customer) {
        if (customer.getTotalPurchases().compareTo(LOYALTY_THRESHOLD) >= 0) {
            return LOYALTY_DISCOUNT_RATE;
        }
        return BigDecimal.ZERO;
    }
}

// Utilizzo in tutti i punti del sistema — mai duplicata
@Service
public class OrderService {
    public OrderTotal calculateTotal(Order order) {
        BigDecimal discount = DiscountPolicy.calculateDiscount(order.getCustomer());
        return new OrderTotal(order.getItems(), discount);
    }
}

@RestController
public class DiscountController {
    @GetMapping("/discount/{customerId}")
    public BigDecimal getCustomerDiscount(@PathVariable Long customerId) {
        Customer customer = customerRepository.findById(customerId).orElseThrow();
        return DiscountPolicy.calculateDiscount(customer);
    }
}
```

La logica di calcolo dello sconto vive in `DiscountPolicy`, unico punto autorevole. Tutti i consumer la riferiscono. Se la policy cambia, un solo file viene modificato.

### ❌ Cattivo esempio

```java
// Stessa logica duplicata in tre punti diversi
@RestController
public class OrderController {

    @PostMapping("/orders")
    public Order createOrder(@RequestBody OrderRequest request) {
        // Duplicazione #1: calcolo sconto
        Customer customer = customerRepository.findById(request.getCustomerId()).orElseThrow();
        BigDecimal discount;
        if (customer.getTotalPurchases().compareTo(new BigDecimal("1000")) >= 0) {
            discount = new BigDecimal("0.15");
        } else {
            discount = BigDecimal.ZERO;
        }
        // ...
    }
}

@Service
public class InvoiceService {
    public void generateInvoice(Order order) {
        // Duplicazione #2: stesso calcolo sconto
        BigDecimal discount;
        if (order.getCustomer().getTotalPurchases().compareTo(new BigDecimal("1000")) >= 0) {
            discount = new BigDecimal("0.15");
        } else {
            discount = BigDecimal.ZERO;
        }
        // ...
    }
}

@Service
public class ReportingService {
    public Report generateReport(LocalDate from, LocalDate to) {
        // Duplicazione #3: identico calcolo sconto
        for (Customer customer : customerRepository.findAll()) {
            BigDecimal discount;
            if (customer.getTotalPurchases().compareTo(new BigDecimal("1000")) >= 0) {
                discount = new BigDecimal("0.15");
            } else {
                discount = BigDecimal.ZERO;
            }
            // ...
        }
    }
}
```

La soglia `1000` e il tasso `0.15` sono duplicati in tre punti. Se la policy cambia (es. soglia a 2000, tasso a 0.20), tre punti devono essere modificati allineati. Il rischio di errore è triplicato.

## Checklist

- [ ] Ogni regola di business esiste in un solo punto del codice
- [ ] Non ci sono blocchi di codice copiati (usa strumenti di analisi)
- [ ] Costanti magiche e stringhe sono centralizzate
- [ ] Validazioni simili sono unificate
- [ ] La Rule of Three è stata considerata prima di ogni estrazione
- [ ] Non c'è duplicazione tra backend e frontend della stessa logica

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[boy-scout-rule|Boy Scout Rule]] | practice | Eliminare duplicazione è un modo per lasciare il codice più pulito |
| [[naming|Naming]] | related | Nomi coerenti evitano duplicazione concettuale |
| [[small-functions|Small Functions]] | complementary | Funzioni piccole rendono la duplicazione più facile da individuare |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | Ch. 3 | p. 43-74 | Functions — DRY e duplicazione |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
