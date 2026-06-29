# CQRS — Command Query Responsibility Segregation

> **Categoria**: pattern
> **Priorita**: HIGH
> **ID Grafo**: `cqrs-pattern`

---

## Descrizione

Il **CQRS (Command Query Responsibility Segregation)** e un pattern architetturale che separa le operazioni di lettura (Queries) dalle operazioni di scrittura (Commands) utilizzando modelli distinti. Il **write model** gestisce i comandi che mutano lo stato, mentre il **read model** gestisce le query che leggono dati. Ogni modello puo essere ottimizzato indipendentemente: il write model per la consistenza e l'integrita, il read model per performance di lettura e query complesse.

CQRS e spesso abbinato a **Event Sourcing** per ricostruire lo stato corrente dal flusso di eventi, ma puo essere implementato anche senza. Il pattern introduce consistenza eventuale tra i due modelli.

## Quando usarlo

- Applicazioni con carichi di lettura e scrittura asimmetrici (es. molte letture, poche scritture)
- Domini complessi dove il modello di lettura e molto diverso dal modello di scrittura
- Necessita di query performanti che richiedono denormalizzazione o viste specifiche
- Quando si usa Event Sourcing come meccanismo di persistenza
- Sistemi con requisiti di auditing e tracciabilita completi delle modifiche
- Team che vogliono separare le responsabilita di lettura e scrittura a livello architetturale

## Quando NON usarlo

- Applicazioni CRUD semplici dove il modello di lettura e uguale al modello di scrittura
- Quando la consistenza immediata tra lettura e scrittura e un requisito stretto
- Team piccolo senza esperienza del pattern — la complessita aggiuntiva e significativa
- Domini semplici dove un modello unico e sufficiente
- Quando la latenza di propagazione (consistenza eventuale) e inaccettabile per il dominio

## Vantaggi

- **Modelli ottimizzati indipendentemente**: read model denormalizzato per performance, write model normalizzato per integrita
- **Scalabilita indipendente**: read model e write model scalano separatamente in base al carico
- **Query semplificate**: il read model puo essere progettato specificamente per le query necessarie, eliminando JOIN complessi
- **Sicurezza granulare**: permessi diversi per lettura e scrittura sullo stesso dato
- **Auditing naturale**: ogni comando e un intento esplicito — tracciabile ed event-sourcabile
- **Flessibilita tecnologica**: read e write model possono usare database diversi (SQL per scritture, NoSQL per letture)

## Svantaggi

- **Consistenza eventuale**: il read model non riflette immediatamente le scritture — esiste una finestra di inconsistenza
- **Complessita aumentata**: due modelli, sincronizzazione, infrastruttura di messaggistica
- **Duplicazione logica**: la logica di validazione e talvolta duplicata o divisa tra i due lati
- **Overhead operativo**: gestire due datastore, sincronizzazione, monitoring della propagazione
- **Non adatto a CRUD semplice**: il costo del pattern non si ripaga su operazioni semplici
- **Learning curve**: il team deve comprendere e adottare il pattern correttamente

## Regole

1. **Commands e Queries non devono mescolarsi**: un metodo non deve mai leggere e scrivere nello stesso handler
2. **Il comando e un intento**: i comandi rappresentano un'intenzione (es. `ChangeShippingAddress`, non `UpdateCustomer`)
3. **La query non ha side effects**: le query non devono mai modificare lo stato del sistema
4. **Sincronizzazione asincrona**: il read model viene aggiornato dopo che il write model ha accettato il comando
5. **Idempotenza dei comandi**: lo stesso comando eseguito piu volte deve produrre lo stesso risultato
6. **Validazione sul write side**: ogni comando deve essere validato prima di essere eseguito

## Best Practices

- Separare fisicamente read model e write model (database diversi o tabelle separate)
- Usare **Event Sourcing** come sorgente di verita e proiettare il read model dagli eventi
- Denormalizzare il read model per rispondere esattamente alle query necessarie
- Implementare **idempotency key** sui comandi per prevenire duplicati
- Monitorare il lag del read model per rilevare problemi di sincronizzazione
- Partire con CQRS solo sui servizi che ne traggono reale beneficio (non su tutto il sistema)
- Abbinare a **Eventual Consistency** con strategie di compensazione quando serve consistenza piu forte

## Errori comuni

- **CQRS dove non serve**: introdurre CQRS in applicazioni CRUD semplici senza bisogno reale
- **Ignorare la consistenza eventuale**: il frontend non gestisce lo stato intermedio tra comando e aggiornamento del read model
- **Command non validato**: accettare un comando senza validazione business sul write side
- **Read model troppo complesso**: replicare la stessa struttura del write model senza ottimizzazione
- **Sincronizzazione sincrona**: il write model attende l'aggiornamento del read model, annullando i benefici
- **Mancanza di idempotenza**: lo stesso comando eseguito due volte crea stati inconsistenti

## Esempi

### Buon esempio — CQRS con read model denormalizzato

