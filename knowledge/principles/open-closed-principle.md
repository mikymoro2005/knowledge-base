---
dg-publish: true
graph-id: "open-closed-principle"
category: "principle"
tags: [principle, clean-code, clean-architecture]
created: 2026-06-29
---

# Open-Closed Principle

> **Categoria**: principle
> **Priorita**: HIGH
> **ID Grafo**: `ocp`

---

## Descrizione

Classes should be open for extension but closed for modification. You should be able to extend the behavior of a module without modifying its source code. This is achieved through abstraction and polymorphism. OCP is violated when every new feature requires modifying many existing classes, or when switch/if-else chains need to change for every new type.

## Quando usarlo

- When designing core modules or libraries that will be used by multiple clients
- When new features are frequently added to a codebase
- When a module has stable, well-tested behavior that should not be touched
- When switch statements or if-else chains grow with each new type
- When building plugin or extension architectures

## Quando NON usarlo

- For simple, stable code that rarely changes -- the abstraction overhead is not justified
- In early-stage prototypes where requirements are volatile and abstractions will be wrong
- When the closed behavior itself is the part that needs to change (e.g., business rules in flux)
- When applying OCP leads to an overly complex hierarchy of interfaces and classes

## Vantaggi

- Existing, tested code is not modified, reducing regression risk
- New features are added by writing new code, not editing old code
- Enables polymorphic behavior through interfaces and abstract classes
- Supports plugin, strategy, and decorator patterns naturally
- Improves maintainability and scalability of the codebase

## Svantaggi

- Requires upfront design of abstractions, which can be wrong
- Increases the number of classes and interfaces
- Can lead to premature abstraction if applied before the variation points are clear
- May make the system harder to understand for newcomers

## Regole

1. A class should not need to be modified when a new behavior is added
2. Use interfaces or abstract classes to define extension points
3. New implementations of an interface should not require changes to existing code
4. Switch statements that need to grow for each new type violate OCP -- refactor them into polymorphic dispatch

## Best Practices

- Identify the points of variation in your system and abstract them behind interfaces
- Use the Strategy pattern to vary algorithms without changing the context
- Use the Template Method pattern to let subclasses define specific steps
- Prefer composition over inheritance for extending behavior
- Keep interfaces focused (Interface Segregation Principle) to avoid forcing implementations to depend on methods they do not use

## Errori comuni

- Adding new `if` or `else if` branches for every new feature instead of using polymorphism
- Modifying a well-tested base class instead of extending it
- Creating abstractions for everything, even when there is no variation
- Using inheritance when composition would provide better extension without modification
- Forgetting that "closed for modification" means the module's source should not change, not that you cannot fix bugs

## Esempi

### ✅ Buon esempio

```java
public interface Shape {
    double calculateArea();
}

public class Rectangle implements Shape {
    private double width;
    private double height;

    public Rectangle(double width, double height) {
        this.width = width;
        this.height = height;
    }

    @Override
    public double calculateArea() {
        return width * height;
    }
}

public class Circle implements Shape {
    private double radius;

    public Circle(double radius) {
        this.radius = radius;
    }

    @Override
    public double calculateArea() {
        return Math.PI * radius * radius;
    }
}

public class AreaCalculator {
    public double totalArea(List<Shape> shapes) {
        return shapes.stream()
                .mapToDouble(Shape::calculateArea)
                .sum();
    }
}
```

Per aggiungere una nuova forma (es. `Triangle`), si crea una nuova classe che implementa `Shape` senza modificare `AreaCalculator`. Il sistema e aperto all'estensione ma chiuso alla modifica.

### ❌ Cattivo esempio

```java
public class AreaCalculator {
    public double totalArea(List<Object> shapes) {
        double total = 0;
        for (Object shape : shapes) {
            if (shape instanceof Rectangle) {
                Rectangle r = (Rectangle) shape;
                total += r.getWidth() * r.getHeight();
            } else if (shape instanceof Circle) {
                Circle c = (Circle) shape;
                total += Math.PI * c.getRadius() * c.getRadius();
            }
            // Ogni nuova forma richiede un nuovo else-if qui
        }
        return total;
    }
}
```

Ogni nuova forma richiede di modificare `AreaCalculator`, violando OCP. Il metodo `totalArea` deve essere modificato ogni volta che si introduce una nuova forma, aumentando il rischio di regressioni.

## Checklist

- [ ] L'aggiunta di una nuova funzionalita richiede la modifica di classi esistenti?
- [ ] Le variazioni del sistema sono incapsulate dietro interfacce stabili?
- [ ] I switch/if-else che discriminano per tipo sono eliminati?
- [ ] Le classi base/core sono stabili e non toccate da settimane/mesi?
- [ ] Le nuove feature richiedono solo aggiunta di nuove classi?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | complementare | SRP mantiene le classi focalizzate; OCP le rende estensibili |
| [[factory-pattern|Factory Pattern]] | implementa | Factory pattern aiuta a creare oggetti polimorfici senza violare OCP |
| [[dependency-inversion-principle|Dependency Inversion Principle]] | complementare | DIP fornisce le astrazioni necessarie per OCP |
| [[kiss|KISS]] | bilanciamento | KISS evita l'astrazione eccessiva quando si applica OCP |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 3 | 35+ | Functions and switch statements violate OCP |
| Clean Code | 10 | 195+ | Classes should be open for extension but closed for modification |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
