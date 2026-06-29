# Transaction Script

## 1. Descrizione

Il **Transaction Script** organizza la logica di business come singole procedure, una per ogni richiesta dell'utente. Ogni script riceve un input, elabora i dati, e restituisce un output. E' il pattern piu semplice per organizzare la logica di business, simile a uno script che viene eseguito dall'inizio alla fine.

La logica risiede in metodi o funzioni che corrispondono direttamente a operazioni specifiche del dominio (es. "calcola fattura", "riconosci ricavi", "approva ordine"). Non c'e una struttura a oggetti ricca: i dati sono spesso passati come strutture semplici (RecordSet, DTO) e manipolati direttamente.

## 2. Quando usarlo

- La logica di business e semplice e consiste principalmente in operazioni CRUD con poche regole
- Il dominio non ha relazioni complesse tra entita
- Si lavora su applicazioni con logica essenzialmente procedurale
- Il team ha familiarita con PL/SQL o paradigmi procedurali
- L'applicazione non necessita di un modello di dominio ricco (es. report, batch processing)
- Esempi tipici: gestione semplici inserimenti, calcoli one-off, workflow lineari

## 3. Quando NON usarlo

- La logica di business e complessa con molte regole, validazioni e interazioni tra entita
- Il dominio presenta comportamenti che dipendono dallo stato degli oggetti
- Si prevede che la logica evolvera significativamente nel tempo
- Regole di business trasversali (es. "un ordine non puo superare il credito del cliente") devono essere applicate in piu operazioni
- La duplicazione di codice diventa un problema perche la stessa regola appare in piu script
- Oggetti del dominio hanno comportamenti intrinseci che dovrebbero essere incapsulati

## 4. Vantaggi

- **Semplicita assoluta**: facile da capire e implementare, nessuna curva di apprendimento
- **Performance prevedibile**: nessun overhead di framework ORM o pattern complessi
- **Visibilita chiara del flusso**: ogni operazione ha un inizio e una fine ben definiti
- **Facile da testare**: test unitari diretti sulle procedure
- **Manutenibile per domini semplici**: quando la logica e lineare, e perfetto
- **Strumenti familiari**: accesso diretto a JDBC, SQL, transazioni connesse

## 5. Svantaggi

- **Duplicazione delle regole**: la stessa regola di business deve essere replicata in ogni script che ne ha bisogno
- **Nessuna incapsulazione**: i dati e il comportamento rimangono separati
- **Difficolta di estensione**: aggiungere una nuova variazione spesso significa duplicare interi script
- **Mancanza di astrazione**: il codice non riflette la struttura del dominio
- **Problemi di manutenibilita con la crescita**: applicazioni complesse diventano inestricabili
- **Riutilizzo limitato**: le regole sono incastonate nelle procedure e difficili da riutilizzare

## 6. Regole

- Una transazione per metodo: ogni metodo rappresenta una singola unita di lavoro atomica
- La logica di business non deve essere mescolata con la logica di presentazione
- Gestire le transazioni esplicitamente: inizio, commit, rollback
- Separare l'accesso ai dati in un layer distinto (Table Data Gateway o Row Data Gateway)
- Mantenere gli script focalizzati su una singola responsabilita
- Non creare dipendenze circolari tra diversi Transaction Script

## 7. Best Practices

- Utilizzare **Data Transfer Object (DTO)** per passare dati tra layer
- Delegare l'accesso ai dati a oggetti gateway dedicati
- Raggruppare script correlati in classi coese (es. `OrderScript`, `RevenueScript`)
- Astrarre le operazioni di infrastruttura (transazioni, logging) in un base class o decorator
- Valutare l'introduzione di un Domain Model quando si nota duplicazione significativa
- Documentare ogni script con input, output e regole di business applicate
- Utilizzare **Service Layer** come facciata se multipli client devono accedere agli script

## 8. Errori comuni

- Mischiare logica di business e query SQL direttamente negli script
- Non gestire correttamente le transazioni (dimenticare rollback su errore)
- Duplicare la stessa regola di business in piu script invece di fattorizzarla
- Ignorare la validazione degli input
- Avere script troppo lunghi che fanno troppe cose (God method)
- Non separare la logica di business dall'infrastruttura (logging, auditing)
- Utilizzare Transaction Script per un dominio complesso che richiederebbe un Domain Model
- Non gestire la concorrenza: due script che modificano gli stessi dati contemporaneamente

## 9. Esempi

