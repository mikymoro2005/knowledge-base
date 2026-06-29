# Saga Pattern

> **Categoria**: pattern
> **Priorita**: CRITICAL
> **ID Grafo**: `saga-pattern`

---

## Descrizione

La **Saga Pattern** e un pattern architetturale per gestire transazioni distribuite senza l'uso di Two-Phase Commit (2PC). Una saga e una sequenza di transazioni locali, dove ogni transazione pubblica un evento che innesca la transazione successiva. Se una transazione fallisce, la saga esegue delle **compensation transactions** per annullare gli effetti delle transazioni precedenti.

Esistono due modalita di coordinamento: **Orchestrazione** (un Saga Orchestrator centrale dirige le transazioni) e **Coreografia** (ogni servizio reagisce agli eventi e pubblica il prossimo). La saga non fornisce isolamento (A) tra le transazioni — e necessario applicare strategie compensatorie a livello applicativo.

## Quando usarlo

- Operazioni che coinvolgono piu servizi in un'architettura a microservizi
- Casi in cui la consistenza eventuale e accettabile per il dominio
- Processi di business lunghi che richiedono coordinamento multi-servizio
- Quando 2PC non e possibile per mancanza di supporto o performance
- Order management, prenotazioni, workflow che attraversano bounded context

## Quando NON usarlo

- Quando e richiesta forte consistenza immediata (ACID tra servizi)
- Operazioni semplici che coinvolgono un singolo servizio
- Quando si puo usare un database distribuito con supporto nativo 2PC accettabile
- Sistemi dove l'eventuale inconsistenza temporanea e inaccettabile per il business
- Quando la complessita della compensazione supera i benefici della consistenza eventuale

## Vantaggi

- **No 2PC**: evita locking distribuito, deadlock e problemi di performance di 2PC
- **Consistenza eventuale**: il sistema raggiunge consistenza nel tempo senza bloccare risorse
- **Scalabilita**: ogni transazione locale puo scalare indipendentemente
- **Resilienza**: il sistema puo recuperare da fallimenti con compensazioni
- **Adatto a microservizi**: non richiede un transaction manager globale

## Svantaggi

- **Nessun isolamento ACID**: le transazioni intermedie sono visibili — servono strategie come semantic lock o compensazione
- **Complessita implementativa**: logica di compensazione e coordinamento aggiunge complessita
- **Debugging difficile**: il flusso distribuito e complesso da tracciare e debuggare
- **Idempotenza**: richiede che ogni operazione sia idempotente per gestire messaggi duplicati
- **Compensation logic**: ogni passo deve avere una compensazione corretta, aumentando il codice da mantenere

## Regole

1. **Ogni passo deve avere un passo di compensazione**: per ogni transazione locale deve esistere una transazione che ne annulli gli effetti
2. **Idempotenza**: tutti i messaggi e le operazioni devono essere idempotenti — lo stesso messaggio elaborato due volte deve produrre lo stesso risultato
3. **Eventi immutabili**: gli eventi pubblicati devono essere immutabili e memorizzati in un event store
4. **Orchestrazione per workflow complessi**: preferire orchestrazione quando il flusso ha rami, decisioni e compensazioni differenziate
5. **Coreografia per workflow lineari**: preferire coreografia quando il flusso e lineare e ogni servizio compensa autonomamente
6. **No blocking**: le saghe non devono mantenere lock su risorse — sono asincrone e eventualmente consistenti

## Best Practices

- Usare un **Saga Orchestrator** per workflow complessi con stato centrale gestito
- Implementare **retry con backoff esponenziale** per fallimenti transitori
- Usare **idempotency key** su ogni comando per garantire elaborazione exactly-once
- Monitorare lo stato della saga con un repository di stato persistente
- Aggiungere **timeout** per ogni passo della saga e gestire heartbeats
- Tenere traccia di ogni passo completato per ripristino in caso di crash dell'orchestrator
- Progettare compensazioni come operazioni inverse esatte (es. `order.cancelled` compensa `order.approved`)

## Errori comuni

- **Mancata compensazione**: non definire una compensation transaction per ogni passo, portando a dati inconsistenti
- **Operazioni non idempotenti**: elaborare due volte lo stesso messaggio causa doppie prenotazioni o addebiti
- **Timeout non configurati**: la saga rimane in attesa infinita se un servizio non risponde
- **Mescolare orchestrazione e coreografia senza criterio**: scegliere il modello sbagliato per il contesto
- **Ignorare la mancanza di isolamento**: leggere dati intermedi di una saga non completata porta a decisioni errate
- **Compensation non safe**: la compensazione stessa fallisce senza un piano di recovery

## Esempi

### Buon esempio — Saga Orchestrata (Order Processing)

