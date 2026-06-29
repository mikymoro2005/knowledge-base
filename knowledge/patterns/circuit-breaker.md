# Circuit Breaker

> **Categoria**: pattern
> **Priorita**: CRITICAL
> **ID Grafo**: `circuit-breaker`

---

## Descrizione

Il **Circuit Breaker** e un pattern di resilienza che previene **cascading failures** in sistemi distribuiti, ispirandosi all'omonimo interruttore elettrico. Funziona monitorando le chiamate remote e aprendo il circuito quando il tasso di fallimento supera una soglia, facendo fallire immediatamente (fail-fast) le chiamate successive invece di tenerle in attesa di un timeout.

Ha tre stati: **Closed** (normale — le chiamate passano), **Open** (fallimenti > soglia — le chiamate falliscono immediatamente) e **Half-Open** (dopo un timeout di ripristino — una richiesta di prova per verificare se il servizio e tornato disponibile). Implementazioni famose: Netflix Hystrix e Resilience4j.

## Quando usarlo

- Chiamate remote a servizi esterni o interni in architettura microservizi
- Dipendenze su API di terze parti con SLA non garantiti
- Servizi che possono andare in overflow o diventare lenti sotto carico
- Sistemi in cui un fallimento a cascata (cascading failure) e un rischio reale
- Operazioni di I/O su rete: database, cache, message broker, API REST/gRPC

## Quando NON usarlo

- Operazioni locali in-process (no rete coinvolta)
- Logica business puramente computazionale senza I/O remoto
- Operazioni che devono sempre tentare anche in caso di fallimenti passati
- Sistemi dove il costo di un fallimento e trascurabile rispetto alla complessita del pattern
- Fallimenti gia gestiti a livelli inferiori (es. retry con backoff)

## Vantaggi

- **Fail-fast**: le chiamate falliscono immediatamente invece di attendere timeout, liberando risorse
- **Prevenzione cascading failures**: un servizio down non intasa gli altri servizi con richieste in attesa
- **Auto-ripristino**: il passaggio a Half-Open permette il recupero senza intervento manuale
- **Graceful degradation**: il fallback restituisce risposte cached o di default
- **Nessun thread bloccato**: a differenza dei timeout, non vengono consumate risorse aspettando

## Svantaggi

- **Complessita di tuning**: soglie, window size, timeout di ripristino richiedono calibrazione accurata
- **Stato potenzialmente stale**: una volta aperto, il circuito nega richieste anche se il servizio si e gia ripreso
- **Overhead di monitoring**: ogni chiamata va tracciata per calcolare il tasso di fallimento
- **Non sostituisce il timeout**: va usato insieme ai timeout, non al posto di essi
- **Comportamento imprevedibile in Half-Open**: la singola richiesta di prova potrebbe essere un falso positivo

## Regole

1. **Tre stati obbligatori**: Closed, Open, Half-Open. Ogni stato deve avere una transizione definita
2. **Soglia di fallimento configurabile**: il numero di fallimenti consecutivi o percentuale in una finestra temporale
3. **Timeout di ripristino**: tempo di attesa prima di passare da Open a Half-Open
4. **Half-Open limitato**: solo un numero limitato di richieste di prova (solitamente 1)
5. **Fallback sempre definito**: quando il circuito e aperto, deve essere restituita una risposta di fallback
6. **Logging obbligatorio**: ogni transizione di stato deve essere loggata per debugging e monitoring

## Best Practices

- Usare **Resilience4j** per Java o **Opossum** per Node.js come libreria matura
- Combinare Circuit Breaker con **Retry** e **Timeout** (Retry prima del Circuit Breaker)
- Configurare soglie basate sul comportamento storico del servizio (non valori arbitrari)
- Implementare un **fallback** significativo: risposta cached, risposta di default, o errore controllato
- Monitorare le metriche del Circuit Breaker (stato, chiamate, fallimenti) su dashboard
- Evitare di condividere la stessa istanza del Circuit Breaker per chiamate a servizi diversi
- Aggiungere un **health check endpoint** che espone lo stato del circuit breaker per debugging
- Testare il comportamento del Circuit Breaker in ambienti di staging con chaos engineering

## Errori comuni

- **Soglia troppo bassa**: il circuito si apre per fallimenti transitori (es. network glitch), degradando l'esperienza
- **Soglia troppo alta**: il circuito non si apre abbastanza presto, permettendo cascading failures
- **Nessun fallback**: lanciare un'eccezione invece di fornire un fallback vanifica il pattern
- **Circuit breaker senza timeout**: un timeout lungo annulla il beneficio del fail-fast
- **Dimenticare il reset**: non testare mai il recupero (Half-Open), mantenendo il servizio isolato
- **Stato condiviso**: usare lo stesso Circuit Breaker per endpoint diversi dello stesso servizio

## Esempi

### Buon esempio — Circuit Breaker con Resilience4j in Java

