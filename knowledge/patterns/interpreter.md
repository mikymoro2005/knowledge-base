# Interpreter

> **Categoria**: pattern
> **Priorita**: MEDIUM
> **ID Grafo**: `interpreter`

---

## Descrizione

Interpreter e un pattern comportamentale che definisce una rappresentazione per la grammatica di un linguaggio e un interprete per interpretare le frasi di quel linguaggio. Il pattern utilizza AbstractExpression che dichiara interpret(Context), TerminalExpression per i simboli terminali, e NonterminalExpression per le regole di composizione. Ogni espressione nella grammatica diventa una classe nell'albero di parsing.

## Quando usarlo

- Quando la grammatica del linguaggio da interpretare e semplice e stabile
- Quando l'efficienza non e la preoccupazione principale
- Quando si ha una gerarchia di regole grammaticali che puo essere rappresentata come albero di oggetti
- Quando si vuole implementare un linguaggio di scripting semplice, espressioni matematiche, o query filter language

## Quando NON usarlo

- Quando la grammatica e complessa con molte regole (centinaia) - in questo caso un parser generator e piu appropriato
- Quando le prestazioni sono critiche - l'interpretazione tramite albero e lenta rispetto a codice compilato
- Quando la grammatica cambia frequentemente - mantenere molte classi di espressioni diventa oneroso
- Quando esistono gia parser generator come ANTLR, JavaCC, o librerie come Parboiled

## Vantaggi

- La grammatica e facilmente estendibile: aggiungere una nuova regola significa aggiungere una nuova classe di espressione
- L'implementazione dell'interprete e relativamente semplice per grammaticale piccole
- Il pattern si integra bene con il pattern Composite per rappresentare la struttura ad albero
- Ogni regola grammaticale e rappresentata da una classe separata, facilitando testing e manutenzione

## Svantaggi

- Per grammaticale complesse, il numero di classi cresce esponenzialmente con il numero di regole
- L'interpretazione tramite visiting tree e inefficiente per grandi input
- La manutenzione diventa difficile quando la grammatica evolve e cresce
- Pattern limitato a linguaggi con grammatiche semplici e ben definite

## Regole

1. Definire AbstractExpression con metodo interpret(Context) che tutte le espressioni devono implementare
2. TerminalExpression implementa la gestione dei simboli terminali della grammatica
3. NonterminalExpression mantiene riferimenti ad altre espressioni (figli) e compone i risultati
4. Il Context contiene lo stato globale dell'interpretazione (es. valori delle variabili)

## Best Practices

- Valutare sempre se la grammatica e abbastanza semplice da giustificare l'uso del pattern (regola del pollice: meno di 20 regole)
- Utilizzare il pattern Visitor per separare l'interpretazione dalla struttura dell'albero
- Mantenere il Context semplice e immutabile quando possibile per evitare side effect
- Considerare Flyweight per condividere oggetti TerminalExpression che appaiono frequentemente
- Combinare con Composite per la struttura ad albero delle espressioni

## Errori comuni

- Applicare il pattern a grammatiche troppo complesse, creando un'esplosione di classi ingestibile
- Mescolare la logica di parsing con la logica di interpretazione, violando la separazione delle responsabilita
- Non utilizzare un Context appropriato, causando problemi con la gestione dello stato tra espressioni
- Ignorare l'efficienza, creando alberi di espressioni profondi che degradano le prestazioni

## Esempi

### Buon esempio

```java
// Context: mantiene i valori delle variabili booleane
public class Context {
    private Map<String, Boolean> variables = new HashMap<>();

    public void setVariable(String name, boolean value) {
        variables.put(name, value);
    }

    public boolean getVariable(String name) {
        return variables.getOrDefault(name, false);
    }
}

// AbstractExpression
public interface BooleanExpression {
    boolean evaluate(Context context);
}

// TerminalExpression: Variable
public class VariableExpression implements BooleanExpression {
    private String name;

    public VariableExpression(String name) {
        this.name = name;
    }

    @Override
    public boolean evaluate(Context context) {
        return context.getVariable(name);
    }
}

// TerminalExpression: Constant
public class ConstantExpression implements BooleanExpression {
    private boolean value;

    public ConstantExpression(boolean value) {
        this.value = value;
    }

    @Override
    public boolean evaluate(Context context) {
        return value;
    }
}

// NonterminalExpression: And
public class AndExpression implements BooleanExpression {
    private BooleanExpression left;
    private BooleanExpression right;

    public AndExpression(BooleanExpression left, BooleanExpression right) {
        this.left = left;
        this.right = right;
    }

    @Override
    public boolean evaluate(Context context) {
        return left.evaluate(context) && right.evaluate(context);
    }
}

// NonterminalExpression: Or
public class OrExpression implements BooleanExpression {
    private BooleanExpression left;
    private BooleanExpression right;

    public OrExpression(BooleanExpression left, BooleanExpression right) {
        this.left = left;
        this.right = right;
    }

    @Override
    public boolean evaluate(Context context) {
        return left.evaluate(context) || right.evaluate(context);
    }
}

// NonterminalExpression: Not
public class NotExpression implements BooleanExpression {
    private BooleanExpression expression;

    public NotExpression(BooleanExpression expression) {
        this.expression = expression;
    }

    @Override
    public boolean evaluate(Context context) {
        return !expression.evaluate(context);
    }
}

// Utilizzo
public class InterpreterDemo {
    public static void main(String[] args) {
        // Costruisce l'espressione: (x AND y) OR NOT z
        Context ctx = new Context();
        ctx.setVariable("x", true);
        ctx.setVariable("y", false);
        ctx.setVariable("z", true);

        BooleanExpression x = new VariableExpression("x");
        BooleanExpression y = new VariableExpression("y");
        BooleanExpression z = new VariableExpression("z");

        BooleanExpression expression = new OrExpression(
            new AndExpression(x, y),
            new NotExpression(z)
        );

        boolean result = expression.evaluate(ctx);
        System.out.println("Result: " + result); // (true AND false) OR NOT true = false OR false = false

        ctx.setVariable("z", false);
        result = expression.evaluate(ctx);
        System.out.println("Result after z=false: " + result); // (true AND false) OR NOT false = false OR true = true
    }
}
```

