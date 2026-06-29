# API Gateway

> **Categoria**: pattern
> **Priorita**: CRITICAL
> **ID Grafo**: `api-gateway`

---

## Descrizione

L'**API Gateway** e un pattern architetturale che introduce un **single entry point** per tutte le richieste dei client verso un sistema a microservizi. Il gateway si occupa di instradare le richieste ai servizi appropriati e gestire cross-cutting concerns come autenticazione, rate limiting, logging e trasformazione di richieste/risposte.

Il pattern si estende con il **Backend for Frontend (BFF)**, dove viene creato un gateway specifico per ogni tipo di client (web, mobile, smartwatch, IoT), ognuno ottimizzato per le esigenze del device specifico. L'API Gateway previene che i client chiamino direttamente molteplici servizi, riducendo la latenza e nascondendo la complessita del sistema sottostante.

## Quando usarlo

- Architettura a microservizi con servizi multipli esposti a client esterni
- Multipli client diversi (web, mobile, desktop) che accedono agli stessi servizi
- Necessita di gestire cross-cutting concerns centralizzati (auth, rate limiting, logging)
- Servizi che espongono API non ottimizzate per i client specifici
- Sistemi dove la latenza di rete deve essere minimizzata aggregando risposte multiple

## Quando NON usarlo

- Applicazioni monolitiche semplici dove un singolo servizio basta
- Singolo client e servizio con API gia ottimizzate — il gateway e overhead inutile
- Team piccolo che non puo mantenere un ulteriore componente infrastrutturale
- Quando la latenza aggiunta dal gateway (anche minima) e inaccettabile
- Sistemi dove ogni servizio e gia esposto con API perfettamente ottimizzate per tutti i client

## Vantaggi

- **Single entry point**: semplifica la sicurezza, il monitoring e la gestione delle API
- **Cross-cutting centralizzato**: auth, rate limiting, logging, CORS, caching in un unico posto
- **Aggregazione risposte**: combina risposte da piu servizi in una singola risposta (composite API)
- **Trasformazione**: adatta protocolli e formati (es. XML → JSON) o versioni API
- **BFF**: ogni client ha un gateway ottimizzato — payload minimo per mobile, dati completi per web
- **Astrazione posizione client**: i client non conoscono la topologia dei servizi interni

## Svantaggi

- **Single point of failure**: se il gateway cade, tutto il sistema e irraggiungibile (serve HA)
- **Collo di bottiglia**: tutto il traffico passa attraverso il gateway — deve scalare orizzontalmente
- **Complessita aggiuntiva**: un componente in piu da sviluppare, deployare e mantenere
- **Rischio di monolite**: il gateway puo crescere in modo incontrollato accumulando logica
- **Latenza aggiuntiva**: ogni richiesta attraversa un hop di rete extra
- **BFF moltiplicato**: ogni client richiede un gateway separato, aumentando il numero di componenti

## Regole

1. **Il gateway instrada, non implementa logica business**: la logica applicativa appartiene ai servizi, non al gateway
2. **Stateless**: il gateway non deve mantenere stato applicativo — deve scalare orizzontalmente
3. **Caching delle risposte non volatili**: riduce il carico sui servizi interni
4. **Rate limiting per client**: ogni client deve avere limiti configurabili per prevenire abusi
5. **BFF per client diversi**: mobile, web, IoT con esigenze diverse meritano gateway separati
6. **Graceful degradation**: se un servizio a valle non risponde, il gateway deve degradare (non crashare)

## Best Practices

- Utilizzare un API Gateway maturo (Kong, Zuul/Spring Cloud Gateway, Envoy, Traefik)
- Implementare il **Backend for Frontend** (BFF) per ogni famiglia di client diversa
- Mantenere il gateway leggero: la logica business complessa va nei servizi
- Usare **Circuit Breaker** e **Retry** sulle route del gateway verso i servizi interni
- Esporre metriche del gateway (richieste/sec, errori, latenza) per monitoring
- Implementare **autenticazione e autorizzazione** a livello gateway (JWT validation)
- Versionare le API nel gateway per supportare rollout graduali e backward compatibility
- Preferire soluzioni dichiarative (YAML config) invece di codice per definire le route

## Errori comuni

- **Gateway diventato monolite**: accumulare troppa logica nel gateway (business logic, validazioni pesanti)
- **Troppo pochi BFF**: usare un gateway unico sia per mobile che web, con payload non ottimizzati
- **Troppi BFF**: creare un gateway per ogni singolo client (es. web, mobile, tablet, TV, IoT — 5 gateway)
- **Mancata resilienza**: il gateway non implementa Circuit Breaker verso i servizi — un servizio down blocca tutto
- **Single point of failure non mitigato**: un solo gateway senza replica e load balancer
- **Ignorare le metriche**: gateway senza monitoring— difficile capire colli di bottiglia e fallimenti

## Esempi

### Buon esempio — API Gateway con BFF in TypeScript

