# Visitor

> **Categoria**: pattern
> **Priorita**: MEDIUM
> **ID Grafo**: `visitor`

---

## Descrizione

Visitor e un pattern comportamentale che rappresenta un'operazione da eseguire sugli elementi di una struttura di oggetti. Permette di definire una nuova operazione senza cambiare le classi degli elementi su cui opera. Il Visitor dichiara un metodo visitConcreteElement() per ogni tipo di elemento concreto. Ogni Element implementa accept(Visitor) che chiama il metodo visit appropriato sul Visitor, implementando il meccanismo di double dispatch.

## Quando usarlo

- Quando una struttura di oggetti contiene molti tipi diversi di elementi con interfacce diverse e si vogliono eseguire operazioni che dipendono dal tipo concreto
- Quando si vogliono aggiungere nuove operazioni a una gerarchia di classi senza modificarle
- Quando le operazioni eseguite sugli elementi cambiano frequentemente, ma le classi degli elementi sono stabili
- Quando un'operazione deve essere eseguita su tutti gli elementi di una struttura composita (es. AST, document tree)
- Quando il double dispatch e necessario per selezionare l'operazione corretta in base al tipo di elemento e al tipo di visitor

## Quando NON usarlo

- Quando le classi degli elementi cambiano frequentemente (ogni cambiamento richiede aggiornamento di TUTTI i Visitor)
- Quando l'attraversamento della struttura e semplice e puo essere gestito con Iterator
- Quando le operazioni sono poche e non si prevede che aumentino
- Quando le classi degli elementi sono poche (2-3) e le operazioni sono semplici
- Quando l'incapsulamento degli elementi deve essere preservato (Visitor richiede interfacce pubbliche per accedere allo stato)

## Vantaggi

- Rende facile aggiungere nuove operazioni a una gerarchia di classi: basta creare un nuovo Visitor
- Raccoglie operazioni correlate in un'unica classe Visitor, centralizzando la logica
- Permette di accumulare stato attraverso la struttura mentre si visita (il Visitor puo avere stato interno)
- Separa le operazioni dalla struttura degli oggetti (Single Responsibility)
- Implementa il double dispatch, permettendo di selezionare l'operazione in base al tipo di elemento E al tipo di visitor

## Svantaggi

- Aggiungere un nuovo tipo di elemento richiede la modifica di TUTTI i Visitor esistenti (violazione di Open-Closed se gli elementi cambiano)
- Il Visitor deve avere accesso allo stato interno degli elementi, rompendo potenzialmente l'incapsulamento
- La gerarchia dei Visitor e parallela alla gerarchia degli Elementi, creando complessita
- Il pattern e complesso da capire e implementare rispetto ad alternative piu semplici
- L'interfaccia del Visitor puo diventare molto grande con molti tipi di elementi

## Regole

1. Ogni ConcreteElement deve implementare accept(Visitor) che chiama visitor.visitConcreteElement(this)
2. Il Visitor deve dichiarare un metodo visit separato per ogni ConcreteElement della gerarchia
3. L'Element client deve chiamare accept() sull'elemento con il Visitor desiderato
4. L'ObjectStructure deve fornire un modo per iterare sugli elementi (solitamente con Iterator)
5. Il double dispatch si realizza con due chiamate: element.accept(visitor) che chiama visitor.visitElement(element)

## Best Practices

- Usare Visitor quando la gerarchia degli elementi e stabile e le operazioni sono variabili
- Considerare l'uso di un ObjectStructure che gestisce l'attraversamento e accetta Visitor
- Mantenere l'interfaccia Visitor focalizzata e non troppo grande
- Se necessario, usare un Visitor astratto con implementazioni di default per ridurre l'impatto di aggiungere nuovi elementi
- Per strutture composite, integrare Visitor con Composite per navigare l'albero durante la visita
- Documentare chiaramente il double dispatch e l'ordine di visita

## Errori comuni

- Aggiungere nuovi tipi di elemento frequentemente, costringendo a modificare tutti i Visitor (costo elevato)
- Creare Visitor che modificano lo stato degli elementi invece di solo leggerlo (effetti collaterali indesiderati)
- Non utilizzare il double dispatch correttamente, causando chiamate al metodo sbagliato
- Implementare la logica di attraversamento della struttura all'interno del Visitor invece che nell'ObjectStructure
- Forzare l'uso di Visitor quando un semplice Iterator con callback sarebbe sufficiente

