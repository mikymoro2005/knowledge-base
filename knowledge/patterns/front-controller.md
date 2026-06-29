---
dg-publish: true
graph-id: "front-controller"
category: "patterns"
tags: [patterns]
created: 2026-06-29
---

# Front Controller

> **Categoria**: patterns
> **Priorità**: HIGH
> **ID Grafo**: `front-controller`

---

## Descrizione

Single handler for all requests. Centralized processing: authentication, logging, routing. Dispatches to specific handlers. MVC frameworks (Spring MVC DispatcherServlet). Avoids duplicated handler logic.

## Quando usarlo

See .md

## Quando NON usarlo

See .md

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
/**
 * Front Controller: un unico entry point gestisce tutte le richieste HTTP.
 * Centralizza autenticazione, logging, routing, error handling.
 */
@RestController
public class DispatcherServlet extends HttpServlet {
    // In Spring, il DispatcherServlet è già un Front Controller!
    // Ma ecco come funziona sotto il cofano:

    @Override
    protected void service(HttpServletRequest req, HttpServletResponse resp) {
        try {
            // 1. Logging centralizzato
            logger.info("{} {}", req.getMethod(), req.getRequestURI());
            // 2. Autenticazione
            if (!authFilter.authenticate(req)) {
                resp.setStatus(401);
                return;
            }
            // 3. Routing alla handler giusta
            Handler handler = handlerMapping.resolve(req);
            // 4. Esecuzione
            ModelAndView mav = handler.handle(req);
            // 5. Rendering risposta
            viewResolver.resolve(mav).render(resp);
        } catch (Exception e) {
            errorHandler.handle(e, resp);  // 6. Error handling centralizzato
        }
    }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: ogni servlet gestisce autenticazione, logging, errori duplicati
public class OrdersServlet extends HttpServlet {
    protected void doGet(HttpServletRequest req, HttpServletResponse resp) {
        if (req.getSession().getAttribute("user") == null) {  // Auth duplicato!
            resp.setStatus(401); return;
        }
        System.out.println("Orders: " + req.getRequestURI());  // Logging ad-hoc
        try { /* ... */ } catch (Exception e) { e.printStackTrace(); }  // No error handling
    }
}
public class ProductsServlet extends HttpServlet {
    // Stessa auth, stesso logging, stesso error handling copiato — DRY violato!
    protected void doGet(HttpServletRequest req, HttpServletResponse resp) {
        if (req.getSession().getAttribute("user") == null) { resp.setStatus(401); return; }
        System.out.println("Products: " + req.getRequestURI());
        try { /* ... */ } catch (Exception e) { e.printStackTrace(); }
    }
}
```


## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | Front Controller centralizza il routing e la gestione delle richieste in un unico punto |
| [[command|Command]] | RELATED_TO | Front Controller può usare il pattern Command per incapsulare le azioni delle richieste |
| [[page-controller|Page Controller]] | ALTERNATIVE_TO | Page Controller distribuisce il controllo su più pagine; Front Controller lo centralizza in un solo punto |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| PoEAA (Fowler) |  | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