```typescript
// ── API Gateway (Express) per client Web ──
import express from 'express';
import { createProxyMiddleware } from 'http-proxy-middleware';
import { authenticate } from './middleware/authenticate';
import { rateLimiter } from './middleware/rateLimiter';
import { requestLogger } from './middleware/requestLogger';
import { circuitBreaker } from './middleware/circuitBreaker';

const webGateway = express();

// Middleware globali — cross-cutting concerns
webGateway.use(requestLogger);
webGateway.use(authenticate);      // JWT validation centralizzata
webGateway.use(rateLimiter({       // Rate limiting per client
  windowMs: 60_000,
  max: 100,
}));

// Route verso i servizi interni
webGateway.use('/api/v1/orders', circuitBreaker, createProxyMiddleware({
  target: 'http://order-service:3001',
  changeOrigin: true,
  timeout: 5000,
}));

webGateway.use('/api/v1/products', circuitBreaker, createProxyMiddleware({
  target: 'http://product-service:3002',
  changeOrigin: true,
  timeout: 5000,
}));

webGateway.use('/api/v1/users', circuitBreaker, createProxyMiddleware({
  target: 'http://user-service:3003',
  changeOrigin: true,
  timeout: 3000,
}));

// Composizione: aggrega dati da piu servizi
webGateway.get('/api/v1/dashboard', circuitBreaker, async (req, res) => {
  try {
    const [user, orders, products] = await Promise.all([
      fetch('http://user-service:3003/api/v1/users/me', {
        headers: { Authorization: req.headers.authorization! },
      }),
      fetch('http://order-service:3001/api/v1/orders?limit=5', {
        headers: { Authorization: req.headers.authorization! },
      }),
      fetch('http://product-service:3002/api/v1/products/featured'),
    ]);

    res.json({
      user: await user.json(),
      recentOrders: await orders.json(),
      featuredProducts: await products.json(),
    });
  } catch (err) {
    // Graceful degradation: se un servizio fallisce, restituisce errore parziale
    res.status(503).json({
      error: 'Dati parzialmente disponibili',
    });
  }
});

webGateway.listen(8080, () => {
  console.log('Web API Gateway running on port 8080');
});
```

Spiegazione: Questo API Gateway centralizza autenticazione, rate limiting e logging. Le route sono configurate con Circuit Breaker per resilienza. L'endpoint `/api/v1/dashboard` aggrega dati da tre servizi in una singola risposta, ottimizzata per il client web. In caso di fallimento, degrada graziosamente invece di crashare.

### Cattivo esempio — Gateway sovraccarico di logica business

```typescript
// CATTIVO: API Gateway che contiene logica business complessa
app.post('/api/v1/checkout', async (req, res) => {
  const { customerId, items, paymentMethod, shippingAddress } = req.body;

  // ERRORE: validazione business nel gateway
  if (!customerId || !items || items.length === 0) {
    return res.status(400).json({ error: 'Invalid order' });
  }

  // ERRORE: logica di credito nel gateway
  const hasCredit = await creditService.checkCredit(customerId);
  if (!hasCredit) {
    return res.status(402).json({ error: 'Insufficient credit' });
  }

  // ERRORE: logica di inventario nel gateway
  for (const item of items) {
    const available = await inventoryService.checkStock(item.productId);
    if (!available) {
      return res.status(409).json({ error: `Product ${item.productId} unavailable` });
    }
  }

  // ERRORE: logica di pagamento nel gateway
  const payment = await paymentService.charge(paymentMethod, calculateTotal(items));
  if (!payment.success) {
    return res.status(402).json({ error: 'Payment failed' });
  }

  // ERRORE: logica di creazione ordine nel gateway
  const order = await orderService.create(customerId, items, payment.id);
  res.status(201).json(order);
});
```

Spiegazione: Questo gateway sta implementando la logica business dell'intero checkout (validazione, credito, inventario, pagamento, creazione ordine). Se cresce, diventa un monolite — esattamente cio che i microservizi dovrebbero evitare. La corretta soluzione e delegare al **OrderSagaOrchestrator** o inoltrare la richiesta all'Order Service che coordina il flusso.

## Checklist

- [ ] Il gateway instrada e non implementa logica business?
- [ ] Sono previsti BFF distinti per client con esigenze diverse (web, mobile)?
- [ ] Il gateway e stateless e puo scalare orizzontalmente?
- [ ] Autenticazione e autorizzazione sono centralizzate nel gateway?
- [ ] Il rate limiting e configurato per client/app diverso?
- [ ] Circuit Breaker e Retry sono configurati sulle route verso i servizi?
- [ ] Il gateway e monitorato (metriche, logging, health check)?
- [ ] Esiste un'architettura HA per evitare single point of failure?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | api-gateway incapsula una responsabilità infrastrutturale specifica |
| [[circuit-breaker|Circuit Breaker]] | RELATED_TO | api-gateway e circuit-breaker sono pattern infrastrutturali per microservizi |
| [[service-discovery|Service Discovery]] | RELATED_TO | api-gateway e service-discovery sono pattern infrastrutturali per microservizi |
| [[strangler-fig|Strangler Fig Pattern]] | RELATED_TO | api-gateway e strangler-fig sono pattern infrastrutturali per microservizi |
| [Microservice Architecture](../architecture/microservice-architecture.md) | implementa | API Gateway e il punto di ingresso dei microservizi |
| [Circuit Breaker](../patterns/circuit-breaker.md) | utilizza | Circuit Breaker protegge le route gateway → servizi |
| [Service Discovery](../patterns/service-discovery.md) | utilizza | API Gateway usa Service Discovery per localizzare i servizi |
| [BFF — Backend for Frontend](../architecture/microservice-architecture.md) | estende | BFF estende API Gateway per client-specifici |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Microservices Patterns (C. Richardson) | 6 | 221-266 | API Gateway pattern |
| Microservices Patterns (C. Richardson) | 6 | 236-240 | Backend for Frontend (BFF) |
| Microservices Patterns (C. Richardson) | 6 | 240-258 | Implementazione Gateway |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