```java
// Circuit Breaker configurato con Resilience4j per chiamate remote
import io.github.resilience4j.circuitbreaker.CircuitBreaker;
import io.github.resilience4j.circuitbreaker.CircuitBreakerConfig;
import io.github.resilience4j.circuitbreaker.CircuitBreakerRegistry;
import io.github.resilience4j.circuitbreaker.CallNotPermittedException;

import java.time.Duration;
import java.util.function.Supplier;

public class PaymentServiceClient {
    private final CircuitBreaker circuitBreaker;
    private final PaymentGateway gateway;

    public PaymentServiceClient(PaymentGateway gateway) {
        this.gateway = gateway;

        CircuitBreakerConfig config = CircuitBreakerConfig.custom()
            .failureRateThreshold(50)                   // 50% fallimenti
            .slidingWindowSize(10)                      // finestra di 10 chiamate
            .minimumNumberOfCalls(5)                    // minimo 5 chiamate per valutare
            .waitDurationInOpenState(Duration.ofSeconds(30)) // 30s prima di Half-Open
            .permittedNumberOfCallsInHalfOpenState(1)    // 1 chiamata di prova
            .recordExceptions(IOException.class, TimeoutException.class)
            .build();

        this.circuitBreaker = CircuitBreakerRegistry.ofDefaults()
            .circuitBreaker("paymentService", config);

        // Logging delle transizioni di stato
        this.circuitBreaker.getEventPublisher()
            .onStateTransition(event ->
                logger.info("CircuitBreaker state changed: {}", event));
    }

    public PaymentResult charge(CreditCard card, Amount amount) {
        Supplier<PaymentResult> decoratedSupplier = CircuitBreaker
            .decorateSupplier(circuitBreaker, () -> gateway.charge(card, amount));

        return Try.ofSupplier(decoratedSupplier)
            .recover(this::getFallbackPaymentResult)    // Fallback
            .get();
    }

    // Fallback: restituisce risultato cached o default
    private PaymentResult getFallbackPaymentResult(Throwable t) {
        if (t instanceof CallNotPermittedException) {
            logger.warn("Circuit breaker OPEN — fallback attivato per pagamento");
        } else {
            logger.error("Chiamata fallita, attivo fallback", t);
        }
        return PaymentResult.pendingRetry("Servizio momentaneamente non disponibile");
    }
}
```

Spiegazione: Resilience4j fornisce una config robusta con finestra scorrevole di 10 chiamate, soglia del 50%, attesa di 30 secondi in stato Open e una sola chiamata di prova in Half-Open. Il fallback restituisce `PaymentResult.pendingRetry()` invece di propagare l'eccezione, permettendo al client di gestire graziosamente il fallimento senza crash.

### Cattivo esempio — Costruzione manuale senza fallback

```typescript
// CATTIVO: Circuit Breaker implementato manualmente, senza fallback
class ManualCircuitBreaker {
  private failures = 0;
  private lastFailureTime = 0;
  private readonly threshold = 3;
  private readonly timeout = 5000;
  private isOpen = false;

  async call<T>(fn: () => Promise<T>): Promise<T> {
    // ERRORE: nessuna finestra temporale — fallimenti accumulati per sempre
    if (this.isOpen && Date.now() - this.lastFailureTime < this.timeout) {
      // ERRORE: nessun fallback — lancia eccezione
      throw new Error('Circuit breaker is OPEN');
    }

    try {
      const result = await fn();
      // ERRORE: non resetta i fallimenti dopo un successo
      this.isOpen = false;
      return result;
    } catch (err) {
      this.failures++;
      this.lastFailureTime = Date.now();
      if (this.failures >= this.threshold) {
        this.isOpen = true;
      }
      // ERRORE: rilancia senza fallback
      throw err;
    }
  }
}

// Utilizzo: se il circuito e aperto, l'eccezione propaga e abbatte il chiamante
const breaker = new ManualCircuitBreaker();
try {
  await breaker.call(() => paymentGateway.charge(card, amount));
} catch (err) {
  // L'eccezione propaga senza nessun valore di fallback
  throw err;
}
```

Spiegazione: Questa implementazione manuale ha quattro problemi: (1) accumula fallimenti senza finestra temporale — se si verificano 3 fallimenti in un mese, il circuito si apre; (2) resetta solo dopo un successo invece di usare Half-Open; (3) non usa una finestra scorrevole; (4) non ha un fallback — l'eccezione propaga al chiamante, esattamente cio che il Circuit Breaker dovrebbe prevenire.

## Checklist

- [ ] Le soglie di fallimento sono configurate in base al comportamento storico del servizio?
- [ ] Il timeout di ripristino (Open → Half-Open) e configurato correttamente?
- [ ] Esiste una strategia di fallback per ogni chiamata protetta dal Circuit Breaker?
- [ ] Le metriche (stato, conteggio chiamate, fallimenti) sono esposte per monitoring?
- [ ] Il Circuit Breaker e combinato con Retry (Retry prima del CB)?
- [ ] I timeout delle chiamate sono configurati indipendentemente dal Circuit Breaker?
- [ ] L'implementazione usa una libreria matura (Resilience4j, Opossum) invece di codice custom?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | circuit-breaker incapsula una responsabilità infrastrutturale specifica |
| [[service-discovery|Service Discovery]] | RELATED_TO | circuit-breaker e service-discovery sono pattern infrastrutturali per microservizi |
| [[strangler-fig|Strangler Fig Pattern]] | RELATED_TO | circuit-breaker e strangler-fig sono pattern infrastrutturali per microservizi |
| [[api-gateway|API Gateway]] | RELATED_TO | api-gateway e circuit-breaker sono pattern infrastrutturali per microservizi |
| [Microservice Architecture](../architecture/microservice-architecture.md) | implementa | Circuit Breaker e pattern fondamentale per la resilienza nei microservizi |
| [API Gateway](../patterns/api-gateway.md) | utilizza | API Gateway usa Circuit Breaker per proteggere le route verso i servizi |
| [Service Discovery](../patterns/service-discovery.md) | complementare | Service Discovery rimuove istanze non sane, Circuit Breaker protegge da istanze lente |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Microservices Patterns (C. Richardson) | 3 | 104-108 | Circuit Breaker pattern |
| Microservices Patterns (C. Richardson) | 5 | 171-220 | Resilienza e design for failure |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
