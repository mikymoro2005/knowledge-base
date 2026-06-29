# Service Discovery

> **Categoria**: pattern
> **Priorita**: HIGH
> **ID Grafo**: `service-discovery`

---

## Descrizione

Il **Service Discovery** e un pattern che permette la localizzazione dinamica delle istanze dei microservizi in ambienti dove gli indirizzi di rete non sono noti a priori (container, auto-scaling, cloud). Invece di utilizzare URL statici o IP fissi, i servizi si registrano in un **service registry** e i client interrogano il registry per trovare le istanze disponibili.

Due approcci principali: **Client-side discovery** (il client interroga direttamente il registry — es. Consul, Eureka, Zookeeper) e **Server-side discovery** (un load balancer interroga il registry e instrada — es. Kubernetes, AWS ELB). La registrazione puo essere **Self-registration** (il servizio si registra da solo) o **Third-party registration** (un registrar esterno monitora e registra le istanze).

## Quando usarlo

- Ambienti dinamici con scaling automatico orizzontale
- Architetture containerizzate (Kubernetes, Docker Swarm)
- Deploy in cloud con IP e porte variabili (AWS, GCP, Azure)
- Microservizi con istanze multiple che vanno e vengono dinamicamente
- Sistemi dove la configurazione statica degli indirizzi non e fattibile o manutenibile
- Bilanciamento del carico a livello applicativo o di infrastruttura

## Quando NON usarlo

- Ambienti statici con IP noti e immutabili (es. deploy su macchine fisse on-premise)
- Applicazioni con singola istanza per servizio
- Sistemi dove un load balancer statico (es. nginx.conf manuale) e sufficiente
- Deployment molto piccoli (< 5 servizi) dove la complessita del registry non si giustifica
- Prototipi e MVP dove velocita di sviluppo e piu importante della resilienza

## Vantaggi

- **Localizzazione dinamica**: i client trovano automaticamente le istanze disponibili senza configurazione
- **Health-aware**: le istanze non sane vengono rimosse automaticamente dal registry
- **Bilanciamento del carico**: client-side discovery distribuisce il carico tra le istanze
- **Scaling trasparente**: nuove istanze vengono registrate e scoperte senza cambi di configurazione
- **Deployment zero-downtime**: le vecchie istanze vengono rimosse man mano che le nuove diventano disponibili

## Svantaggi

- **Dipendenza dal registry**: se il registry cade, i servizi non possono essere localizzati
- **Latenza aggiuntiva**: ogni chiamata richiede la risoluzione dell'indirizzo (mitigabile con caching)
- **Complessita operativa**: gestire un cluster Consul/Eureka/Zookeeper aggiunge overhead
- **Stale data**: il registry puo contenere indirizzi non aggiornati se il servizio crasha senza deregistrarsi
- **Client-side complexity**: il client deve implementare la logica di discovery e load balancing

## Regole

1. **Health checks obbligatori**: ogni istanza deve avere un health check endpoint verificato periodicamente dal registry
2. **Heartbeat o TTL**: le istanze devono inviare heartbeat al registry o avere un TTL con rinnovo
3. **Cache locale**: il client deve mantenere una cache locale del registry per ridurre la latenza e come fallback
4. **Deregistrazione su shutdown**: le istanze devono deregistrarsi prima di fermarsi (graceful shutdown)
5. **Registry HA**: il service registry deve essere un cluster ad alta disponibilita
6. **Selettori di servizio**: il client o load balancer deve selezionare l'istanza con una strategia (round-robin, least connections, random)

## Best Practices

- In ambienti Kubernetes, usare il **built-in Service Discovery** (kube-dns/CoreDNS) invece di registry esterni
- Per ambienti non-Kubernetes, usare **Consul** come registry maturo con health checks e DNS integrati
- Implementare **caching lato client** con TTL breve (es. 10-30 secondi) per ridurre la dipendenza dal registry
- Combinare Service Discovery con **Circuit Breaker** — se l'istanza scelta fallisce, riprovare su un'altra
- Usare **Self-registration** per ambienti semplici e **Third-party registration** per ambienti complessi
- Monitorare le metriche del registry (numero istanze, health check failures, latenza risoluzione)
- Avere un **fallback DNS** o configurazione statica nel caso il registry non sia raggiungibile

## Errori comuni

- **Cache scaduta o assente**: ogni richiesta interroga il registry, aumentando latenza e carico
- **TTL troppo lungo**: il registry mantiene istanze morte per troppo tempo, causando fallimenti
- **Health check inefficace**: controllo che non verifichi lo stato reale (es. solo se il processo e vivo, non se risponde)
- **Nessun graceful shutdown**: l'istanza muore senza deregistrarsi, lasciando indirizzi stale
- **Registry single point of failure**: un singolo nodo Consul/Eureka senza replica
- **Ignorare le partizioni di rete**: un registry non raggiungibile blocca tutto il sistema — cache locale come fallback
- **Mischiare self-registration e third-party registration**: inconsistenze nel registry

## Esempi

### Buon esempio — Client-Side Discovery con Eureka

