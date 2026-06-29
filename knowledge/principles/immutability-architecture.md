---
dg-publish: true
graph-id: "immutability-architecture"
category: "principle"
tags: [principle, clean-architecture]
created: 2026-06-29
---

# Immutability and Architecture

> **Categoria**: principle
> **Priorità**: HIGH
> **ID Grafo**: `immutability-architecture`

---

## Descrizione

Tutti i problemi di race condition, deadlock e aggiornamento concorrente sono dovuti a variabili mutabili. Con spazio di archiviazione e velocità di elaborazione infiniti, l'immutabilità sarebbe sempre praticabile. Nella realtà, il compromesso pratico è segregare componenti mutabili e immutabili. Spingere quanta più elaborazione possibile in componenti immutabili. Utilizzare memoria transazionale (compare-and-swap, STM) per proteggere lo stato mutabile. L'architetto dovrebbe progettare per l'immutabilità come obiettivo primario.

## Quando usarlo

- In sistemi concorrenti dove race condition e deadlock sono rischi reali
- Quando si progetta il core business domain dove la correttezza è critica
- In architetture event-sourcing (dove gli eventi sono naturalmente immutabili)
- Per componenti di elaborazione dati che non necessitano di stato mutevole
- In sistemi finanziari, di controllo, o dove l'integrità dei dati è prioritaria

## Quando NON usarlo

- In componenti che gestiscono stato mutevole per natura (cache, sessioni utente)
- Quando le performance di creazione di nuovi oggetti sono un collo di bottiglia misurato
- In sistemi embedded con memoria e CPU fortemente limitati
- Quando il team non ha familiarità con pattern di programmazione funzionale
- In hot path dove la creazione di oggetti immutabili causa pressione sulla garbage collection

## Vantaggi

- Eliminazione completa delle race condition per i dati immutabili
- Nessun problema di aggiornamento concorrente: i dati immutabili non possono cambiare
- Thread-safety intrinseca: gli oggetti immutabili possono essere condivisi tra thread senza sincronizzazione
- Semplicità di ragionamento: lo stato di un oggetto immutabile è sempre lo stesso
- Facilità di test: nessuno stato interno da configurare prima del test
- Trasparenza referenziale: la stessa funzione con gli stessi input produce sempre lo stesso output

## Svantaggi

- Creazione di nuovi oggetti invece di modificare esistenti può essere costosa
- Pressione sulla garbage collection per sistemi con alta frequenza di creazione
- Pattern di programmazione diversi dalla mutabilità tradizionale
- Alcuni algoritmi sono più complessi da implementare in modo immutabile
- Richiede una segregazione attenta di componenti mutabili e immutabili

## Regole

1. I campi degli oggetti di dominio devono essere final/immutabili dove possibile
2. Le strutture dati condivise tra thread devono essere immutabili o protette da memoria transazionale
3. Le funzioni pure (senza effetti collaterali) devono essere preferite a procedure che mutano stato
4. Componenti mutabili e immutabili devono essere segregati in confini architetturali distinti
5. Lo stato mutabile deve essere protetto da meccanismi di sincronizzazione espliciti (compare-and-swap, STM, lock)

## Best Practices

- Preferire `record` e classi immutabili per oggetti di dominio e DTO
- Utilizzare tecniche di persistent data structures (strutture dati condivise tra versioni)
- Segregare lo stato mutabile in componenti dedicati e ben isolati (es. `StateManager`, `SessionStore`)
- Utilizzare STM (Software Transactional Memory) o atomic reference per aggiornamenti concorrenti
- Misurare l'impatto dell'immutabilità sulle performance prima di ottimizzare prematuramente
- Spingere la logica di business in funzioni pure che operano su dati immutabili

## Errori comuni

- Dichiarare oggetti "immutabili" con riferimenti a oggetti mutabili (immutabilità superficiale)
- Creare troppi oggetti temporanei in hot path causando problemi di GC
- Mutare stato condiviso senza sincronizzazione "per semplificare" introducendo race condition
- Confondere immutabilità con "final" su riferimenti (final array[] è ancora mutabile)
- Cadere in over-engineering con strutture dati immutabili complesse quando una semplice sincronizzazione basterebbe
- Ignorare completamente la mutabilità dove è necessaria (cache, contatori, flag)

