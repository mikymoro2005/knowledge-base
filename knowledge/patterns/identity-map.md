# Identity Map

> **Categoria**: pattern
> **Priorità**: HIGH
> **ID Grafo**: `identity-map`

---

## Descrizione

Garantisce che ogni oggetto venga caricato una sola volta per sessione, mantenendo una mappa (Identity Map) di tutti gli oggetti caricati. Quando si richiede un oggetto per ID, l'Identity Map controlla prima nella mappa: se l'oggetto è già presente, lo restituisce; altrimenti lo carica dal database e lo aggiunge alla mappa. Questo previene loading duplicato, garantisce che le modifiche siano coerenti (due riferimenti alla stessa entità puntano allo stesso oggetto in memoria) e protegge da aggiornamenti inconsistenti. È tipicamente usato all'interno della Unit of Work. Hibernate first-level cache (Session cache) è un'implementazione di Identity Map.

## Quando usarlo

- Applicazioni con Data Mapper e Domain Model dove lo stesso oggetto potrebbe essere caricato più volte in una transazione
- Ogni volta che si usa Unit of Work: l'Identity Map è parte integrante del meccanismo di tracking
- Sistemi dove due operazioni nella stessa transazione potrebbero caricare la stessa entità
- Applicazioni con sessioni lunghe (long-running conversations) con optimistic locking
- Performance sensitive: evitare caricamenti duplicati riduce query al database
- Framework ORM (Hibernate Session, EF DbContext) — l'Identity Map è built-in

## Quando NON usarlo

- Applicazioni stateless dove ogni richiesta carica oggetti freschi (nessuna sessione lunga)
- Sistemi di sola lettura (read models, report) dove caricamenti duplicati non causano problemi di consistenza
- Operazioni batch massive dove l'Identity Map consumerebbe troppa memoria
- Script monouso (import, migration) dove non c'è interazione progressiva
- Applicazioni che usano Active Record senza transazioni complesse (ogni operazione carica e salva subito)

## Vantaggi

- Consistenza in memoria: garantisce che tutte le modifiche a un'entità siano visibili a tutti i riferimenti nella sessione
- Performance: evita query duplicate per la stessa entità nella stessa sessione
- Integrità transazionale: previene perdite di update dovute a copie multiple della stessa entità
- Fondamento per Unit of Work: l'Identity Map è la base su cui la Unit of Work traccia le modifiche
- Riduzione del carico database: meno query per la stessa entità
- Supporto per caching: la first-level cache di Hibernate è un Identity Map integrata

## Svantaggi

- Consumo di memoria: gli oggetti caricati rimangono in memoria per tutta la durata della sessione
- Stale data: un oggetto nell'Identity Map può diventare obsoleto (stale) se modificato da un'altra transazione
- Complessità aggiuntiva: deve essere gestita esplicitamente (clear, evict) in sessioni lunghe
- Non adatta a tutti i tipi di query: query di aggregazione e report bypassano l'Identity Map
- Rischio memory leak: se la sessione è troppo lunga, l'Identity Map cresce indefinitamente

## Regole

1. L'Identity Map deve essere scoped alla sessione/transazione, non all'intera applicazione
2. Ogni oggetto deve essere caricato una e una sola volta per sessione — nessuna eccezione
3. L'Identity Map deve essere invalidata/pulita quando la sessione termina
4. Il confronto per identità (==) deve funzionare per oggetti caricati nella stessa sessione
5. Non esporre l'Identity Map agli oggetti di dominio — deve essere un dettaglio infrastrutturale
6. Per sessioni lunghe, prevedere meccanismi di refresh o optimistic locking per gestire stale data

## Best Practices

- Usare optimistic locking (`@Version` in JPA) con Identity Map per rilevare conflitti in sessioni lunghe
- Chiamare `clear()` o `evict()` su Identity Map per oggetti non più necessari in sessioni lunghe
- Per read-mostly data, combinare Identity Map con second-level cache per performance ottimali
- Non caricare grafi di oggetti enormi nella stessa sessione — l'Identity Map cresce linearmente
- In applicazioni web, usare sessioni brevi (Session per Request) per minimizzare la dimensione dell'Identity Map
- Per query che non devono interagire con l'Identity Map (report, aggregazioni), usare query SQL native

## Errori comuni

- Confondere Identity Map con un cache generico: l'Identity Map garantisce identità (non solo caching)
- Mantenere sessioni troppo lunghe: l'Identity Map cresce, consuma memoria e gli oggetti diventano stale
- Non gestire optimistic locking: due utenti modificano la stessa entità in sessioni diverse — lost update
- Usare Identity Map per oggetti immutabili o Value Object (che non hanno identità)
- Dimenticare di fare refresh dopo un flush parziale: l'Identity Map contiene dati non aggiornati
- Assumere che l'Identity Map sia thread-safe (non lo è — ogni sessione ha la sua Identity Map)