```java
// Client-Side Service Discovery con Spring Cloud + Eureka
// Configurazione del client Eureka (application.yml)
/*
eureka:
  client:
    serviceUrl:
      defaultZone: http://eureka-server:8761/eureka/
    fetch-registry: true
    registry-fetch-interval-seconds: 10
  instance:
    prefer-ip-address: true
    health-check-url-path: /actuator/health
    lease-renewal-interval-in-seconds: 30
    lease-expiration-duration-in-seconds: 90
*/

// Client che chiama un servizio scoperto dinamicamente
@Service
public class OrderServiceClient {
    // Inietta un RestTemplate configurato con discovery
    @Autowired
    @LoadBalanced
    private RestTemplate restTemplate;

    // Il nome "ORDER-SERVICE" viene risolto dinamicamente da Eureka
    public Order getOrder(String orderId) {
        try {
            // Chiamata a ORDER-SERVICE — Eureka risolve l'indirizzo
            // e RestTemplate applica load balancing (round-robin)
            return restTemplate.getForObject(
                "http://ORDER-SERVICE/api/v1/orders/{id}",
                Order.class,
                orderId
            );
        } catch (HttpClientErrorException.NotFound e) {
            return null;
        } catch (Exception e) {
            // Fallback: se ORDER-SERVICE non e raggiungibile
            logger.error("Order service unavailable", e);
            throw new ServiceUnavailableException("Order service unavailable");
        }
    }
}

// Istanza del servizio che si auto-registra
@SpringBootApplication
@EnableDiscoveryClient  // Si registra automaticamente su Eureka all'avvio
public class OrderServiceApplication {
    public static void main(String[] args) {
        SpringApplication.run(OrderServiceApplication.class, args);
    }

    // Endpoint di health check
    @GetMapping("/actuator/health")
    public ResponseEntity<Map<String, String>> health() {
        // Verifica che il database sia raggiungibile
        if (databaseHealthCheck()) {
            return ResponseEntity.ok(Map.of("status", "UP"));
        }
        return ResponseEntity.status(503).body(Map.of("status", "DOWN"));
    }
}
```

Spiegazione: L'annotazione `@EnableDiscoveryClient` fa registrare automaticamente l'istanza su Eureka all'avvio. Il `RestTemplate` con `@LoadBalanced` risolve il nome logico `ORDER-SERVICE` in un indirizzo IP reale usando il registry Eureka e applica round-robin tra le istanze. Health check periodico rimuove le istanze non sane dal registry.

### Cattivo esempio — IP statici senza Service Discovery

```typescript
// CATTIVO: indirizzi hard-coded — non resilienti, non scalabili
const ORDER_SERVICE_URL = 'http://10.0.1.25:3001';
const PAYMENT_SERVICE_URL = 'http://10.0.1.26:3002';
const INVENTORY_SERVICE_URL = 'http://10.0.1.27:3003';

export class ApiClient {
  async createOrder(data: CreateOrderRequest): Promise<OrderResponse> {
    // ERRORE: IP hard-coded — se il servizio viene spostato o scalato, si rompe
    const response = await fetch(`${ORDER_SERVICE_URL}/api/v1/orders`, {
      method: 'POST',
      body: JSON.stringify(data),
      headers: { 'Content-Type': 'application/json' },
    });

    if (!response.ok) {
      // ERRORE: nessun retry su altra istanza — anche se ce ne sono altre
      throw new Error(`Order service returned ${response.status}`);
    }

    return response.json();
  }

  async processPayment(orderId: string): Promise<PaymentResponse> {
    // ERRORE: IP fisso — se il servizio scala a 3 istanze,
    // tutto il traffico va comunque su 10.0.1.26
    const response = await fetch(`${PAYMENT_SERVICE_URL}/api/v1/payments`, {
      method: 'POST',
      body: JSON.stringify({ orderId }),
      headers: { 'Content-Type': 'application/json' },
    });
    return response.json();
  }
}
```

Spiegazione: Tre problemi fatali: (1) gli IP sono hard-coded — se i servizi vengono riavviati su IP diversi, tutto si rompe; (2) l'Auto-scaling e inutile — se OrderService scala a 10 istanze, il client continua a chiamare solo `10.0.1.25`; (3) nessuna health-awareness — il client non sa se l'istanza e viva e continua a chiamarla anche se e down. Con Service Discovery, il nome logico `ORDER-SERVICE` verrebbe risolto in tutte le istanze sane.

## Checklist

- [ ] Il service registry e ad alta disponibilita (cluster, non singolo nodo)?
- [ ] Ogni servizio implementa un health check endpoint?
- [ ] I client hanno una cache locale del registry con TTL configurato?
- [ ] Esiste un fallback se il registry non e raggiungibile (DNS, IP fissi)?
- [ ] Le istanze si deregistrano durante graceful shutdown?
- [ ] E` definita una strategia di selezione delle istanze (round-robin, least connections)?
- [ ] Il TTL e l'intervallo di heartbeat sono configurati appropriatamente?
- [ ] Sono combinate Service Discovery e Circuit Breaker per resilienza?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | service-discovery incapsula una responsabilità infrastrutturale specifica |
| [[circuit-breaker|Circuit Breaker]] | RELATED_TO | circuit-breaker e service-discovery sono pattern infrastrutturali per microservizi |
| [[strangler-fig|Strangler Fig Pattern]] | RELATED_TO | service-discovery e strangler-fig sono pattern infrastrutturali per microservizi |
| [[api-gateway|API Gateway]] | RELATED_TO | api-gateway e service-discovery sono pattern infrastrutturali per microservizi |
| [Microservice Architecture](../architecture/microservice-architecture.md) | contesto | Service Discovery abilita la localizzazione dinamica nei microservizi |
| [API Gateway](../patterns/api-gateway.md) | utilizza | API Gateway usa Service Discovery per instradare ai servizi |
| [Circuit Breaker](../patterns/circuit-breaker.md) | complementare | Circuit Breaker protegge da istanze non sane scoperte dal registry |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Microservices Patterns (C. Richardson) | 5 | 209-212 | Service Discovery patterns |
| Microservices Patterns (C. Richardson) | 5 | 212-215 | Client-side vs Server-side discovery |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