## Esempi

### ✅ Buon esempio: Componenti immutabili e segregazione dello stato

```java
// === Oggetto di dominio immutabile ===
public record Money(BigDecimal amount, Currency currency) {
    public Money {
        if (amount.compareTo(BigDecimal.ZERO) < 0) {
            throw new IllegalArgumentException("Importo negativo");
        }
        if (currency == null) {
            throw new IllegalArgumentException("Valuta richiesta");
        }
    }

    public Money add(Money other) {
        if (!this.currency.equals(other.currency)) {
            throw new IllegalArgumentException("Valute diverse");
        }
        return new Money(this.amount.add(other.amount), this.currency);
    }

    public Money subtract(Money other) {
        if (!this.currency.equals(other.currency)) {
            throw new IllegalArgumentException("Valute diverse");
        }
        if (other.amount.compareTo(this.amount) > 0) {
            throw new IllegalArgumentException("Importo insufficiente");
        }
        return new Money(this.amount.subtract(other.amount), this.currency);
    }
}

// === Funzione pura (nessun effetto collaterale) ===
public class OrderCalculator {
    public static OrderSummary calculate(Order order, TaxRate taxRate) {
        // Non muta nulla — produce un nuovo valore
        Money subtotal = order.items().stream()
            .map(OrderItem::price)
            .reduce(Money::add)
            .orElse(new Money(BigDecimal.ZERO, order.currency()));

        Money tax = subtotal.applyRate(taxRate);
        Money total = subtotal.add(tax);

        return new OrderSummary(
            order.id(), subtotal, tax, total
        );
    }
}

// === Componente mutabile isolato (protetto da STM/compare-and-swap) ===
public class CartStateManager {
    private final AtomicReference<Map<UUID, CartState>> activeCarts =
        new AtomicReference<>(new HashMap<>());

    public CartState getCart(UUID userId) {
        Map<UUID, CartState> current = activeCarts.get();
        CartState cart = current.get(userId);
        return cart != null ? cart : CartState.EMPTY;
    }

    public CartState addItem(UUID userId, CartItem item) {
        // Compare-and-swap per aggiornamento atomico
        while (true) {
            Map<UUID, CartState> current = activeCarts.get();
            CartState existing = current.getOrDefault(userId, CartState.EMPTY);
            CartState updated = existing.addItem(item);

            Map<UUID, CartState> newMap = new HashMap<>(current);
            newMap.put(userId, updated);

            if (activeCarts.compareAndSet(current, Collections.unmodifiableMap(newMap))) {
                return updated;
            }
            // Se un altro thread ha modificato, riprova
        }
    }

    public CartState removeItem(UUID userId, UUID itemId) {
        while (true) {
            Map<UUID, CartState> current = activeCarts.get();
            CartState existing = current.getOrDefault(userId, CartState.EMPTY);
            CartState updated = existing.removeItem(itemId);

            Map<UUID, CartState> newMap = new HashMap<>(current);
            newMap.put(userId, updated);

            if (activeCarts.compareAndSet(current, Collections.unmodifiableMap(newMap))) {
                return updated;
            }
        }
    }
}

// === Stato immutabile del carrello ===
public record CartState(
    UUID userId,
    List<CartItem> items,
    Money total
) {
    public static final CartState EMPTY = new CartState(null, List.of(), null);

    public CartState addItem(CartItem item) {
        List<CartItem> newItems = new ArrayList<>(items);
        newItems.add(item);
        Money newTotal = total != null
            ? total.add(item.price())
            : item.price();
        return new CartState(userId, List.copyOf(newItems), newTotal);
    }

    public CartState removeItem(UUID itemId) {
        List<CartItem> newItems = items.stream()
            .filter(i -> !i.id().equals(itemId))
            .toList();
        Money removedPrice = items.stream()
            .filter(i -> i.id().equals(itemId))
            .map(CartItem::price)
            .reduce(Money::add)
            .orElse(new Money(BigDecimal.ZERO, total.currency()));
        Money newTotal = total.subtract(removedPrice);
        return new CartState(userId, newItems, newTotal);
    }
}

// === Utilizzo thread-safe ===
public class CheckoutService {
    private final CartStateManager cartManager;
    private final OrderCalculator calculator;

    public CheckoutService(CartStateManager cartManager,
                            OrderCalculator calculator) {
        this.cartManager = cartManager;
        this.calculator = calculator;
    }

    public Receipt checkout(UUID userId, TaxRate taxRate) {
        // Legge stato immutabile dal manager thread-safe
        CartState cart = cartManager.getCart(userId);

        // Elaborazione in funzioni pure
        Order order = new Order(
            UUID.randomUUID(), userId, cart.items(), cart.total()
        );
        OrderSummary summary = calculator.calculate(order, taxRate);

        // Crea risultato immutabile
        return new Receipt(order.id(), summary, Instant.now());
    }
}
```

