---
dg-publish: true
graph-id: "cross-cutting-concerns"
category: "architecture"
tags: [architecture, clean-code]
created: 2026-06-29
---

# Cross-Cutting Concerns

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `cross-cutting-concerns`

---

## Descrizione

Le cross-cutting concerns sono aspetti trasversali (logging, sicurezza, transazioni) che devono essere gestiti attraverso Aspect-Oriented Programming o decorator/proxy, non sparsi nella logica di business. Mantenere questi aspetti modulari e disaccoppiati dal codice applicativo previene duplicazione, riduce l'accoppiamento e migliora la manutenibilità.

## Quando usarlo

- Quando un aspetto (logging, auditing, security) interessa più moduli o layer
- Quando si vuole applicare una policy trasversale (es. autenticazione, timing) senza modificare la logica di business
- Per separare la gestione di transazioni o connessioni dalla logica applicativa
- Per applicare metriche e monitoraggio in modo uniforme
- Per gestire caching, retry, o circuit breaker in modo dichiarativo
- Quando la stessa logica di infrastruttura appare in più punti del codice

## Quando NON usarlo

- In logiche strettamente legate al dominio che non sono trasversali
- Quando l'AOP introduce magia eccessiva che riduce la comprensibilità del flusso
- Per ottimizzazioni premature — implementare solo quando il pattern di cross-cutting emerge
- In contesti dove il weaving AOP causa problemi di performance o debug (hot path)
- Se l'astrazione rende il codice più difficile da capire di quanto risolverebbe

## Vantaggi

- Elimina la duplicazione di logica infrastrutturale in tutta l'applicazione
- Migliora la manutenibilità: le modifiche a un aspetto si fanno in un unico punto
- Mantiene la logica di business pura e focalizzata
- Migliora la testabilità: la business logic può essere testata senza le preoccupazioni trasversali
- Applicazione uniforme delle policy trasversali (sicurezza, logging, transazioni)
- Abilita l'attivazione/disattivazione di aspetti per ambiente (logging in dev, non in prod)

## Svantaggi

- Complessità introdotta dall'AOP (proxy, weaving, pointcut) può rendere il debugging difficile
- Rischio di "magia invisibile": il flusso di controllo non è ovvio leggendo il codice
- Strumenti di IDE potrebbero non tracciare correttamente il flusso AOP
- Ordine di applicazione degli aspetti può causare effetti collaterali imprevisti
- Overhead di runtime per proxy e reflection (generalmente trascurabile, ma da considerare)

## Regole

1. La logica di business non deve mai contenere codice di cross-cutting concerns — estrarre in decorator/aspect.
2. Gli aspetti devono essere applicati in modo dichiarativo (annotation, configuration), non programmatico.
3. L'ordine di esecuzione degli aspetti deve essere esplicito e deterministico.
4. Gli aspetti non devono alterare lo stato del business logic — solo avvolgere, misurare, proteggere.
5. Ogni aspetto deve avere una singola responsabilità (es. solo logging, solo sicurezza).

## Best Practices

- Usa il Decorator Pattern per linguaggi senza supporto AOP nativo
- Definisci annotation personalizzate per marcare i punti di applicazione degli aspetti
- Mantieni gli aspetti in un package/modulo separato dalla logica di business (es. `infrastructure.aspects`)
- Documenta l'ordine di esecuzione degli aspetti e le dipendenze tra loro
- Usa proxy dinamici (JDK Proxy) per interfacce, CGLIB per classi
- Evita pointcut troppo ampi che catturano involontariamente codice che non dovrebbe essere avvolto
- Scrivi unit test specifici per ogni aspetto separatamente

## Errori comuni

- Spargere logica di logging, sicurezza o transazioni in ogni metodo di business
- Creare aspect pointcut troppo generici che catturano metodi non desiderati
- Applicare aspetti senza considerare l'ordine di esecuzione (es. transaction prima di security)
- Mischiare logica infrastrutturale e logica di business nello stesso metodo
- Non testare gli aspetti come componenti indipendenti
- Usare AOP per logiche che potrebbero essere risolte più semplicemente con funzioni di ordine superiore

