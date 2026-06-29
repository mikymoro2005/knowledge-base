---
dg-publish: true
graph-id: "template-view"
category: "patterns"
tags: [patterns]
created: 2026-06-29
---

# Template View

> **Categoria**: patterns
> **Priorità**: HIGH
> **ID Grafo**: `template-view`

---

## Descrizione

Render information into HTML by embedding markers in HTML page. Server-side rendering. JSP, ASP, PHP, ERB, Thymeleaf. Template engine + helper objects. Simple, familiar. Can get logic into templates if not careful.

## Quando usarlo

See .md

## Quando NON usarlo

See .md

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
// Controller: prepara i dati per il template
@Controller
public class InvoiceController {
    @GetMapping("/invoices/{id}")
    public String view(@PathVariable Long id, Model model) {
        Invoice invoice = invoiceService.findById(id);
        model.addAttribute("invoice", invoice);
        return "invoice/template"; // Template View: rendering lato server
    }
}

// Template Thymeleaf (invoice/template.html):
// <h1>Fattura #<span th:text="${invoice.number}">123</span></h1>
// <p>Cliente: <span th:text="${invoice.customerName}">Mario Rossi</span></p>
// <tr th:each="item : ${invoice.lineItems}">
//     <td th:text="${item.description}">Prodotto</td>
//     <td th:text="${'€' + #numbers.formatDecimal(item.price, 0, 2)}">€10.00</td>
// </tr>
```

### ❌ Cattivo esempio

```java
// CATTIVO: HTML generato concatenando stringhe in Java -> XSS + illegibile
@Controller
public class BrokenInvoiceController {
    @GetMapping("/invoices/{id}")
    public ResponseEntity<String> view(@PathVariable Long id) {
        Invoice inv = invoiceService.findById(id);
        String html = "<h1>Fattura #" + inv.getNumber() + "</h1>"
            + "<p>Cliente: " + inv.getCustomerName() + "</p>"; // XSS risk!
        return ResponseEntity.ok(html); // Template? No, concatenazione selvaggia
    }
}
```


## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | Template View separa la logica di rendering dalla business logic |
| [[presenter-view|Presenter and View]] | ALTERNATIVE_TO | Template View accoppia vista al modello; Presenter-View disaccoppia con un intermediario |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| PoEAA (Fowler) |  | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