```typescript
// Saga Orchestrator per la creazione di un ordine
enum SagaState { PENDING, APPROVING, RESERVING, CHARGING, COMPLETED, FAILED }
enum SagaStep { VALIDATE_ORDER, APPROVE_CREDIT, RESERVE_INVENTORY, CHARGE_PAYMENT }

class OrderSagaOrchestrator {
  private state: SagaState = SagaState.PENDING;

  async execute(orderId: string): Promise<void> {
    try {
      // Passo 1
      await this.publishCommand('order-service', 'VALIDATE_ORDER', { orderId });

      // Passo 2
      this.state = SagaState.APPROVING;
      await this.publishCommand('credit-service', 'APPROVE_CREDIT', { orderId });

      // Passo 3
      this.state = SagaState.RESERVING;
      await this.publishCommand('inventory-service', 'RESERVE_INVENTORY', { orderId });

      // Passo 4
      this.state = SagaState.CHARGING;
      await this.publishCommand('payment-service', 'CHARGE_PAYMENT', { orderId });

      this.state = SagaState.COMPLETED;
    } catch (error) {
      this.state = SagaState.FAILED;
      await this.compensate(orderId, this.getFailedStep(error));
    }
  }

  private async compensate(orderId: string, failedStep: SagaStep): Promise<void> {
    // Compensa in ordine inverso
    if (failedStep >= SagaStep.CHARGE_PAYMENT) {
      await this.publishCommand('payment-service', 'REFUND_PAYMENT', { orderId });
    }
    if (failedStep >= SagaStep.RESERVE_INVENTORY) {
      await this.publishCommand('inventory-service', 'RELEASE_INVENTORY', { orderId });
    }
    if (failedStep >= SagaStep.APPROVE_CREDIT) {
      await this.publishCommand('credit-service', 'RELEASE_CREDIT', { orderId });
    }
  }

  private async publishCommand(service: string, command: string, data: object): Promise<void> {
    // Invia comando asincrono al servizio (es. tramite message broker)
    console.log(`[Saga] Sending ${command} to ${service}`);
    // Verrebbe inviato un messaggio a un message broker
  }
}
```

Spiegazione: Il Saga Orchestrator guida il flusso passo-passo e, in caso di fallimento, esegue le compensazioni in ordine inverso. L'orchestrator mantiene lo stato della saga in un repository persistente, permettendo il ripristino in caso di crash. Ogni comando e inviato con una idempotency key per garantire exactly-once.

### Cattivo esempio — Saga senza orchestrazione ne idempotenza

```typescript
// CATTIVO: saga coreografata senza idempotenza e senza compensazioni adeguate
class OrderService {
  async onOrderCreated(event: OrderCreatedEvent): Promise<void> {
    // CHIAMATA DIRETTA: nessun messaggio, nessuna idempotency key
    await http.post('http://credit-service/api/credit/approve', {
      customerId: event.customerId,
      amount: event.total,
    });

    // ERRORE: se questa chiamata fallisce, l'ordine e gia stato creato
    // ma il credito non e stato approvato — nessuna compensazione!
  }
}

class PaymentService {
  async onCreditApproved(event: ApproveCreditEvent): Promise<void> {
    // ERRORE: se l'utente aggiorna la pagina e riprova, questa chiamata
    // viene eseguita due volte — non c'e idempotenza!
    await db.query(
      'INSERT INTO payments (order_id, amount, status) VALUES ($1, $2, $3)',
      [event.orderId, event.amount, 'completed']
    );

    // Nessuna compensazione se il passo successivo fallisce
  }
}
```

Spiegazione: Questo esempio ha tre problemi fatali: (1) la chiamata HTTP diretta invece di messaggi asincroni rende il sistema fragile, (2) la mancanza di idempotenza causa duplicati se l'evento viene riprocessato, (3) non esistono compensation transactions — se un passo fallisce, il sistema rimane in stato inconsistente senza possibilita di rollback.

## Checklist

- [ ] Ogni passo ha una compensation transaction definita?
- [ ] Tutte le operazioni sono idempotenti (stessa richiesta → stesso risultato)?
- [ ] L'orchestrator (se usato) persiste il suo stato per recovery in caso di crash?
- [ ] I timeout sono configurati per ogni passo della saga?
- [ ] Esiste un meccanismo per tracciare lo stato di ogni saga in esecuzione?
- [ ] Le compensazioni sono safe (non possono fallire o hanno un fallback)?
- [ ] E` gestito il caso di messaggi duplicati (esactly-once semantics)?
- [ ] Il modello di isolamento (compensazione, semantic lock) e adeguato al dominio?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | saga-pattern separa nettamente read e write / eventi / transazioni distribuite |
| [[microservice-architecture|Microservice Architecture]] | RELATED_TO | saga-pattern è un pattern comune nelle architetture a microservizi |
| [[event-sourcing|Event Sourcing]] | RELATED_TO | Saga può usare eventi per coordinare transazioni distribuite |
| [Microservice Architecture](../architecture/microservice-architecture.md) | contesto | Le saghe risolvono transazioni distribuite in microservizi |
| [CQRS](../patterns/cqrs-pattern.md) | complementare | CQRS + Event Sourcing si integrano con le saghe per auditing |
| [API Gateway](../patterns/api-gateway.md) | indipendente | API Gateway non partecipa alla saga ma e l'entry point |
| [Circuit Breaker](../patterns/circuit-breaker.md) | complementare | Circuit Breaker protegge le chiamate tra passi della saga |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Microservices Patterns (C. Richardson) | 4 | 121-170 | Saga pattern fundamentals |
| Microservices Patterns (C. Richardson) | 4 | 143-165 | Orchestration vs Choreography |
| Microservices Patterns (C. Richardson) | 5 | 171-220 | Saghe e design for failure |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