## Esempi

### ✅ Buon esempio

```java
// Logica di business pura — senza cross-cutting concerns
public class OrderService {
    
    private final OrderRepository repository;
    
    public OrderService(OrderRepository repository) {
        this.repository = repository;
    }
    
    public Order createOrder(Customer customer, List<Item> items) {
        Order order = new Order(customer, items);
        return repository.save(order);
    }
}

// Aspect per logging — separato dalla logica di business
@Aspect
@Component
public class LoggingAspect {
    
    private final Logger logger = LoggerFactory.getLogger(this.getClass());
    
    @Around("execution(* com.example.service.*.*(..))")
    public Object logMethodCall(ProceedingJoinPoint joinPoint) throws Throwable {
        String method = joinPoint.getSignature().toShortString();
        logger.info("Entering: {}", method);
        long start = System.currentTimeMillis();
        try {
            return joinPoint.proceed();
        } finally {
            long duration = System.currentTimeMillis() - start;
            logger.info("Exiting: {} ({} ms)", method, duration);
        }
    }
}

// Aspect per transazioni — separato
@Aspect
@Component
public class TransactionalAspect {
    
    private final TransactionManager transactionManager;
    
    public TransactionalAspect(TransactionManager transactionManager) {
        this.transactionManager = transactionManager;
    }
    
    @Around("@annotation(transactional)")
    public Object manageTransaction(ProceedingJoinPoint pjp, Transactional transactional) throws Throwable {
        transactionManager.begin();
        try {
            Object result = pjp.proceed();
            transactionManager.commit();
            return result;
        } catch (Exception e) {
            transactionManager.rollback();
            throw e;
        }
    }
}
```

Logging e gestione transazioni sono separati in aspetti dedicati. La logica di business rimane pura.

### ❌ Cattivo esempio

```java
public class OrderService {
    
    private static final Logger logger = LoggerFactory.getLogger(OrderService.class);
    private final TransactionManager txManager;
    private final OrderRepository repository;
    
    public Order createOrder(Customer customer, List<Item> items) {
        logger.info("Creating order for customer: {}", customer.getId()); // Cross-cutting nel business
        
        txManager.begin(); // Cross-cutting nel business
        try {
            Order order = new Order(customer, items);
            Order saved = repository.save(order);
            
            logger.info("Order created: {}", saved.getId()); // Cross-cutting nel business
            txManager.commit(); // Cross-cutting nel business
            return saved;
        } catch (Exception e) {
            txManager.rollback(); // Cross-cutting nel business
            logger.error("Failed to create order", e); // Cross-cutting nel business
            throw e;
        }
    }
}
```

Logging e gestione transazioni sono mescolati con la logica di business, rendendo il metodo più lungo, meno leggibile e più difficile da mantenere.

## Checklist

- [ ] La logica di business è libera da codice di cross-cutting concerns?
- [ ] Ogni aspetto trasversale è implementato in un modulo separato?
- [ ] Gli aspetti sono applicati in modo dichiarativo (annotation/configuration)?
- [ ] L'ordine di esecuzione degli aspetti è documentato e deterministico?
- [ ] Ogni aspetto ha una singola responsabilità?
- [ ] Gli aspetti sono testati indipendentemente?
- [ ] Non ci sono pointcut troppo ampi o troppo specifici?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[decorator|Decorator Pattern]] | alternativa | Alternativa ad AOP per linguaggi senza supporto nativo |
| [[proxy|Proxy Pattern]] | correlato | Pattern usato per implementare AOP |
| [[single-responsibility-principle|Single Responsibility Principle]] | correlato | Ogni aspetto deve avere una singola responsabilità |
| [[dependency-injection|DI Container]] | correlato | I container DI spesso integrano AOP |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 11 | p. 183-196 | Sistemi: Cross-cutting concerns e AOP |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
