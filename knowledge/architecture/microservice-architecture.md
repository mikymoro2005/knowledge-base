# Microservice Architecture

> **Categoria**: architecture
> **Priorita**: CRITICAL
> **ID Grafo**: `microservice-architecture`

---

## Descrizione

La **Microservice Architecture** struttura un'applicazione come un insieme di servizi loosely coupled, indipendentemente distribuibili e organizzati attorno a capacita di business. Ogni servizio possiede il proprio database, il proprio team di sviluppo e il proprio ciclo di deploy. Contrasta con l'architettura monolitica, dove l'intera applicazione e un singolo deployable unit.

Caratteristiche principali: governance decentralizzata, automazione dell'infrastruttura, design for failure e organizzazione per bounded context.

## Quando usarlo

- Applicazioni complesse con moduli a basso accoppiamento naturale
- Team di sviluppo indipendenti che lavorano su domini diversi
- Necessita di scalare componenti specifici indipendentemente
- Requisiti di deployment frequenti e indipendenti per modulo
- Quando ogni servizio puo essere scritto con tecnologie diverse
- Quando si lavora in un contesto DevOps con CI/CD maturo

## Quando NON usarlo

- Applicazioni semplici con pochi moduli e bassa complessita
- Startup early-stage che devono muoversi velocemente (monolite prima)
- Team piccolo (< 5 sviluppatori) che non puo mantenere piu servizi
- Quando la latenza di rete aggiunta e inaccettabile per il dominio
- Quando non si ha maturita DevOps e automazione infrastrutturale
- Applicazioni che richiedono transazioni distribuite con forte consistenza

## Vantaggi

- **Indipendenza di deployment**: ogni servizio puo essere deployato senza coordinamento
- **Scalabilita granulare**: ogni servizio scala indipendentemente in base al carico
- **Autonomia dei team**: ogni team possiede e fa evolvere il proprio servizio
- **Isolamento dei fallimenti**: un crash in un servizio non abbatte l'intero sistema
- **Eterogeneita tecnologica**: ogni servizio puo usare lo stack piu adatto
- **Manutenibilita**: servizi piccoli e focalizzati sono piu facili da comprendere

## Svantaggi

- **Complessita distribuita**: network, latenza, serializzazione, parziali fallimenti
- **Testing end-to-end complesso**: richiede orchestrazione multi-servizio
- **Duplicazione**: logica cross-cutting ripetuta o gestita centralmente
- **Transazioni distribuite**: necessita di pattern come Saga per transazioni multi-servizio
- **Overhead operativo**: monitoring, logging, tracing distribuito
- **Data fragmentation**: query che attraversano piu database sono complesse

## Regole

1. **Un database per servizio**: ogni servizio possiede e controlla il proprio datastore — nessun servizio accede direttamente al database di un altro
2. **Bounded Context**: i confini del servizio devono allinearsi ai bounded context del dominio (DDD)
3. **API First**: ogni servizio espone API ben definite (REST, gRPC, o eventi); il contratto API viene definito prima dell'implementazione
4. **Deploy indipendente**: ogni servizio deve poter essere deployato senza modificare altri servizi
5. **Design for Failure**: il sistema deve degradare graziosamente quando un servizio fallisce
6. **Automazione**: CI/CD, infrastruttura come codice, provisioning automatizzato

## Best Practices

- Iniziare con un monolite ben progettato e migrare gradualmente con lo Strangler Fig Pattern
- Usare API Gateway come entry-point unico per cross-cutting concerns (auth, rate-limiting)
- Implementare Circuit Breaker, Retry, e Timeout per ogni chiamata remota
- Adottare Health Check endpoints per monitoring e service discovery
- Usare correlation ID nei log per tracciare le richieste attraverso i servizi
- Preferire comunicazione asincrona (eventi) per operazioni cross-service
- Versionare le API per permettere evoluzione indipendente dei servizi

## Errori comuni

- **Shared database tra servizi**: viola il principio di servizio autonomo e crea coupling
- **Naming errato dei servizi**: confini non allineati al dominio, servizi troppo piccoli (micro-services) o troppo grandi (macro-services)
- **Chiamate sincrone a catena**: A chiama B che chiama C che chiama D — aumenta latenza e accoppiamento
- **Ignorare i fallimenti parziali**: non implementare resilienza porta a cascading failures
- **Over-engineering**: microservizi per applicazioni che sarebbero perfettamente gestibili come monolite
- **Modelli di dati sconnessi**: entita duplicate o inconsistenti tra servizi senza sincronizzazione