## Esempi

### Buon esempio

```java
// Element interface
public interface Node {
    void accept(NodeVisitor visitor);
}

// ConcreteElement: AssignmentNode
public class AssignmentNode implements Node {
    private String variable;
    private String expression;

    public AssignmentNode(String variable, String expression) {
        this.variable = variable;
        this.expression = expression;
    }

    public String getVariable() { return variable; }
    public String getExpression() { return expression; }

    @Override
    public void accept(NodeVisitor visitor) {
        visitor.visitAssignmentNode(this);
    }
}

// ConcreteElement: VariableRefNode
public class VariableRefNode implements Node {
    private String name;
    private boolean isDeclared;

    public VariableRefNode(String name) {
        this.name = name;
        this.isDeclared = false;
    }

    public String getName() { return name; }
    public boolean isDeclared() { return isDeclared; }
    public void setDeclared(boolean declared) { this.isDeclared = declared; }

    @Override
    public void accept(NodeVisitor visitor) {
        visitor.visitVariableRefNode(this);
    }
}

// ConcreteElement: PrintNode
public class PrintNode implements Node {
    private String message;

    public PrintNode(String message) {
        this.message = message;
    }

    public String getMessage() { return message; }

    @Override
    public void accept(NodeVisitor visitor) {
        visitor.visitPrintNode(this);
    }
}

// Visitor interface - un metodo per ogni ConcreteElement
public interface NodeVisitor {
    void visitAssignmentNode(AssignmentNode node);
    void visitVariableRefNode(VariableRefNode node);
    void visitPrintNode(PrintNode node);
}

// ConcreteVisitor: TypeCheckingVisitor
public class TypeCheckingVisitor implements NodeVisitor {
    private List<String> declaredVariables = new ArrayList<>();
    private boolean hasErrors = false;

    @Override
    public void visitAssignmentNode(AssignmentNode node) {
        String var = node.getVariable();
        declaredVariables.add(var);
        System.out.println("[TypeCheck] Assignment: " + var + " = " + node.getExpression());
    }

    @Override
    public void visitVariableRefNode(VariableRefNode node) {
        if (!declaredVariables.contains(node.getName())) {
            System.out.println("[TypeCheck] ERROR: Variable '" + node.getName() + "' not declared!");
            hasErrors = true;
        } else {
            System.out.println("[TypeCheck] Variable '" + node.getName() + "' OK");
        }
    }

    @Override
    public void visitPrintNode(PrintNode node) {
        System.out.println("[TypeCheck] Print statement: '" + node.getMessage() + "'");
    }

    public boolean hasErrors() { return hasErrors; }
}

// ConcreteVisitor: CodeGeneratingVisitor
public class CodeGeneratingVisitor implements NodeVisitor {
    private StringBuilder generatedCode = new StringBuilder();

    @Override
    public void visitAssignmentNode(AssignmentNode node) {
        generatedCode.append("  ").append(node.getVariable())
                     .append(" = ").append(node.getExpression()).append(";\n");
        System.out.println("[CodeGen] Generated assignment for '" + node.getVariable() + "'");
    }

    @Override
    public void visitVariableRefNode(VariableRefNode node) {
        generatedCode.append(node.getName());
        System.out.println("[CodeGen] Generated variable reference: " + node.getName());
    }

    @Override
    public void visitPrintNode(PrintNode node) {
        generatedCode.append("  System.out.println(\"").append(node.getMessage()).append("\");\n");
        System.out.println("[CodeGen] Generated print statement");
    }

    public String getGeneratedCode() { return generatedCode.toString(); }
}

// ObjectStructure: AST Program
public class Program {
    private List<Node> nodes = new ArrayList<>();

    public void addNode(Node node) {
        nodes.add(node);
    }

    // Accetta un Visitor e lo applica a tutti i nodi
    public void accept(NodeVisitor visitor) {
        for (Node node : nodes) {
            node.accept(visitor);
        }
    }
}

// Utilizzo
public class VisitorDemo {
    public static void main(String[] args) {
        // Costruisce un AST: x = 5; y = x + 3; print(y);
        Program program = new Program();
        program.addNode(new AssignmentNode("x", "5"));
        program.addNode(new AssignmentNode("y", "x + 3"));
        program.addNode(new VariableRefNode("y"));
        program.addNode(new PrintNode("Result"));

        // Type checking - prima operazione
        System.out.println("=== Type Checking ===");
        TypeCheckingVisitor typeChecker = new TypeCheckingVisitor();
        program.accept(typeChecker);
        System.out.println("Errors: " + typeChecker.hasErrors());

        // Code generation - seconda operazione (nuovo Visitor)
        System.out.println("\n=== Code Generation ===");
        CodeGeneratingVisitor codeGen = new CodeGeneratingVisitor();
        program.accept(codeGen);
        System.out.println("Generated code:\n" + codeGen.getGeneratedCode());
    }
}
```

