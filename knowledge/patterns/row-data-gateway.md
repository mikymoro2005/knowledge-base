# Row Data Gateway

## 1. Descrizione

Il **Row Data Gateway** e un oggetto che funge da gateway verso una singola riga del database. Un'istanza per riga: l'oggetto incapsula l'accesso ai dati di una particolare riga, con metodi CRUD (insert, update, delete) e metodi finder che restituiscono istanze del gateway. Ogni campo della riga del database corrisponde a un attributo dell'oggetto.

A differenza del Table Data Gateway (una classe per tabella, un'istanza per tutte le righe), il Row Data Gateway ha una classe per tabella ma un'istanza per ogni riga. Si differenzia da Active Record perche non contiene logica di business: e puramente un wrapper attorno a una riga del database con metodi di persistenza.

Esempio: `PersonGateway` ha istanze con attributi come `firstName`, `lastName`. Un metodo `PersonGateway.find(1)` restituisce un'istanza che rappresenta la riga con ID=1. I metodi `save()`, `update()`, `delete()` operano su quella singola riga.

## 2. Quando usarlo

- Si vuole un'astrazione semplice che mappa una riga del database a un oggetto
- La logica di business e separata e non risiede nel gateway
- Si preferisce avere un oggetto per riga per operazioni CRUD granulari
- Si usa un Transaction Script o Service Layer che manipola i dati attraverso questi gateway
- Il database ha una struttura tabellare semplice e relazioni uno-a-uno/uno-a-molti
- Si vuole testare la logica di business con mock dei gateway

## 3. Quando NON usarlo

- Le righe del database non hanno un'identita chiara o sono parte di documenti/compositi
- Si vuole includere la logica di business nell'oggetto dati (in quel caso, usare Active Record)
- Si usa un ORM completo (Hibernate, JPA) che fornisce mapping automatico
- Le query coinvolgono join complessi che richiedono coordinate tra piu gateway
- La logica di business e organizzata con Domain Model e Data Mapper
- Si preferisce l'approccio Table Data Gateway (un'istanza per tabella, non per riga)

## 4. Vantaggi

- **Semplicita e chiarezza**: ogni oggetto rappresenta esattamente una riga del database
- **Isolamento dell'SQL**: tutto il codice SQL per la persistenza e incapsulato nell'oggetto
- **Test isolati**: si possono testare i gateway indipendentemente dalla logica di business
- **Controllo granulare**: metodi specifici per singola riga (save, update, delete)
- **Finder efficaci**: i metodi finder restituiscono oggetti pronti all'uso
- **Ereditarieta applicabile**: si possono creare sottoclassi per variazioni di persistenza

## 5. Svantaggi

- **Esplosione di oggetti**: carichi massivi creano molte istanze in memoria
- **Mapping manuale**: ogni campo va mappato dal ResultSet all'attributo dell'oggetto
- **N+1 queries**: accedere a relazioni (es. Order -> OrderItems) puo causare query multiple
- **Nessuna lazy loading nativa**: il caricamento e eager o va implementato manualmente
- **Accoppiamento alla struttura tabellare**: i campi dell'oggetto rispecchiano le colonne DB
- **Join problematici**: query che coinvolgono piu tabelle richiedono coordinazione esterna

## 6. Regole

- Un'istanza del gateway corrisponde esattamente a una riga del database
- Il gateway non deve contenere logica di business
- Metodi CRUD: `insert()`, `update()`, `delete()` come metodi di istanza
- Metodi finder: metodi statici o di classe che restituiscono istanze
- Non esporre direttamente l'oggetto ResultSet al di fuori del gateway
- Il gateway deve essere indipendente dal contesto transazionale (la transazione e gestita esternamente)
- Usare prepared statements per tutte le query

## 7. Best Practices