## Esempi

### Buon esempio

```typescript
// Servizio Ordini — gestisce solo ordini, con proprio database
// Entry point API
import express from 'express';
import { orderController } from './controllers/orderController';
import { healthCheck } from './middleware/healthCheck';
import { errorHandler } from './middleware/errorHandler';

const app = express();

app.use(express.json());
app.get('/health', healthCheck);
app.use('/api/v1/orders', orderController);
app.use(errorHandler);

app.listen(3000, () => {
  console.log('Order Service running on port 3000');
});
```

```typescript
// Il servizio PAGAMENTI e separato e comunica via eventi
// Servizio Ordini pubblica evento quando ordine viene creato
import { EventPublisher } from './infrastructure/EventPublisher';

export async function createOrder(req: Request, res: Response) {
  const order = await orderService.create(req.body);

  // Pubblica evento — non chiama direttamente il servizio pagamenti
  await EventPublisher.publish('order.created', {
    orderId: order.id,
    customerId: order.customerId,
    total: order.total,
  });

  return res.status(201).json(order);
}
```

Spiegazione: Ogni servizio ha confini chiari e comunica via eventi asincroni. Il servizio Ordini non conosce il database dei pagamenti. L'evento `order.created` sara consumato dal servizio Pagamenti e da altri interessati. Questo permette deploy indipendenti e isolamento dei fallimenti.

### Cattivo esempio

```typescript
// CATTIVO: servizio Ordini con accesso diretto al database dei Pagamenti
import { Pool } from 'pg';

// Accesso diretto al database di un altro servizio
const paymentsPool = new Pool({ connectionString: process.env.PAYMENTS_DB_URL });

export async function createOrder(req: Request, res: Response) {
  const { customerId, items, paymentMethod } = req.body;

  const order = await db.query(
    'INSERT INTO orders (customer_id, items) VALUES ($1, $2) RETURNING *',
    [customerId, JSON.stringify(items)]
  );

  // VIOLAZIONE: accesso diretto al database del servizio Pagamenti
  const payment = await paymentsPool.query(
    'INSERT INTO payments (order_id, customer_id, method, status) VALUES ($1, $2, $3, $4) RETURNING *',
    [order.rows[0].id, customerId, paymentMethod, 'pending']
  );

  // Se il servizio Pagamenti cambia schema, questo codice si rompe
  return res.status(201).json({ order: order.rows[0], payment: payment.rows[0] });
}
```

Spiegazione: Il servizio Ordini accede direttamente al database dei Pagamenti, creando un forte accoppiamento. Qualsiasi modifica allo schema del database Pagamenti rompe il servizio Ordini. La corretta soluzione e comunicare via API o eventi.

## Checklist

- [ ] I confini del servizio sono allineati ai bounded context del dominio?
- [ ] Ogni servizio ha il proprio database e non vi accede direttamente da altri servizi?
- [ ] Ogni servizio e deployabile indipendentemente?
- [ ] I fallimenti parziali sono gestiti con Circuit Breaker e Retry?
- [ ] Esiste un API Gateway o BFF per cross-cutting concerns?
- [ ] Le API dei servizi sono versionate?
- [ ] Il monitoring distribuito (tracing, logging centralizzato) e implementato?
- [ ] E` stato valutato se l'architettura monolitica e piu appropriata?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Saga Pattern](../patterns/saga-pattern.md) | implementa | Le microservizi usano Saghe per transazioni distribuite |
| [API Gateway](../patterns/api-gateway.md) | implementa | API Gateway come entry point unico per i servizi |
| [Circuit Breaker](../patterns/circuit-breaker.md) | implementa | Circuit Breaker per resilienza tra servizi |
| [Service Discovery](../patterns/service-discovery.md) | implementa | Service Discovery per localizzazione dinamica dei servizi |
| [CQRS](../patterns/cqrs-pattern.md) | complementare | CQRS per separare letture e scritture in servizi complessi |
| [Strangler Fig](../patterns/strangler-fig.md) | utilizza | Migrazione incrementale da monolite a microservizi |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Microservices Patterns (C. Richardson) | 1 | 3-40 | Definizione e motivazioni |
| Microservices Patterns (C. Richardson) | 2 | 41-78 | Decomposition patterns |
| Microservices Patterns (C. Richardson) | 3 | 79-120 | Communicazione tra servizi |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