```typescript
// ── WRITE SIDE ──
// Command handler: esegue la logica business e pubblica l'evento
interface Command {
  type: string;
  data: Record<string, unknown>;
  idempotencyKey: string;
}

class OrderCommandHandler {
  async handlePlaceOrder(command: Command): Promise<void> {
    const { customerId, items, shippingAddress } = command.data as PlaceOrderData;

    // Validazione business
    const customer = await this.customerRepository.findById(customerId);
    if (!customer || !customer.canPlaceOrder()) {
      throw new Error('Customer cannot place order');
    }

    // Persistenza sul write model (normalizzato)
    const order = new Order({
      customerId,
      items: items.map(i => new OrderItem(i.productId, i.quantity, i.price)),
      shippingAddress,
      status: OrderStatus.PLACED,
    });
    await this.orderRepository.save(order);

    // Pubblica evento per aggiornare il read model
    await this.eventBus.publish('order.placed', {
      orderId: order.id,
      customerId: order.customerId,
      items: order.items,
      total: order.total,
      status: order.status,
      createdAt: order.createdAt,
    });
  }
}

// ── READ SIDE ──
// Projector: ascolta gli eventi e aggiorna il read model denormalizzato
class OrderProjector {
  async onOrderPlaced(event: OrderPlacedEvent): Promise<void> {
    // Read model denormalizzato con join precalcolati
    await this.readDB.query(
      `INSERT INTO order_summaries (id, customer_name, total_items, total_amount, status, created_at)
       VALUES ($1, $2, $3, $4, $5, $6)
       ON CONFLICT (id) DO UPDATE SET status = $5`,
      [
        event.orderId,
        event.customerName,           // denormalizzato dal servizio clienti
        event.items.length,
        event.total,
        event.status,
        event.createdAt,
      ]
    );
  }
}

// Query handler: usa il read model ottimizzato
class OrderQueryHandler {
  async getOrderSummary(orderId: string): Promise<OrderSummary> {
    // Query semplice su tabella denormalizzata — nessun JOIN complesso
    const result = await this.readDB.query(
      'SELECT * FROM order_summaries WHERE id = $1',
      [orderId]
    );
    return result.rows[0];
  }

  async getRecentOrders(limit: number): Promise<OrderSummary[]> {
    const result = await this.readDB.query(
      'SELECT * FROM order_summaries ORDER BY created_at DESC LIMIT $1',
      [limit]
    );
    return result.rows;
  }
}
```

Spiegazione: Il write model (OrderCommandHandler) gestisce la logica business complessa e pubblica eventi. Il read model (OrderProjector) ascolta gli eventi e aggiorna una vista denormalizzata `order_summaries` con campi precalcolati come `customer_name` e `total_amount`. La query (OrderQueryHandler) e semplicissima — una SELECT senza JOIN — offrendo performance ottimali.

### Cattivo esempio — CRUD senza CQRS dove servirebbe

```typescript
// CATTIVO: unico modello che mescola comandi e query complesse
class OrderModel {
  // Comando: modifica stato
  async updateStatus(orderId: string, status: string): Promise<void> {
    await db.query('UPDATE orders SET status = $1 WHERE id = $2', [status, orderId]);
  }

  // Query complessa con JOIN su 5 tabelle
  async getOrderDashboard(filters: DashboardFilters): Promise<DashboardData> {
    // Ogni volta che si carica la dashboard, esegue JOIN pesanti
    const result = await db.query(`
      SELECT
        o.id, o.status, o.created_at,
        c.name AS customer_name, c.email,
        COUNT(oi.id) AS total_items,
        SUM(oi.price * oi.quantity) AS total_amount,
        p.status AS payment_status,
        s.status AS shipping_status,
        a.street, a.city
      FROM orders o
      JOIN customers c ON o.customer_id = c.id
      JOIN order_items oi ON oi.order_id = o.id
      LEFT JOIN payments p ON p.order_id = o.id
      LEFT JOIN shipments s ON s.order_id = o.id
      LEFT JOIN addresses a ON a.id = o.shipping_address_id
      WHERE o.created_at BETWEEN $1 AND $2
        AND ($3::text IS NULL OR o.status = $3)
      GROUP BY o.id, c.id, p.id, s.id, a.id
      ORDER BY o.created_at DESC
    `, [filters.dateFrom, filters.dateTo, filters.status]);

    return result.rows;
  }
}
```

Spiegazione: Questo modello unico esegue una query massiccia con 5 JOIN ogni volta che la dashboard viene caricata. Con CQRS, il read model denormalizzato avrebbe una tabella `order_dashboard` precalcolata con tutti i dati gia aggregati — la query sarebbe `SELECT * FROM order_dashboard WHERE ...` senza JOIN, molto piu performante.

## Checklist

- [ ] Esiste una reale asimmetria tra carichi di lettura e scrittura per giustificare CQRS?
- [ ] Commands e Queries sono separati in handler distinti?
- [ ] Il comando e validato sul write side prima di essere eseguito?
- [ ] I comandi sono idempotenti?
- [ ] Il read model e ottimizzato per le query specifiche (denormalizzato)?
- [ ] La sincronizzazione e asincrona?
- [ ] Il frontend gestisce la consistenza eventuale (es. loading states, ottimismo)?
- [ ] E` stato valutato l'abbinamento con Event Sourcing per la sorgente di verita?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | cqrs-pattern separa nettamente read e write / eventi / transazioni distribuite |
| [[microservice-architecture|Microservice Architecture]] | RELATED_TO | cqrs-pattern è un pattern comune nelle architetture a microservizi |
| [Saga Pattern](../patterns/saga-pattern.md) | complementare | CQRS e saghe collaborano per transazioni distribuite |
| [Microservice Architecture](../architecture/microservice-architecture.md) | contesto | CQRS si applica spesso in contesto microservizi |
| [API Gateway](../patterns/api-gateway.md) | indipendente | API Gateway puo instradare comandi e query a servizi diversi |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Microservices Patterns (C. Richardson) | 7 | 267-304 | CQRS pattern |
| Microservices Patterns (C. Richardson) | 7 | 289-304 | CQRS con Event Sourcing |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