- Implementare i finder come **factory methods** statici (es. `PersonGateway.find(1)`)
- Passare la connessione al database nel costruttore o come parametro dei metodi
- Mantenere i gateway **stateless rispetto alla transazione** (non gestire commit/rollback internamente)
- Utilizzare **DTO** o mappare a oggetti di dominio separati quando si deve passare ai layer superiori
- Incapsulare i campi del database come proprieta private con getter/setter
- Gestire esplicitamente il caricamento delle relazioni (eager o lazy come preferenza chiara)
- Scrivere test di integrazione specifici per ogni gateway
- Utilizzare pattern **Identity Map** per evitare caricamenti duplicati della stessa riga

## 8. Errori comuni

- Includere logica di business nel gateway (trasformandolo in Active Record senza volerlo)
- Non chiudere le risorse (ResultSet, Statement, Connection) correttamente
- Mischiare finder di istanza con finder statici in modo incoerente
- Non gestire la concorrenza: due istanze che rappresentano la stessa riga possono divergere
- Caricare relazioni in modo non controllato, causando N+1 queries
- Aprire connessioni nel gateway (la connessione va passata dall'esterno)
- Fare query SQL concatenando stringhe invece di prepared statements
- Restituire oggetti gateway dal service layer invece di DTO o oggetti di dominio

## 9. Esempi

### ✅ Buona implementazione — Row Data Gateway per tabella `products`

```java
// Row Data Gateway per la tabella products
public class ProductGateway {

    private final DataSource dataSource;
    private Long id;
    private String name;
    private String type;
    private BigDecimal basePrice;
    private String currency;

    // Costruttore per creare un nuovo prodotto (non ancora persistito)
    public ProductGateway(DataSource dataSource) {
        this.dataSource = dataSource;
    }

    // Costruttore per caricare un prodotto esistente (usato dai finder)
    private ProductGateway(DataSource dataSource, Long id, String name,
                           String type, BigDecimal basePrice, String currency) {
        this.dataSource = dataSource;
        this.id = id;
        this.name = name;
        this.type = type;
        this.basePrice = basePrice;
        this.currency = currency;
    }

    // Getter (nessun setter pubblico — i dati sono immutabili dopo la creazione)
    public Long getId() { return id; }
    public String getName() { return name; }
    public String getType() { return type; }
    public BigDecimal getBasePrice() { return basePrice; }
    public String getCurrency() { return currency; }

    // Setter per modifiche (tracking esterno necessario per Unit of Work)
    public void setName(String name) { this.name = name; }
    public void setBasePrice(BigDecimal price) { this.basePrice = price; }

    // --- Finder (statici/delega) ---

    /** Cerca per ID, restituisce il gateway pronto */
    public static ProductGateway find(DataSource dataSource, Long id) {
        String sql = "SELECT id, name, type, base_price, currency FROM products WHERE id = ?";
        try (Connection conn = dataSource.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {

            stmt.setLong(1, id);
            try (ResultSet rs = stmt.executeQuery()) {
                if (rs.next()) {
                    return new ProductGateway(
                        dataSource,
                        rs.getLong("id"),
                        rs.getString("name"),
                        rs.getString("type"),
                        rs.getBigDecimal("base_price"),
                        rs.getString("currency")
                    );
                }
                return null;
            }
        } catch (SQLException e) {
            throw new RuntimeException("Error finding product: " + id, e);
        }
    }

    /** Cerca per nome, restituisce una lista di gateway */
    public static List<ProductGateway> findByName(DataSource dataSource, String namePattern) {
        String sql = "SELECT id, name, type, base_price, currency FROM products WHERE name LIKE ?";
        List<ProductGateway> results = new ArrayList<>();
        try (Connection conn = dataSource.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {

            stmt.setString(1, "%" + namePattern + "%");
            try (ResultSet rs = stmt.executeQuery()) {
                while (rs.next()) {
                    results.add(new ProductGateway(
                        dataSource,
                        rs.getLong("id"),
                        rs.getString("name"),
                        rs.getString("type"),
                        rs.getBigDecimal("base_price"),
                        rs.getString("currency")
                    ));
                }
            }
        } catch (SQLException e) {
            throw new RuntimeException("Error finding products by name: " + namePattern, e);
        }
        return results;
    }

    // --- Metodi CRUD di istanza ---

    /** Inserisce questa riga nel database */
    public Long insert() {
        String sql = "INSERT INTO products (name, type, base_price, currency) VALUES (?, ?, ?, ?)";
        try (Connection conn = dataSource.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql, Statement.RETURN_GENERATED_KEYS)) {

            stmt.setString(1, this.name);
            stmt.setString(2, this.type);
            stmt.setBigDecimal(3, this.basePrice);
            stmt.setString(4, this.currency);
            stmt.executeUpdate();

            try (ResultSet keys = stmt.getGeneratedKeys()) {
                if (keys.next()) {
                    this.id = keys.getLong(1);
                }
            }
            return this.id;
        } catch (SQLException e) {
            throw new RuntimeException("Error inserting product", e);
        }
    }

    /** Aggiorna questa riga nel database */
    public void update() {
        if (this.id == null) {
            throw new IllegalStateException("Product not yet persisted: cannot update");
        }
        String sql = "UPDATE products SET name = ?, type = ?, base_price = ?, currency = ? WHERE id = ?";
        try (Connection conn = dataSource.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {

            stmt.setString(1, this.name);
            stmt.setString(2, this.type);
            stmt.setBigDecimal(3, this.basePrice);
            stmt.setString(4, this.currency);
            stmt.setLong(5, this.id);
            int affected = stmt.executeUpdate();
            if (affected == 0) {
                throw new RuntimeException("Product not found: " + this.id);
            }
        } catch (SQLException e) {
            throw new RuntimeException("Error updating product: " + this.id, e);
        }
    }

    /** Cancella questa riga dal database */
    public void delete() {
        if (this.id == null) {
            throw new IllegalStateException("Product not yet persisted: cannot delete");
        }
        String sql = "DELETE FROM products WHERE id = ?";
        try (Connection conn = dataSource.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {

            stmt.setLong(1, this.id);
            stmt.executeUpdate();
        } catch (SQLException e) {
            throw new RuntimeException("Error deleting product: " + this.id, e);
        }
    }
}

// Utilizzo in un Transaction Script
public class ProductService {

    private final DataSource dataSource;

    public void changeProductPrice(Long productId, BigDecimal newPrice) {
        ProductGateway product = ProductGateway.find(dataSource, productId);
        if (product == null) {
            throw new IllegalArgumentException("Product not found: " + productId);
        }
        product.setBasePrice(newPrice);
        product.update();
    }

    public List<ProductGateway> searchProducts(String namePattern) {
        return ProductGateway.findByName(dataSource, namePattern);
    }
}
```

### ❌ Cattiva implementazione — Row Data Gateway con logica di business e violazioni

```java
// ERRORE: logica di business nel gateway e gestione impropria delle risorse
public class ProductGateway {

    private Connection connection; // ERRORE: connessione come campo di istanza

    private Long id;
    private String name;
    private BigDecimal price;

    // ERRORE: costruttore che apre la connessione
    public ProductGateway() {
        try {
            this.connection = DriverManager.getConnection(
                "jdbc:mysql://localhost/db", "user", "pass"); // Hardcoded!
        } catch (SQLException e) {
            throw new RuntimeException(e);
        }
    }

    // ERRORE: finder non statico e SQL injection
    public ProductGateway find(Long id) {
        try {
            Statement stmt = connection.createStatement();
            ResultSet rs = stmt.executeQuery("SELECT * FROM products WHERE id = " + id); // SQL injection!
            rs.next();

            this.id = rs.getLong("id");
            this.name = rs.getString("name");
            // ERRORE: non converte decimali correttamente
            this.price = rs.getBigDecimal("price");
            return this;
        } catch (SQLException e) {
            throw new RuntimeException(e);
        }
        // ERRORE: non chiude ResultSet o Statement
    }

    // ERRORE: logica di business nel gateway
    public boolean isExpensive() {
        return this.price.compareTo(new BigDecimal("1000")) > 0;
    }

    // ERRORE: calcolo che dovrebbe stare nel dominio
    public BigDecimal calculateDiscountedPrice(BigDecimal discountRate) {
        return this.price.multiply(BigDecimal.ONE.subtract(discountRate));
    }

    // ERRORE: metodo che fa troppe cose
    public void saveAndNotify(Long orderId) {
        this.update();
        // ERRORE: notifica mischiata con persistenza
        sendEmailNotification(orderId);
    }

    private void sendEmailNotification(Long orderId) {
        // Logica di notifica — non dovrebbe stare qui
    }
}
```

## 10. Checklist

- [ ] Un'istanza del gateway corrisponde esattamente a una riga del database
- [ ] Il gateway non contiene logica di business (nessuna regola di dominio)
- [ ] I finder sono statici o appartengono a una classe separata, non all'istanza
- [ ] I metodi CRUD (insert, update, delete) operano sull'istanza corrente
- [ ] Prepared statements sono usati per tutte le query
- [ ] La connessione e passata come parametro o ottenuta da DataSource (non creata internamente)
- [ ] Le risorse (ResultSet, Statement) sono chiuse correttamente
- [ ] Non ci sono dipendenze da framework ORM
- [ ] I metodi non gestiscono transazioni (commit/rollback)
- [ ] I gateway possono essere mockati per test unitari della logica di business
- [ ] Non c'e esposizione di risultati raw del database ai layer superiori
- [ ] I campi del gateway corrispondono alle colonne del database

## 11. Collegamenti

- **Table Data Gateway**: alternativa senza istanza per riga — [table-data-gateway.md](table-data-gateway.md)
- **Active Record**: come Row Data Gateway ma con logica di business aggiunta — [active-record.md](active-record.md)
- **Data Mapper**: pattern piu complesso per Domain Model — [data-mapper.md](data-mapper.md)
- **Transaction Script**: usa Row Data Gateway per l'accesso ai dati — [transaction-script.md](transaction-script.md)
- **Unit of Work**: coordina il salvataggio di piu gateway modificati — [unit-of-work.md](unit-of-work.md)
- **Identity Map**: evita di caricare la stessa riga in piu istanze — [lazy-load.md](lazy-load.md)
- **Service Layer**: coordina le operazioni di business che usano gateway — [service-layer.md](service-layer.md)

## 12. Fonti

- Fowler, Martin. *Patterns of Enterprise Application Architecture*. Addison-Wesley, 2002. Chapter 10: Data Source Architectural Patterns (pp. 152–160). ISBN: 978-0321127426.
- Gamma, Erich et al. *Design Patterns: Elements of Reusable Object-Oriented Software*. Addison-Wesley, 1994. (Gateway pattern.)
- Alur, Deepak et al. *Core J2EE Patterns*. Prentice Hall, 2001. (Data Access Object pattern correlato.)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[active-record|Active Record]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[data-mapper|Data Mapper]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[identity-map|Identity Map]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[lazy-load|Lazy Load]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | row-data-gateway incapsula la logica di persistenza in una classe con responsabilità unica |
| [[table-data-gateway|Table Data Gateway]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[active-record|Active Record]] | ALTERNATIVE_TO | Row Data Gateway è solo accesso dati; Active Record aggiunge logica di dominio alla stessa classe |
| [[data-mapper|Data Mapper]] | ALTERNATIVE_TO | Row Data Gateway mappa una riga alla volta; Data Mapper gestisce la mappatura completa dell'oggetto |
| [[active-record|Active Record]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[data-mapper|Data Mapper]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[identity-map|Identity Map]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[lazy-load|Lazy Load]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | row-data-gateway incapsula la logica di persistenza in una classe con responsabilità unica |
| [[table-data-gateway|Table Data Gateway]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |

