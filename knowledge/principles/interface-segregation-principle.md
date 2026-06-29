---
dg-publish: true
graph-id: "interface-segregation-principle"
category: "principle"
tags: [principle, clean-architecture]
created: 2026-06-29
---

# Interface Segregation Principle (ISP)

> **Categoria**: principle
> **Priorita**: CRITICAL
> **ID Grafo**: `interface-segregation-principle`

---

## Descrizione

L'Interface Segregation Principle (ISP) stabilisce che nessun client dovrebbe essere forzato a dipendere da interfacce che non utilizza. A livello di codice, significa non obbligare le classi a implementare metodi che non servono. A livello architetturale, significa evitare di dipendere da moduli che contengono piu funzionalita di quelle necessarie. Quando le dipendenze del codice sorgente trasportano piu del necessario, si ottengono ricompilazioni e ridistribuzioni non necessarie. ISP mantiene le dipendenze minimali.

## Quando usarlo

- Quando si progettano interfacce pubbliche per API e librerie
- Quando si definiscono contratti tra moduli o microservizi
- Quando classi "pesanti" con molti metodi astratti vengono imposte ai client
- Quando si vuole minimizzare l'impatto dei cambiamenti nei moduli dipendenti
- In architetture a componenti per mantenere le dipendenze focalizzate

## Quando NON usarlo

- Quando l'interfaccia e intrinsecamente coesa e tutti i metodi sono usati da tutti i client
- Quando la segregazione porterebbe a una frammentazione eccessiva delle interfacce
- In sistemi molto piccoli dove il costo dell'astrazione supera il beneficio

## Vantaggi

- Riduce l'accoppiamento tra classi e moduli
- Minimizza le ricompilazioni a cascata quando le interfacce cambiano
- Rende il codice piu facile da testare (mock piu piccoli e focalizzati)
- Migliora la leggibilita e la comprensione delle dipendenze
- Favorisce la coesione dei moduli

## Svantaggi

- Puo portare a un'eccessiva frammentazione delle interfacce
- Aumenta il numero di file e tipi nel progetto
- Richiede una progettazione piu attenta delle interfacce ex-ante

## Regole

1. Un'interfaccia deve servire un singolo scopo coeso per i suoi client
2. Nessun client deve essere forzato a dipendere da metodi che non chiama
3. Le interfacce "grasse" (fat interfaces) devono essere spezzate in interfacce piu piccole
4. A livello architetturale, un modulo non deve dipendere da un altro modulo per funzionalita che non usa

## Best Practices

- Applicare il Role Interface pattern: modellare interfacce in base ai ruoli dei client, non alle classi
- Preferire molte interfacce piccole e focalizzate a poche interfacce grandi
- Seguire il principio: "il client definisce l'interfaccia"
- Usare adapter pattern quando si lavora con librerie esterne che espongono interfacce grasse
- A livello di componenti, usare classi astratte con dipendenze minime

## Errori comuni

- Creare interfacce "tuttofare" che contengono metodi per client diversi (es. interfaccia CRUD imposta ai reader)
- Dichiarare interfacce pubbliche che espongono dettagli implementativi non necessari
- Non segregare le interfacce per paura di troppe classi
- Far dipendere moduli di alto livello da moduli di basso livello per un singolo metodo

## Esempi

### ✅ Buon esempio: Interfacce separate per ruoli diversi

```java
// Interfacce focalizzate per singolo ruolo
public interface Reader<T> {
    T read(Long id);
}

public interface Writer<T> {
    void write(T entity);
}

public interface Deleter {
    void delete(Long id);
}

// Implementazione: unisce piu interfacce
public class OrderRepository implements Reader<Order>, Writer<Order>, Deleter {
    @Override
    public Order read(Long id) { /* ... */ return new Order(); }

    @Override
    public void write(Order entity) { /* ... */ }

    @Override
    public void delete(Long id) { /* ... */ }
}

// Client: dipende SOLO da Reader, non da Writer o Deleter
public class OrderReportService {
    private final Reader<Order> orderReader;

    public OrderReportService(Reader<Order> orderReader) {
        this.orderReader = orderReader;
    }

    public Order getOrder(Long id) {
        return orderReader.read(id);
    }
}
```

I client dipendono solo dai metodi che effettivamente usano, nessuna dipendenza inutile. OrderReportService non sa nemmeno che esistono writer e deleter.

### ❌ Cattivo esempio: Interfaccia grassa (Fat Interface)

```java
// Interfaccia grassa: obbliga tutti i client a conoscere tutto
public interface OrderService {
    Order read(Long id);
    void create(Order order);
    void update(Order order);
    void delete(Long id);
    List<Order> search(String query);
    byte[] exportPdf(Long id);
    void sendEmailConfirmation(Long id);
}

// Servlet di read-only: costretto a implementare metodi che non usa
public class OrderReadServlet extends HttpServlet {
    private final OrderService orderService; // dipende da tutto!

    @Override
    protected void doGet(HttpServletRequest req, HttpServletResponse resp) {
        Long id = Long.parseLong(req.getParameter("id"));
        Order order = orderService.read(id);
        // orderService.create/update/delete/exportPdf/sendEmail
        // sono inutilizzabili ma il servizio ne dipende comunque
    }
}
```

OrderReadServlet dipende da un'interfaccia che contiene metodi per scrivere, cancellare, esportare PDF e inviare email — funzionalita che non usa e non dovrebbe nemmeno conoscere.

## Checklist

- [ ] Ogni interfaccia ha un unico scopo ben definito (coesione)
- [ ] I client dipendono solo da interfacce i cui metodi usano effettivamente
- [ ] Le interfacce non hanno metodi "opzionali" che lanciano UnsupportedOperationException
- [ ] A livello di moduli/componenti, le dipendenze sono minimali e focalizzate
- [ ] Un cambiamento in un'interfaccia non forza modifiche a catena in client non correlati

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | correlato | SRP riguarda le responsabilita, ISP riguarda le interfacce dei client |
| [[liskov-substitution-principle|Liskov Substitution Principle]] | complementare | Interfacce piccole e focalizzate facilitano la sostituibilita LSP |
| [[component-principles|Component Principles]] | correlato | CRP evita dipendenze da classi non usate a livello di componenti |
| [[dependency-inversion-principle|Dependency Inversion Principle]] | correlato | ISP aiuta a creare interfacce che facilitano l'inversione |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 10 | — | Definizione ISP: non dipendere da cose che non usi, esempi codice e architettura |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