### Buona implementazione — Revenue Recognition (Fowler, PoEAA)

```java
// Transaction Script per il calcolo del revenue recognition
public class RevenueRecognitionScript {

    private final Connection connection;

    public RevenueRecognitionScript(Connection connection) {
        this.connection = connection;
    }

    /**
     * Calcola il revenue riconosciuto per un contratto fino a una data.
     * Regola PoEAA: 1/3 immediato, 1/3 giorno 60, 1/3 giorno 90.
     */
    public BigDecimal calculateRevenueRecognition(long contractId, LocalDate asOfDate) {
        try {
            // Carica il contratto
            PreparedStatement stmt = connection.prepareStatement(
                "SELECT c.id, c.product_id, c.revenue, c.date_signed, p.type " +
                "FROM contracts c JOIN products p ON c.product_id = p.id " +
                "WHERE c.id = ?"
            );
            stmt.setLong(1, contractId);
            ResultSet rs = stmt.executeQuery();

            if (!rs.next()) {
                throw new IllegalArgumentException("Contract not found: " + contractId);
            }

            long productId = rs.getLong("product_id");
            BigDecimal totalRevenue = rs.getBigDecimal("revenue");
            LocalDate dateSigned = rs.getDate("date_signed").toLocalDate();
            String productType = rs.getString("type");

            // Calcola il revenue riconosciuto in base al tipo di prodotto
            if ("WORDPROCESSOR".equals(productType)) {
                // Parola chiave: tutto riconosciuto immediatamente
                if (!asOfDate.isBefore(dateSigned)) {
                    return totalRevenue;
                }
                return BigDecimal.ZERO;
            }

            // Regola standard: 1/3 immediato, 1/3 a 60gg, 1/3 a 90gg
            BigDecimal recognized = BigDecimal.ZERO;

            // Terzo immediato
            if (!asOfDate.isBefore(dateSigned)) {
                recognized = recognized.add(totalRevenue.divide(BigDecimal.valueOf(3), RoundingMode.HALF_UP));
            }

            // Terzo a 60 giorni
            LocalDate day60 = dateSigned.plusDays(60);
            if (!asOfDate.isBefore(day60)) {
                recognized = recognized.add(totalRevenue.divide(BigDecimal.valueOf(3), RoundingMode.HALF_UP));
            }

            // Terzo a 90 giorni
            LocalDate day90 = dateSigned.plusDays(90);
            if (!asOfDate.isBefore(day90)) {
                recognized = recognized.add(totalRevenue.divide(BigDecimal.valueOf(3), RoundingMode.HALF_UP));
            }

            return recognized;

        } catch (SQLException e) {
            throw new RuntimeException("Database error calculating revenue recognition", e);
        }
    }

    /**
     * Inserisce una nuova contract e calcola le revenue recognition.
     */
    public void insertContractAndRecognitions(long contractId, long productId,
                                              BigDecimal revenue, LocalDate dateSigned) {
        try {
            connection.setAutoCommit(false);

            // Inserisci il contratto
            PreparedStatement insertContract = connection.prepareStatement(
                "INSERT INTO contracts (id, product_id, revenue, date_signed) VALUES (?, ?, ?, ?)"
            );
            insertContract.setLong(1, contractId);
            insertContract.setLong(2, productId);
            insertContract.setBigDecimal(3, revenue);
            insertContract.setDate(4, Date.valueOf(dateSigned));
            insertContract.executeUpdate();

            // Inserisci le revenue recognition
            PreparedStatement insertRR = connection.prepareStatement(
                "INSERT INTO revenue_recognitions (contract_id, amount, recognized_on) VALUES (?, ?, ?)"
            );

            insertRR.setLong(1, contractId);
            insertRR.setBigDecimal(2, revenue.divide(BigDecimal.valueOf(3), RoundingMode.HALF_UP));
            insertRR.setDate(3, Date.valueOf(dateSigned));
            insertRR.executeUpdate();

            insertRR.setLong(1, contractId);
            insertRR.setBigDecimal(2, revenue.divide(BigDecimal.valueOf(3), RoundingMode.HALF_UP));
            insertRR.setDate(3, Date.valueOf(dateSigned.plusDays(60)));
            insertRR.executeUpdate();

            insertRR.setLong(1, contractId);
            insertRR.setBigDecimal(2, revenue.divide(BigDecimal.valueOf(3), RoundingMode.HALF_UP));
            insertRR.setDate(3, Date.valueOf(dateSigned.plusDays(90)));
            insertRR.executeUpdate();

            connection.commit();

        } catch (SQLException e) {
            try {
                connection.rollback();
            } catch (SQLException ex) {
                throw new RuntimeException("Rollback failed", ex);
            }
            throw new RuntimeException("Database error inserting contract", e);
        }
    }
}
```