## Esempi

### ✅ Buon esempio — Identity Map con Session

```java
public class IdentityMap {
    private final Map<Class<?>, Map<Object, Object>> map = new HashMap<>();

    @SuppressWarnings("unchecked")
    public <T> T get(Class<T> clazz, Object id) {
        Map<Object, Object> entities = map.get(clazz);
        return entities != null ? (T) entities.get(id) : null;
    }

    public <T> void add(T entity, Object id) {
        map.computeIfAbsent(entity.getClass(), k -> new HashMap<>())
           .put(id, entity);
    }

    public void clear() {
        map.clear();
    }
}

// Usage in Repository
public class ContractRepository {
    private final IdentityMap identityMap;

    public Contract findById(long id) {
        // Check Identity Map first
        Contract cached = identityMap.get(Contract.class, id);
        if (cached != null) return cached;

        // Load from database
        Contract loaded = loadFromDatabase(id);
        identityMap.add(loaded, id);
        return loaded;
    }
}

// In Unit of Work — Identity Map garantisce unicità
@Transactional
public void processContract(long contractId) {
    Contract c1 = contractRepository.findById(contractId);
    Contract c2 = contractRepository.findById(contractId); // Identity Map — stessa istanza!

    assert c1 == c2; // True! Same object
    c1.activate();
    // c2 vede la modifica — è lo stesso oggetto
}
```

Spiegazione: L'Identity Map mantiene una mappa per classe e ID. Il Repository controlla l'Identity Map prima di caricare dal database. Due chiamate a `findById(contractId)` restituiscono lo stesso oggetto — modifiche a `c1` sono automaticamente visibili a `c2` perché è la stessa istanza.

### ❌ Cattivo esempio — Senza Identity Map, aggiornamenti inconsistenti

```java
// ❌ Nessuna Identity Map — oggetti duplicati
public class OrderService {
    @Autowired private OrderRepository orderRepository;

    @Transactional
    public void applyDiscount(long orderId, double discount) {
        // ❌ Due caricamenti distinti — due oggetti diversi!
        Order o1 = orderRepository.findById(orderId);
        Order o2 = orderRepository.findById(orderId);

        o1.applyDiscount(discount);
        // o2 non vede lo sconto — oggetti diversi!

        // ❌ Persistenza inconsistente
        orderRepository.save(o1);
        // o2 potrebbe essere salvato dopo e sovrascrivere!
    }
}

// ❌ Hibernate senza Identity Map (impossibile, ma per illustrare)
// Senza Identity Map:
Contract c1 = session.load(Contract.class, 42L);
Contract c2 = session.load(Contract.class, 42L);
// c1 != c2 — oggetti diversi!
c1.setRevenue(new Money(1000));
// c2.getRevenue() restituisce ancora il vecchio valore!
// Se entrambi vengono flushati, uno sovrascrive l'altro — lost update!
```

Spiegazione: Senza Identity Map, ogni chiamata a `findById` carica un nuovo oggetto dal database, creando copie multiple della stessa entità. Le modifiche a una copia non sono visibili all'altra, portando a lost update, dati inconsistenti e comportamenti imprevedibili.

## Checklist

- [ ] Identity Map è scoped alla sessione/transazione, non globale
- [ ] Ogni entità è caricata una sola volta per sessione
- [ ] Il Repository verifica l'Identity Map prima del caricamento
- [ ] L'Identity Map è pulita quando la sessione termina
- [ ] Il confronto per identità (==) funziona per oggetti nella stessa sessione
- [ ] La memoria è monitorata — nessuna crescita incontrollata in sessioni lunghe
- [ ] Non ci sono oggetti stale dovuti a modifiche esterne
- [ ] L'Identity Map non è esposta agli oggetti di dominio

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[active-record|Active Record]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[data-mapper|Data Mapper]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | identity-map incapsula la logica di persistenza in una classe con responsabilità unica |
| [[lazy-load|Lazy Load]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[row-data-gateway|Row Data Gateway]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[table-data-gateway|Table Data Gateway]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [Unit of Work](unit-of-work.md) | contiene | L'Identity Map è utilizzata all'interno della Unit of Work per tracciamento e consistenza |
| [Data Mapper](data-mapper.md) | implementa | Data Mapper implementa Identity Map per garantire unicità per sessione |
| [Lazy Load](lazy-load.md) | supporta | Lazy Load si integra con Identity Map per caricare una volta sola |
| [Domain Model](domain-model.md) | supporta | Identity Map garantisce consistenza nel grafo di oggetti del Domain Model |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Patterns of Enterprise Application Architecture (Fowler) | 5 | 195 | Pattern principale: Identity Map |
| Patterns of Enterprise Application Architecture (Fowler) | 5 | 196-197 | Implementazione e uso |
| Patterns of Enterprise Application Architecture (Fowler) | 5 | 198 | Identity Map in Session |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
