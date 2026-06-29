---
dg-publish: true
graph-id: "liskov-substitution-principle"
category: "principle"
tags: [principle, clean-architecture]
created: 2026-06-29
---

# Liskov Substitution Principle (LSP)

> **Categoria**: principle
> **Priorita**: CRITICAL
> **ID Grafo**: `liskov-substitution-principle`

---

## Descrizione

Il Liskov Substitution Principle (LSP) definisce la corretta relazione di sottotipizzazione: "Se per ogni oggetto o1 di tipo S esiste un oggetto o2 di tipo T tale che per tutti i programmi P definiti in termini di T, il comportamento di P rimane invariato quando o1 viene sostituito a o2, allora S e un sottotipo di T." In pratica, una sottoclasse deve essere sostituibile alla sua superclasse senza alterare la correttezza del programma. Il problema Square/Rectangle dimostra che Square NON e un sottotipo appropriato di Rectangle perche altezza e larghezza cambiano indipendentemente in Rectangle ma insieme in Square. A livello architetturale, i servizi REST che falliscono quando l'URI cambia violano l'LSP. Le interfacce architetturali devono essere sostituibili.

## Quando usarlo

- Quando si progettano gerarchie di ereditarieta per garantire che le sottoclassi siano realmente sostituibili
- Quando si definiscono interfacce pubbliche di componenti architetturali
- Quando si implementano servizi REST che devono mantenere compatibilita tra versioni
- Quando si applica il Principio di Sostituzione in sistemi a plugin o con architettura a microservizi
- Quando si progettano contratti tra moduli che devono rimanere stabili

## Quando NON usarlo

- Quando si usano linguaggi che non supportano ereditarieta o polimorfismo
- Quando la relazione tra tipi e puramente funzionale e non comporta side effects
- Quando si lavora con classi finali o sigillate dove la sostituzione non e prevista
- In sistemi dove la composizione e usata esclusivamente al posto dell'ereditarieta

## Vantaggi

- Garantisce che il polimorfismo funzioni correttamente senza effetti collaterali
- Rende il codice piu prevedibile e robusto
- Previene bug sottili causati da violazioni di contratto nelle gerarchie
- A livello architetturale, assicura che i componenti possano essere scambiati senza impatti
- Rende il sistema aperto all'estensione (in combinazione con OCP)

## Svantaggi

- Puo richiedere una progettazione anticipata piu attenta delle gerarchie
- A volte porta a un'ereditarieta piu complessa per rispettare il contratto
- Non sempre e facile determinare se una violazione di LSP e presente
- Puo portare a preferire la composizione, che ha altri trade-off

## Regole

1. Una sottoclasse non deve indebolire le precondizioni della superclasse (accetta almeno quanto la superclasse)
2. Una sottoclasse non deve rafforzare le postcondizioni della superclasse (restituisce almeno quanto promesso)
3. Le invarianti della superclasse devono essere preservate dalla sottoclasse
4. Il vincolo storico (history constraint): la sottoclasse non deve introdurre vincoli di stato che la superclasse non aveva

## Best Practices

- Preferire la composizione all'ereditarieta per evitare violazioni implicite di LSP
- Progettare interfacce strette e focalizzate (ISP) per rendere piu facile la sostituibilita
- Usare Design by Contract: documentare precondizioni, postcondizioni e invarianti
- Verificare la sostituibilita con test specifici che usano la classe base
- A livello architetturale, progettare interfacce REST stabili e versionate
- Testare le sottoclassi con gli stessi test della superclasse

## Errori comuni

- Implementare Square come sottoclasse di Rectangle (modifica indipendente di altezza e larghezza vs. modifica accoppiata)
- Servizi REST che cambiano URI o formato delle risposte tra versioni senza compatibilita
- Sottoclassi che lanciano eccezioni non previste dalla superclasse
- Sottoclassi che restituiscono null dove la superclasse restituisce un oggetto valido
- Fare instanceof o type-checking per gestire diversamente le sottoclassi

## Esempi

### ✅ Buon esempio: Interfaccia Shape sostituibile

```java
public interface Shape {
    int area();
}

public class Rectangle implements Shape {
    private final int width;
    private final int height;

    public Rectangle(int width, int height) {
        this.width = width;
        this.height = height;
    }

    @Override
    public int area() {
        return width * height;
    }
}

public class Square implements Shape {
    private final int side;

    public Square(int side) {
        this.side = side;
    }

    @Override
    public int area() {
        return side * side;
    }
}

// Client: funziona con qualsiasi Shape senza conoscere il tipo concreto
public class AreaCalculator {
    public int totalArea(List<Shape> shapes) {
        return shapes.stream().mapToInt(Shape::area).sum();
    }
}
```

Square e Rectangle sono entrambi sostituibili a Shape perche il client dipende solo dal contratto `area()`. Nessun client si aspetta che altezza e larghezza siano indipendenti.

### ❌ Cattivo esempio: Square estende Rectangle (violazione LSP)

```java
public class Rectangle {
    private int width;
    private int height;

    public void setWidth(int width) { this.width = width; }
    public void setHeight(int height) { this.height = height; }
    public int area() { return width * height; }
}

public class Square extends Rectangle {
    @Override
    public void setWidth(int width) {
        super.setWidth(width);
        super.setHeight(width); // viola LSP: modifica anche height
    }

    @Override
    public void setHeight(int height) {
        super.setHeight(height);
        super.setWidth(height); // viola LSP: modifica anche width
    }
}

// Client: si aspetta comportamento da Rectangle
public class Client {
    public void resize(Rectangle r) {
        r.setWidth(5);
        r.setHeight(10);
        // Per Rectangle, area = 50. Per Square, area = 100. VIOLAZIONE!
        assert r.area() == 50 : "LSP violato!";
    }
}
```

Square non e sostituibile a Rectangle perche altera le postcondizioni dei setter: cambiare altezza in Rectangle non modifica la larghezza, ma in Square si. Il client che usa Rectangle si trova con un comportamento inaspettato.

## Checklist

- [ ] Ogni sottoclasse puo essere usata al posto della superclasse senza modificare il comportamento atteso del client
- [ ] Non ci sono controlli instanceof o type-casting per gestire diversamente le sottoclassi
- [ ] Le precondizioni delle sottoclassi non sono piu forti di quelle della superclasse
- [ ] Le postcondizioni delle sottoclassi non sono piu deboli di quelle della superclasse
- [ ] Le eccezioni lanciate dalle sottoclassi sono sottotipi di quelle dichiarate dalla superclasse
- [ ] A livello architetturale, le interfacce REST sono backward-compatible
- [ ] I test che passano per la superclasse passano anche per le sottoclassi

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[open-closed-principle|Open-Closed Principle]] | complementare | LSP garantisce che il polimorfismo funzioni per estendere senza modificare |
| [[interface-segregation-principle|Interface Segregation Principle]] | correlato | Interfacce piccole facilitano la sostituibilita LSP |
| [[dependency-inversion-principle|Dependency Inversion Principle]] | correlato | LSP e necessario per invertire dipendenze in modo sicuro |
| [[polymorphism-dependency-inversion|Polymorphism and Dependency Inversion]] | fondamento | LSP abilita il polimorfismo sicuro alla base dell'architettura |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 9 | — | Definizione formale LSP, problema Square/Rectangle, violazioni architetturali |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
