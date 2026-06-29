---
dg-publish: true
graph-id: "architecture-goal"
category: "principle"
tags: [principle, clean-architecture]
created: 2026-06-29
---

# Goal of Software Architecture

> **Categoria**: principle
> **Priorita**: CRITICAL
> **ID Grafo**: `architecture-goal`

---

## Descrizione

"L'obiettivo dell'architettura software e minimizzare le risorse umane necessarie per costruire e mantenere il sistema richiesto." La qualita del design si misura dallo sforzo: se lo sforzo rimane basso per tutto il ciclo di vita del sistema, il design e buono. Se lo sforzo cresce a ogni rilascio, il design e cattivo. Caso studio: 8 rilasci, aumento del costo del 40x per linea di codice. Codice pulito + architettura pulita = minor sforzo totale. L'unico modo per andare veloci e andare bene.

## Quando usarlo

- Come criterio guida per ogni decisione architetturale: "questa scelta ridurra lo sforzo futuro?"
- Quando si valutano trade-off tra velocita di sviluppo e qualita architetturale
- Quando si giustificano investimenti in refactoring e pulizia del codice
- Come metrica per valutare il successo dell'architettura nel tempo

## Quando NON usarlo

- Non e un principio tecnico specifico, ma un obiettivo strategico di alto livello
- Non fornisce linee guida concrete su come strutturare il codice (complementare ad altri principi)
- In contesti dove il sistema e usa-e-getta (prototipi, esperimenti temporanei)

## Vantaggi

- Fornisce una metrica chiara e oggettiva (costo per modifica nel tempo)
- Allinea il team su un obiettivo comune e misurabile
- Giustifica l'investimento in qualita architetturale in termini di business
- Previene il degrado progressivo del sistema (entropy)

## Svantaggi

- Lo sforzo (effort) e difficile da misurare con precisione
- I benefici si vedono solo nel medio-lungo termine
- Puo essere usato per giustificare over-engineering
- Richiede disciplina costante: un singolo rilascio "sporco" puo avviare il degrado

## Regole

1. L'unica metrica di qualita del design e lo sforzo richiesto per le modifiche
2. Se lo sforzo per aggiungere una funzionalita cresce con ogni rilascio, il design e fallito
3. L'unico modo per andare veloci e andare bene — la fretta produce solo rallentamento cumulativo
4. L'architettura deve essere giudicata dal suo impatto sul costo del ciclo di vita, non dalla sua eleganza

## Best Practices

- Monitorare il costo per modifica (effort per feature/story) nel tempo come metrica chiave
- Investire in refactoring continuo per mantenere bassi i costi di modifica
- Applicare principi SOLID e architettura pulita come investimento, non come dogma
- Misurare regolarmente la soddisfazione del team rispetto alla facilita di modifica
- Prevedere nel planning il tempo per il mantenimento della qualita architetturale

## Errori comuni

- Misurare la produttivita come righe di codice scritte (incoraggia codice cattivo)
- Ottimizzare per la velocita del primo rilascio ignorando il costo dei successivi
- Ritardare il refactoring pensando di risparmiare tempo (accelera il degrado)
- Credere che "prototipale" significhi "senza regole" (il prototipo diventa produzione)

## Esempi

### ✅ Buon esempio: Investimento in architettura pulita

```java
// Interfaccia del repository nel dominio, implementazione nell'infrastruttura
// Cambiare DB richiede solo una nuova implementazione, non tocca il dominio
public interface UserRepository {
    User findById(Long id);
    void save(User user);
}

// Il dominio e puro, senza dipendenze infrastrutturali
public class RegisterUserUseCase {
    private final UserRepository userRepo;
    private final EmailService emailService;

    public RegisterUserUseCase(UserRepository userRepo, EmailService emailService) {
        this.userRepo = userRepo;
        this.emailService = emailService;
    }

    public User execute(RegisterUserRequest request) {
        User user = User.create(request.email(), request.name());
        userRepo.save(user);
        emailService.sendWelcome(user);
        return user;
    }
}

// Aggiungere una nuova funzionalita (es. audit log) e semplice:
// si aggiunge un nuovo use case senza toccare il codice esistente
```

Il sistema e progettato per evolvere: le dipendenze sono invertite, il dominio e protetto e lo sforzo per aggiungere funzionalita rimane costante.

### ❌ Cattivo esempio: Nessuna architettura, costo esplosivo

```java
// Dopo 8 rilasci, il costo per modifica e aumentato del 40x
// Classe "tuttofare" che mescola UI, business logic e dati
public class UserServlet extends HttpServlet {
    private Connection conn;

    @Override
    protected void doPost(HttpServletRequest req, HttpServletResponse resp) {
        String email = req.getParameter("email");
        String name = req.getParameter("name");

        // Business logic mescolata con UI e DB
        if (email == null || !email.contains("@")) {
            resp.sendError(400, "Invalid email");
            return;
        }

        try {
            // Dipendenza diretta dal DB
            PreparedStatement ps = conn.prepareStatement(
                "INSERT INTO users (email, name) VALUES (?, ?)");
            ps.setString(1, email);
            ps.setString(2, name);
            ps.executeUpdate();

            resp.setContentType("text/html");
            resp.getWriter().write("<h1>User created</h1>");
        } catch (SQLException e) {
            resp.sendError(500, "DB error");
        }
    }
}

// Ogni modifica richiede cambiamenti in tutta la classe.
// Cambiare UI, DB, o logica di business sono tutti accoppiati.
// Il costo per modifica cresce esponenzialmente.
```

Questa classe viola SRP, DIP, e non ha confini architetturali. Ogni modifica e costosa e rischiosa.

## Checklist

- [ ] Il costo per aggiungere una nuova funzionalita e stabile o decrescente
- [ ] Le modifiche locali non hanno effetti collaterali inaspettati
- [ ] L'architettura permette di cambiare infrastruttura (DB, UI, servizi esterni) senza modificare il dominio
- [ ] Il team non ha paura di fare refactoring
- [ ] Le stime delle nuove funzionalita non crescono a ogni release
- [ ] Il sistema puo evolvere senza riscritture totali

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | correlato | SRP riduce lo sforzo di modifica separando le responsabilita |
| [[polymorphism-dependency-inversion|Polymorphism and Dependency Inversion]] | fondamento | L'inversione delle dipendenze permette architetture che minimizzano lo sforzo |
| [[component-principles|Component Principles]] | correlato | I principi dei componenti aiutano a mantenere bassi i costi di modifica |
| [[packaging-principles|Packaging Principles]] | correlato | Una buona organizzazione dei package riduce lo sforzo di modifica |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 1 | — | Goal of Software Architecture: minimizzare le risorse umane, caso studio 40x costo per LOC |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