Buon esempio: L'AST (Program con AssignmentNode, VariableRefNode, PrintNode) ha una gerarchia stabile. Nuove operazioni (TypeCheckingVisitor, CodeGeneratingVisitor) possono essere aggiunte senza modificare i nodi dell'AST. Il double dispatch garantisce che il metodo visit giusto venga chiamato per ogni tipo di nodo. L'ObjectStructure (Program) gestisce l'attraversamento, mentre i Visitor contengono le operazioni.

### Cattivo esempio

```java
// Cattivo esempio: operazioni distribuite in ogni classe di elemento
public abstract class BadNode {
    public abstract String typeCheck();
    public abstract String generateCode();
    public abstract String interpret();

    // Aggiungere una nuova operazione richiede modifica di TUTTE le sottoclassi!
}

public class BadAssignmentNode extends BadNode {
    private String variable;
    private String expression;

    @Override
    public String typeCheck() {
        return "TypeCheck: " + variable + " = " + expression;
    }

    @Override
    public String generateCode() {
        return "  " + variable + " = " + expression + ";";
    }

    @Override
    public String interpret() {
        return "Interpret: " + expression;
    }
}

public class BadVariableRefNode extends BadNode {
    private String name;

    @Override
    public String typeCheck() {
        return "TypeCheck: variable " + name;
    }

    @Override
    public String generateCode() {
        return name;
    }

    @Override
    public String interpret() {
        return "Interpret: lookup " + name;
    }
}
```

Cattivo esempio: Ogni nuova operazione (es. optimize(), formatCode(), countNodes()) richiede la modifica di TUTTE le classi di nodi esistenti (violazione di Open-Closed). Le operazioni sono distribuite in tutte le classi, rendendo difficile trovare e modificare la logica correlata. Non e possibile aggiungere un'operazione senza modificare ogni elemento della gerarchia.

## Checklist

- [ ] Il Visitor dichiara un metodo visit per ogni ConcreteElement della gerarchia
- [ ] Ogni ConcreteElement implementa accept(Visitor) chiamando il metodo visit appropriato
- [ ] L'ObjectStructure fornisce un modo per iterare sugli elementi e accettare Visitor
- [ ] Il double dispatch e implementato correttamente (element.accept(visitor) -> visitor.visitElement(this))
- [ ] La gerarchia degli elementi e stabile (non cambia frequentemente)
- [ ] Nuove operazioni possono essere aggiunte senza modificare gli elementi
- [ ] I Visitor non rompono l'incapsulamento degli elementi piu del necessario
- [ ] L'attraversamento della struttura e gestito dall'ObjectStructure, non dal Visitor

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | visitor separa un aspetto specifico del comportamento in una classe dedicata |
| [[composite|Composite]] | RELATED_TO | Visitor opera su strutture Composite per aggiungere operazioni |
| [Composite](../structural/composite.md) | si combina | Visitor viene spesso usato con Composite per attraversare e operare su strutture ad albero |
| [Iterator](iterator.md) | alternativa | Iterator attraversa senza operare, Visitor opera attraversando |
| [Interpreter](interpreter.md) | si combina | Visitor puo essere usato per implementare l'interpretazione di un AST creato con Interpreter |
| Double Dispatch | fondamento | Visitor si basa sul meccanismo di double dispatch |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Design Patterns (GoF) | 5.11 | 331-344 | Pattern description, structure, and consequences |
| Design Patterns (GoF) | 5.11 | 342-344 | Sample code: NodeVisitor, TypeCheckingVisitor, CodeGeneratingVisitor |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
