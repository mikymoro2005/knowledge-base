# Table Data Gateway

## 1. Descrizione

Il **Table Data Gateway** e un oggetto che agisce da gateway (porta di accesso) verso una tabella del database. Una singola istanza gestisce tutte le righe di quella tabella. Tutto l'SQL per l'accesso ai dati risiede in questo oggetto: le operazioni CRUD (find, insert, update, delete) sono incapsulate in metodi che astraggono completamente il database dal resto dell'applicazione.

A differenza del Row Data Gateway (che ha un'istanza per riga), il Table Data Gateway e un oggetto unico che fornisce metodi per operare su qualsiasi riga della tabella. E simile al pattern Data Access Object (DAO) e viene spesso usato in combinazione con Table Module (un pattern di logica di business che usa RecordSet strutturati).

L'oggetto gateway non contiene stato di business: e puramente un traduttore tra il codice applicativo e il database. Restituisce strutture dati semplici (RecordSet, List di DTO, Map) che vengono poi usate dalla logica di business.

## 2. Quando usarlo

- Si vuole separare completamente l'SQL dal resto del codice applicativo
- La logica di business e organizzata con Transaction Script o Table Module
- Si lavora con RecordSet o strutture dati generiche per rappresentare i dati
- Si vuole un punto unico dove modificare le query SQL quando lo schema del database cambia
- L'applicazione usa un semplice accesso diretto a JDBC senza ORM
- Si vuole testare la logica di business con mock del gateway senza un database reale

## 3. Quando NON usarlo

- Si utilizza un Domain Model e un Data Mapper (ORM/Hibernate/JPA) che gestiscono gia la persistenza
- La logica di business e organizzata con Row Data Gateway (un gateway per riga, non per tabella)
- Si preferisce Active Record che combina dati e persistenza nello stesso oggetto
- Il database ha relazioni complesse che richiedono join frequenti e mapping elaborato
- Si vuole un controllo granulare su ogni singola riga con comportamento specifico
- L'applicazione e talmente piccola che l'astrazione aggiuntiva non e giustificata

## 4. Vantaggi

- **Separazione chiara**: l'SQL e completamente isolato dalla logica di business
- **Manutenibilita**: modifiche allo schema del database impattano solo il gateway
- **Testabilita**: la logica di business puo essere testata mockando il gateway
- **Riutilizzo delle query**: tutte le operazioni su una tabella sono in un unico oggetto
- **Sostituibilita**: si puo cambiare database (da MySQL a PostgreSQL) modificando solo i gateway
- **Semplicita**: pattern semplice da capire e implementare
- **Type safety**: i metodi del gateway hanno firme tipizzate, non SQL sparsi

## 5. Svantaggi

- **Esplosione di classi**: una classe gateway per ogni tabella, puo diventare many
- **Duplicazione SQL**: query simili ma leggermente diverse richiedono metodi separati
- **Nessun mapping O/R**: ogni risultato va mappato manualmente dal ResultSet agli oggetti
- **Accoppiamento allo schema**: il gateway riflette la struttura del database, non il dominio
- **Join complessi**: gestire join tra piu gateway richiede coordinamento a livello superiore
- **Nessuna nozione di identita dell'oggetto**: il gateway gestisce righe, non oggetti con identita

## 6. Regole

- Tutto l'SQL per una tabella deve stare nel gateway corrispondente
- Il gateway non deve contenere logica di business
- I metodi CRUD di base devono essere sempre presenti: find, insert, update, delete
- I result set devono essere convertiti in DTO o strutture dati prima di uscire dal gateway
- I gateway non devono avere stato di business (sono stateless rispetto ai dati)
- Le connessioni al database devono essere passate o gestite a livello superiore (non aperte/chiuse nel gateway)

## 7. Best Practices

- Utilizzare **prepared statements** per tutte le query (sicurezza, performance)
- Restituire **DTO** specifici per ogni query, non Map generiche
- Raggruppare metodi di find correlati con nomi significativi (findById, findByName, findByCriteria)
- Implementare **paginazione** nei metodi find con limit/offset
- Gestire la connessione come parametro o tramite un DataSource passato al gateway
- Mantenere i metodi del gateway focalizzati su operazioni CRUD singole
- Testare i gateway con test di integrazione su un database di test
- Separare le interfacce dei gateway per facilitare il mocking nei test unitari

## 8. Errori comuni

- Includere logica di business nel gateway (es. calcoli, validazioni)
- Aprire e chiudere connessioni all'interno del gateway invece di riceverle come parametro
- Non usare prepared statements, esponendo a SQL injection
- Restituire oggetti di dominio (Entity) dal gateway — il gateway dovrebbe restituire DTO
- Gestire transazioni all'interno del gateway (la transazione e responsabilita del chiamante)
- Mischiare operazioni di diverse tabelle in un unico gateway
- Non gestire correttamente la chiusura di risorse (ResultSet, Statement, Connection)
- Creare metodi find troppo generici che fanno query massicce senza filtri

## 9. Esempi

### ✅ Buona implementazione — Table Data Gateway per la tabella `contracts`

```java
// DTO per i dati del contratto
public class ContractDTO {
    private Long id;
    private Long productId;
    private BigDecimal revenue;
    private LocalDate dateSigned;
    private String productType;
    // getter e setter...
}

// Table Data Gateway per la tabella contracts
public class ContractTableGateway {

    private final DataSource dataSource;

    public ContractTableGateway(DataSource dataSource) {
        this.dataSource = dataSource;
    }

    // Find per ID — restituisce un singolo DTO
    public ContractDTO findById(Long id) {
        String sql = "SELECT c.id, c.product_id, c.revenue, c.date_signed, p.type " +
                     "FROM contracts c JOIN products p ON c.product_id = p.id " +
                     "WHERE c.id = ?";
        try (Connection conn = dataSource.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {

            stmt.setLong(1, id);
            try (ResultSet rs = stmt.executeQuery()) {
                if (rs.next()) {
                    return mapContract(rs);
                }
                return null;
            }
        } catch (SQLException e) {
            throw new RuntimeException("Error finding contract by ID: " + id, e);
        }
    }

    // Find con criteri
    public List<ContractDTO> findByCustomer(Long customerId) {
        String sql = "SELECT c.id, c.product_id, c.revenue, c.date_signed, p.type " +
                     "FROM contracts c JOIN products p ON c.product_id = p.id " +
                     "WHERE c.customer_id = ? ORDER BY c.date_signed DESC";
        List<ContractDTO> results = new ArrayList<>();
        try (Connection conn = dataSource.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {

            stmt.setLong(1, customerId);
            try (ResultSet rs = stmt.executeQuery()) {
                while (rs.next()) {
                    results.add(mapContract(rs));
                }
            }
        } catch (SQLException e) {
            throw new RuntimeException("Error finding contracts for customer: " + customerId, e);
        }
        return results;
    }

    // Insert
    public void insert(ContractDTO contract) {
        String sql = "INSERT INTO contracts (id, product_id, revenue, date_signed, customer_id) " +
                     "VALUES (?, ?, ?, ?, ?)";
        try (Connection conn = dataSource.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {

            stmt.setLong(1, contract.getId());
            stmt.setLong(2, contract.getProductId());
            stmt.setBigDecimal(3, contract.getRevenue());
            stmt.setDate(4, Date.valueOf(contract.getDateSigned()));
            stmt.setLong(5, contract.getCustomerId());
            stmt.executeUpdate();
        } catch (SQLException e) {
            throw new RuntimeException("Error inserting contract", e);
        }
    }

    // Update
    public void update(ContractDTO contract) {
        String sql = "UPDATE contracts SET revenue = ?, date_signed = ? WHERE id = ?";
        try (Connection conn = dataSource.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {

            stmt.setBigDecimal(1, contract.getRevenue());
            stmt.setDate(2, Date.valueOf(contract.getDateSigned()));
            stmt.setLong(3, contract.getId());
            int affected = stmt.executeUpdate();
            if (affected == 0) {
                throw new RuntimeException("Contract not found: " + contract.getId());
            }
        } catch (SQLException e) {
            throw new RuntimeException("Error updating contract: " + contract.getId(), e);
        }
    }

    // Delete
    public void delete(Long id) {
        String sql = "DELETE FROM contracts WHERE id = ?";
        try (Connection conn = dataSource.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {

            stmt.setLong(1, id);
            stmt.executeUpdate();
        } catch (SQLException e) {
            throw new RuntimeException("Error deleting contract: " + id, e);
        }
    }

    // Find con paginazione
    public List<ContractDTO> findAll(int page, int pageSize) {
        String sql = "SELECT c.id, c.product_id, c.revenue, c.date_signed, p.type " +
                     "FROM contracts c JOIN products p ON c.product_id = p.id " +
                     "ORDER BY c.id LIMIT ? OFFSET ?";
        List<ContractDTO> results = new ArrayList<>();
        try (Connection conn = dataSource.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {

            stmt.setInt(1, pageSize);
            stmt.setInt(2, page * pageSize);
            try (ResultSet rs = stmt.executeQuery()) {
                while (rs.next()) {
                    results.add(mapContract(rs));
                }
            }
        } catch (SQLException e) {
            throw new RuntimeException("Error finding all contracts", e);
        }
        return results;
    }

    // Metodo privato per mappare ResultSet a DTO
    private ContractDTO mapContract(ResultSet rs) throws SQLException {
        ContractDTO dto = new ContractDTO();
        dto.setId(rs.getLong("id"));
        dto.setProductId(rs.getLong("product_id"));
        dto.setRevenue(rs.getBigDecimal("revenue"));
        dto.setDateSigned(rs.getDate("date_signed").toLocalDate());
        dto.setProductType(rs.getString("type"));
        return dto;
    }
}
```

### ❌ Cattiva implementazione — Gateway con logica di business e connessione mal gestita

```java
// ERRORE: Logica di business nel gateway e connessioni gestite male
public class ContractGateway {

    // ERRORE: connessione aperta e chiusa dentro i metodi — ok, ma ripetuta
    // ERRORE: logica di business mischiata con accesso ai dati

    public BigDecimal calculateRecognizedRevenue(Long contractId, LocalDate asOfDate) {
        // ERRORE: logica di business (calcolo revenue) nel gateway!
        String sql = "SELECT * FROM contracts WHERE id = " + contractId; // SQL injection!
        try (Connection conn = DriverManager.getConnection("jdbc:mysql://localhost/db", "user", "pass");
             Statement stmt = conn.createStatement();
             ResultSet rs = stmt.executeQuery(sql)) {

            // ERRORE: connessione hardcoded, url e credenziali nell'oggetto
            // ERRORE: SQL injection — concatenazione di stringhe

            if (!rs.next()) return BigDecimal.ZERO;

            BigDecimal totalRevenue = rs.getBigDecimal("revenue");
            LocalDate dateSigned = rs.getDate("date_signed").toLocalDate();

            // ERRORE: logica di calcolo nel gateway
            BigDecimal recognized = BigDecimal.ZERO;
            if (!asOfDate.isBefore(dateSigned)) {
                recognized = recognized.add(totalRevenue.divide(BigDecimal.valueOf(3), RoundingMode.HALF_UP));
            }
            if (!asOfDate.isBefore(dateSigned.plusDays(60))) {
                recognized = recognized.add(totalRevenue.divide(BigDecimal.valueOf(3), RoundingMode.HALF_UP));
            }
            if (!asOfDate.isBefore(dateSigned.plusDays(90))) {
                recognized = recognized.add(totalRevenue.divide(BigDecimal.valueOf(3), RoundingMode.HALF_UP));
            }
            return recognized;

        } catch (SQLException e) {
            throw new RuntimeException(e);
        }
    }

    // ERRORE: questo metodo CRUD e in un'altra classe invece di stare qui
    // ERRORE: nessun prepared statement
    // ERRORE: credenziali hardcoded
    // ERRORE: result set non mappato a DTO
}
```

## 10. Checklist

- [ ] Tutto l'SQL per una tabella e nel suo gateway dedicato
- [ ] Il gateway non contiene logica di business (calcoli, validazioni, regole)
- [ ] Le query usano prepared statements (nessuna concatenazione di SQL)
- [ ] I risultati sono mappati a DTO specifici prima di uscire dal gateway
- [ ] La connessione e ricevuta come parametro o ottenuta da DataSource condiviso
- [ ] Risorse (ResultSet, Statement, Connection) sono chiuse correttamente (try-with-resources)
- [ ] Il gateway ha metodi CRUD di base: find, insert, update, delete
- [ ] I metodi find hanno nomi descrittivi (findById, findByXxx)
- [ ] Le eccezioni SQL sono tradotte in eccezioni applicative significative
- [ ] Le transazioni sono gestite dal chiamante, non dal gateway
- [ ] Il gateway e interfacciato o astratto per permettere mocking nei test
- [ ] Non c'e esposizione di dettagli del database (nomi colonne raw) al di fuori del gateway

## 11. Collegamenti

- **Row Data Gateway**: alternativa con un'istanza per riga — [row-data-gateway.md](row-data-gateway.md)
- **Active Record**: combina dati e comportamento come il Row Data Gateway ma con logica di dominio — [active-record.md](active-record.md)
- **Data Mapper**: per mapping complesso con Domain Model — [data-mapper.md](data-mapper.md)
- **Transaction Script**: usa spesso Table Data Gateway per l'accesso ai dati — [transaction-script.md](transaction-script.md)
- **Unit of Work**: coordina le operazioni CRUD tra piu gateway — [unit-of-work.md](unit-of-work.md)
- **Domain Model**: usato al posto di Table Module quando c'e logica complessa — [domain-model.md](domain-model.md)
- **Service Layer**: coordina le chiamate ai gateway — [service-layer.md](service-layer.md)

## 12. Fonti

- Fowler, Martin. *Patterns of Enterprise Application Architecture*. Addison-Wesley, 2002. Chapter 10: Data Source Architectural Patterns (pp. 144–151). ISBN: 978-0321127426.
- Gamma, Erich et al. *Design Patterns: Elements of Reusable Object-Oriented Software*. Addison-Wesley, 1994. (Gateway pattern.)
- Marinescu, Floyd. *EJB Design Patterns*. Wiley, 2002. (Data Access Object pattern, strettamente correlato.)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[active-record|Active Record]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[data-mapper|Data Mapper]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[identity-map|Identity Map]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[lazy-load|Lazy Load]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[row-data-gateway|Row Data Gateway]] | RELATED_TO | Entrambi sono pattern di accesso ai dati (PoEAA) |
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | table-data-gateway incapsula la logica di persistenza in una classe con responsabilità unica |