Spiegazione: `Money`, `OrderSummary` e `CartState` sono immutabili (record Java). `OrderCalculator.calculate()` è una funzione pura senza effetti collaterali. Lo stato mutabile (`CartStateManager`) è segregato e protetto da `AtomicReference` con compare-and-swap. La logica di business opera su dati immutabili, eliminando race condition.

### ❌ Cattivo esempio: Stato mutabile condiviso senza protezione

```java
// === Oggetto mutabile — condiviso tra thread senza sincronizzazione ===
public class MutableCart {
    private final Map<String, Integer> items = new HashMap<>();
    private BigDecimal total = BigDecimal.ZERO;

    public void addItem(String productId, BigDecimal price) {
        // Race condition: due thread possono sovrascriversi
        items.merge(productId, 1, Integer::sum);
        total = total.add(price);
        // Dopo questa riga, items e total sono inconsistenti
    }

    public void removeItem(String productId) {
        Integer count = items.get(productId);
        if (count != null && count > 0) {
            items.put(productId, count - 1);
            // items e total non sono aggiornati atomicamente
        }
    }

    public BigDecimal getTotal() {
        return total;
    }

    // Race condition: tra getTotal() e addItem() di un altro thread,
    // il totale potrebbe non riflettere lo stato attuale
}

// === Funzione con effetti collaterali ===
public class OrderService {
    private final MutableCart cart = new MutableCart();

    public void addToCart(String productId, BigDecimal price) {
        cart.addItem(productId, price); // Modifica stato
        sendEvent("item_added", productId); // Effetto collaterale
        updateRecommendations(productId); // Altro effetto collaterale
    }

    // Race condition: sendEvent e updateRecommendations vedono uno stato
    // che potrebbe essere già cambiato
}

// === Problemi ===
// 1) MutableCart non è thread-safe: race condition su addItem/removeItem
// 2) items e total sono inconsistenti durante l'aggiornamento
// 3) Nessuna segregazione di stato mutabile/immutabile
// 4) Effetti collaterali sparsi in funzioni che dovrebbero essere pure
// 5) Difficile da testare: ogni test deve configurare lo stato interno
```

Spiegazione: `MutableCart` è mutabile e non thread-safe. Due thread possono chiamare `addItem` simultaneamente e corrompere lo stato. Non c'è segregazione tra componenti mutabili e immutabili. Le funzioni hanno effetti collaterali (invio eventi, aggiornamento raccomandazioni) che le rendono impure e difficili da testare.

## Checklist

- [ ] Gli oggetti di dominio sono immutabili (record, classi final con campi final)
- [ ] Le strutture dati condivise tra thread sono immutabili o protette da sincronizzazione
- [ ] La logica di business è implementata in funzioni pure
- [ ] Componenti mutabili e immutabili sono segregati architetturalmente
- [ ] Lo stato mutabile è protetto da compare-and-swap, STM o lock espliciti
- [ ] Non ci sono race condition note nel sistema
- [ ] Immutabilità superficiale evitata (riferimenti a oggetti mutabili)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[event-sourcing|Event Sourcing]] | implementazione | Applicazione pratica dell'immutabilità con eventi |
| [[humble-object-pattern|Humble Object Pattern]] | correlazione | Separazione tra componenti mutabili e immutabili |
| [[test-boundary|Test Boundary]] | correlazione | Funzioni pure facilitano il testing senza setup |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 6 | -- | Immutabilità come principio architetturale e compromessi pratici |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