### Cattiva implementazione — Tutto in un unico script monolitico

```java
// ERRORE: Unico metodo enorme senza separazione delle responsabilita
public class AllInOneScript {

    public void doEverything(String action, String jsonData) {
        try {
            Connection conn = DriverManager.getConnection("jdbc:mysql://localhost/db", "user", "pass");

            if ("calculate".equals(action)) {
                // Parsing JSON, logica business e SQL tutto insieme
                JSONObject data = new JSONObject(jsonData);
                long contractId = data.getLong("id");

                // Query mischiata al codice
                Statement stmt = conn.createStatement();
                ResultSet rs = stmt.executeQuery(
                    "SELECT * FROM contracts WHERE id = " + contractId // SQL injection!
                );
                rs.next();
                BigDecimal revenue = rs.getBigDecimal("revenue");

                // Logica di business inlined senza struttura
                BigDecimal result = revenue.multiply(BigDecimal.valueOf(0.33));
                System.out.println("Result: " + result); // Side effect!

            } else if ("save".equals(action)) {
                // Stessa connessione, logica diversa completamente accoppiata
                // ...
            }

            conn.close();
        } catch (Exception e) {
            e.printStackTrace(); // Errore: gestione inadeguata
        }
        // Errore: nessun rollback, nessuna separazione dei layer
        // Errore: SQL injection, nessuna prepared statement
        // Errore: stampa su console invece di logging
        // Errore: dipendenza JSON directa nello script
        // Errore: unico metodo per tutto
    }
}
```

## 10. Checklist

- [ ] Ogni operazione di business corrisponde a un metodo chiaro e ben definito
- [ ] L'accesso ai dati e delegato a un oggetto gateway (Table Data Gateway / Row Data Gateway)
- [ ] Le transazioni sono gestite esplicitamente con commit e rollback
- [ ] Non c'e duplicazione evidente di regole di business tra script
- [ ] Gli input sono validati prima dell'elaborazione
- [ ] Le eccezioni sono gestite correttamente e non silenziate
- [ ] Il codice SQL e parametrizzato (nessuna SQL injection)
- [ ] Gli script sono raggruppati in classi per dominio logico
- [ ] Non ci sono side effect inaspettati (stampe, modifiche non documentate)
- [ ] La logica di presentazione e separata dalla logica di business
- [ ] I metodi sono sufficientemente piccoli e focalizzati
- [ ] Si e valutato se un Domain Model sarebbe piu appropriato

## 11. Collegamenti

- **Domain Model**: evoluzione naturale quando la logica diventa complessa — [domain-model.md](domain-model.md)
- **Table Data Gateway**: separa l'accesso ai dati dagli script — [table-data-gateway.md](table-data-gateway.md)
- **Row Data Gateway**: alternativa per accesso record-by-record — [row-data-gateway.md](row-data-gateway.md)
- **Service Layer**: organizzazione superiore per l'esposizione di script a client multipli — [service-layer.md](service-layer.md)
- **Unit of Work**: coordina le transazioni quando si usano piu script insieme — [unit-of-work.md](unit-of-work.md)
- **Active Record**: alternativa che combina dati e comportamento in oggetti semplici — [active-record.md](active-record.md)

## 12. Fonti

- Fowler, Martin. *Patterns of Enterprise Application Architecture*. Addison-Wesley, 2002. Chapter 9: Domain Logic Patterns (pp. 87-95). ISBN: 978-0321127426.
- Fowler, Martin. *Refactoring: Improving the Design of Existing Code*. Addison-Wesley, 1999.
- Evans, Eric. *Domain-Driven Design*. Addison-Wesley, 2003. (Per confronto con Domain Model.)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[domain-model|Domain Model]] | ALTERNATIVE_TO | domain-model e transaction-script sono pattern architetturali alternativi per la business logic |
| [[table-module|Table Module]] | ALTERNATIVE_TO | transaction-script e table-module sono pattern architetturali alternativi per la business logic |
| [[service-layer|Service Layer]] | ALTERNATIVE_TO | Service Layer con Domain Model vs Transaction Script: due approcci alla business logic |