Buon esempio: La grammatica delle espressioni booleane e semplice e stabile. Ogni regola grammaticale (AND, OR, NOT) e una classe separata. Il Context mantiene separato lo stato delle variabili. L'aggiunta di una nuova operazione (es. XOR) richiede solo una nuova classe XorExpression. La struttura ad albero si combina naturalmente con Composite.

### Cattivo esempio

```java
// Cattivo esempio: valutazione inline di espressioni booleane con parsing manuale
public class BooleanEvaluator {
    private Map<String, Boolean> variables = new HashMap<>();

    public void setVariable(String name, boolean value) {
        variables.put(name, value);
    }

    public boolean evaluate(String expression) {
        // Parsing e valutazione inline - terribile da mantenere
        expression = expression.trim();

        // Gestione NOT
        if (expression.startsWith("NOT ")) {
            String inner = expression.substring(4);
            return !evaluateSimple(inner);
        }

        // Gestione AND (destra -> sinistra per semplicita)
        if (expression.contains(" AND ")) {
            String[] parts = expression.split(" AND ", 2);
            return evaluateSimple(parts[0]) && evaluateSimple(parts[1]);
        }

        // Gestione OR (destra -> sinistra per semplicita)
        if (expression.contains(" OR ")) {
            String[] parts = expression.split(" OR ", 2);
            return evaluateSimple(parts[0]) || evaluateSimple(parts[1]);
        }

        // Variabile o costante
        return evaluateSimple(expression);
    }

    private boolean evaluateSimple(String expr) {
        expr = expr.trim();
        if (expr.equals("true")) return true;
        if (expr.equals("false")) return false;
        return variables.getOrDefault(expr, false);
    }
}

// Utilizzo
public class BadInterpreterDemo {
    public static void main(String[] args) {
        BooleanEvaluator evaluator = new BooleanEvaluator();
        evaluator.setVariable("x", true);
        evaluator.setVariable("y", false);

        // Funziona per casi semplici
        System.out.println(evaluator.evaluate("x AND y"));
        System.out.println(evaluator.evaluate("x OR y"));

        // Ma fallisce per espressioni annidate complesse
        // NOT ha priorita su AND? Su OR?
        // "x AND y OR NOT z" - ambiguita!
        // "NOT x AND y" - priorita?

        // Aggiungere nuove operazioni (XOR, NAND) richiede modifica di questa classe
        // Il codice e fragile e non gestisce correttamente la precedenza degli operatori
        // Non c'e una rappresentazione intermedia (AST) quindi non si puo analizzare o ottimizzare
    }
}
```

Cattivo esempio: La valutazione inline mescola parsing e interpretazione in un unico metodo, violando la separazione delle responsabilita. Non c'e una rappresentazione intermedia (AST) quindi non si puo analizzare, ottimizzare, o trasformare l'espressione prima di valutarla. La gestione della precedenza degli operatori e ambigua e incline a bug. Ogni nuova operazione richiede la modifica della classe BooleanEvaluator, violando Open-Closed.

## Checklist

- [ ] La grammatica e semplice e stabile (meno di 20 regole) prima di applicare il pattern
- [ ] AbstractExpression definisce interpret(Context) per tutte le espressioni
- [ ] TerminalExpression gestisce i simboli terminali della grammatica
- [ ] NonterminalExpression compone altre espressioni e delega l'interpretazione
- [ ] Il Context e separato e contiene solo lo stato dell'interpretazione
- [ ] La struttura ad albero delle espressioni e navigabile (integrazione con Composite)
- [ ] Nuove regole grammaticali possono essere aggiunte senza modificare quelle esistenti
- [ ] Il parsing (costruzione dell'albero) e separato dall'interpretazione

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | interpreter separa un aspetto specifico del comportamento in una classe dedicata |
| [Composite](../structural/composite.md) | si combina | Composite e la struttura naturale per rappresentare l'albero delle espressioni |
| [Visitor](visitor.md) | si combina | Visitor permette di aggiungere operazioni all'albero delle espressioni senza modificare le classi |
| [Flyweight](../structural/flyweight.md) | si combina | Flyweight puo condividere oggetti TerminalExpression per variabili ripetute |
| [Template Method](template-method.md) | alternativa | Template Method definisce lo scheletro dell'interpretazione in pattern simili |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | 5.3 | 243-254 | Pattern description, structure, and consequences |
| Design Patterns (GoF) | 5.3 | 252-254 | Sample code: BooleanExp, VariableExp, AndExp |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
