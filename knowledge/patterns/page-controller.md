---
dg-publish: true
graph-id: "page-controller"
category: "patterns"
tags: [patterns]
created: 2026-06-29
---

# Page Controller

> **Categoria**: patterns
> **Priorità**: HIGH
> **ID Grafo**: `page-controller`

---

## Descrizione

One controller per web page. Each page has own handler object. Simple mapping: URL → controller → view. Good for simple sites. Gets messy with common behavior across pages.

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
 * Page Controller: una controller per pagina/risorsa.
 * Semplice, diretto — buono per siti con poche pagine.
 */
@Controller
public class ProductPageController {
    @GetMapping("/products/{id}")
    public String showProduct(@PathVariable Long id, Model model) {
        Product product = productService.findById(id);
        List<Review> reviews = reviewService.findForProduct(id);
        model.addAttribute("product", product);
        model.addAttribute("reviews", reviews);
        return "product/detail";  // template product/detail.html
    }

    @GetMapping("/products/{id}/edit")
    public String editForm(@PathVariable Long id, Model model) {
        model.addAttribute("product", productService.findById(id));
        return "product/edit";
    }

    @PostMapping("/products/{id}")
    public String update(@PathVariable Long id, @Valid ProductForm form) {
        productService.update(id, form.toCommand());
        return "redirect:/products/" + id;
    }
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: megacontroller che gestisce 20 pagine diverse
@Controller
public class MegaController {
    @GetMapping("/products")       public String products(...) { /* */ }
    @GetMapping("/orders")         public String orders(...) { /* */ }
    @GetMapping("/customers")      public String customers(...) { /* */ }
    @GetMapping("/invoices")       public String invoices(...) { /* */ }
    @GetMapping("/reports")        public String reports(...) { /* */ }
    @GetMapping("/settings")       public String settings(...) { /* */ }
    // 10k+ linee, impossibile da mantenere
}
```


## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[front-controller|Front Controller]] | ALTERNATIVE_TO | Page Controller distribuisce il controllo su più pagine; Front Controller lo centralizza in un solo punto |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| PoEAA (Fowler) |  | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
