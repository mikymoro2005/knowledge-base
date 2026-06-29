---
dg-publish: true
graph-id: "replace-conditional-with-polymorphism"
category: "refactoring"
tags: [refactoring, refactoring]
created: 2026-06-29
---

# Replace Conditional With Polymorphism

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `refactoring-replace-conditional-with-polymorphism`

---

## Descrizione

Sostituisce un condizionale (switch/if-else) che seleziona comportamenti diversi in base a un tipo/codice con classi polimorfiche. Ogni ramo del condizionale diventa un override in una sottoclasse, eliminando la necessità di costrutti condizionali espliciti. È il refactoring fondamentale per applicare il polimorfismo al posto dei type-check espliciti.

## Quando usarlo

- Quando un metodo contiene uno switch o if-else che varia in base a un campo tipo (type code)
- Quando si aggiungono frequentemente nuovi tipi e si dimentica di aggiornare tutti i condizionali
- Quando lo stesso type code viene usato in più metodi, duplicando la logica di dispatch
- Quando si vuole applicare il principio Open/Closed: le nuove varianti non modificano il codice esistente

## Quando NON usarlo

- Quando il condizionale ha solo 1-2 rami semplici e non destinati a crescere
- Quando i diversi rami condividono molta logica che sarebbe duplicata nelle sottoclassi
- Quando il type code è effettivamente un valore semplice (es. enum) senza comportamento associato
- In codebase dove il polimorfismo introduce complessità sproporzionata (eccesso di classi)

## Vantaggi

- Elimina duplicazione dei condizionali distribuiti su più metodi
- Aggiungere un nuovo tipo significa solo creare una nuova sottoclasse (Open/Closed)
- Ogni comportamento è isolato nella propria classe, facilitando testing e manutenzione
- Rende esplicita la gerarchia di tipi nel sistema

## Svantaggi

- Aumenta il numero di classi nel sistema
- Richiede una gerarchia di ereditarietà o Strategy esistente o da creare
- Può rendere il flusso meno immediato (il dispatch è implicito)
- Se i rami sono pochi e semplici, l'indirezione polimorfica è eccessiva

## Regole

1. Se non esiste già una gerarchia, crearla con Replace Type Code with Subclasses o Replace Type Code with State/Strategy prima di procedere
2. Ogni sovrascrittura in sottoclasse deve coprire esattamente un ramo del condizionale originale
3. Il metodo nella superclasse deve diventare astratto dopo aver rimosso tutti i rami
4. Identificare prima il metodo che contiene i condizionali che variano per tipo

## Best Practices

- Iniziare dal metodo che ha il maggior numero di condizionali sul type code
- Assicurarsi che le sottoclassi siano complete: ogni tipo esistente ha una sottoclasse
- Lasciare i condizionali semplici (es. toString()) fuori dal polimorfismo se hanno senso nella superclasse
- Testare ogni sottoclasse individualmente

## Errori comuni

- Creare la gerarchia di ereditarietà e poi lasciare rami morti nel condizionale originale
- Non rendere astratto il metodo nella superclasse, permettendo di dimenticare implementazioni
- Applicare il polimorfismo quando i rami condividono troppa logica, portando a duplicazione
- Creare una gerarchia parallela ogni volta che i tipi cambiano, senza usare State/Strategy

## Esempi

### ✅ Buon esempio

```java
// Superclasse astratta
public abstract class Employee {
    public abstract boolean isPayDay();
    public abstract Money calculatePay();
    public abstract void deliverPay(Money pay);
}

// Sottoclasse per ingegnere
public class Engineer extends Employee {
    public boolean isPayDay() {
        // logica specifica per engineer
        return Calendar.getInstance().get(Calendar.DAY_OF_WEEK) == Calendar.FRIDAY;
    }

    public Money calculatePay() {
        return new Money(4000_00);
    }

    public void deliverPay(Money pay) {
        System.out.println("Depositing " + pay + " for engineer");
    }
}

// Sottoclasse per manager
public class Manager extends Employee {
    public boolean isPayDay() {
        return Calendar.getInstance().get(Calendar.DAY_OF_MONTH) == 1;
    }

    public Money calculatePay() {
        return new Money(8000_00);
    }

    public void deliverPay(Money pay) {
        System.out.println("Mailing check of " + pay + " for manager");
    }
}
```

Spiegazione: Ogni tipo di dipendente è una sottoclasse con la propria implementazione. Aggiungere un nuovo tipo (es. `Intern`) significa creare una nuova sottoclasse senza modificare il codice esistente.

### ❌ Cattivo esempio

```java
public class Employee {
    private int type; // 0 = engineer, 1 = manager, 2 = salesman
    private Money salary;

    public boolean isPayDay() {
        switch (type) {
            case 0: return Calendar.getInstance().get(Calendar.DAY_OF_WEEK) == Calendar.FRIDAY;
            case 1: return Calendar.getInstance().get(Calendar.DAY_OF_MONTH) == 1;
            case 2: return Calendar.getInstance().get(Calendar.DAY_OF_WEEK) == Calendar.MONDAY;
            default: throw new IllegalArgumentException("Unknown type: " + type);
        }
    }

    public Money calculatePay() {
        switch (type) {
            case 0: return salary;
            case 1: return salary.plus(new Money(2000_00));
            case 2: return salary.plus(salary.times(0.1));
            default: throw new IllegalArgumentException("Unknown type: " + type);
        }
    }

    public void deliverPay(Money pay) {
        switch (type) {
            case 0: System.out.println("Depositing " + pay); break;
            case 1: System.out.println("Mailing check of " + pay); break;
            case 2: System.out.println("Handing cash of " + pay); break;
            default: throw new IllegalArgumentException("Unknown type: " + type);
        }
    }
}
```

Spiegazione: Tre metodi diversi duplicano lo stesso switch sul type code. Aggiungere un tipo richiede modifiche in tutti e tre i metodi. Il rischio di dimenticare un ramo è alto.

## Checklist

- [ ] Identificato il type code e i metodi che lo usano nei condizionali
- [ ] Creata gerarchia (Subclasses o State/Strategy) se non esisteva
- [ ] Per ogni ramo del condizionale: creata sottoclasse con override del metodo
- [ ] Rimosso il condizionale originale dalla superclasse
- [ ] Metodo nella superclasse reso astratto
- [ ] Test verificano che ogni sottoclasse si comporti come il ramo originale
- [ ] Nessun metodo nella superclasse contiene ancora condizionali sul type code
- [ ] Type code originale rimosso se non più necessario

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[replace-type-code-with-subclasses|Replace Type Code with Subclasses]] | prerequisite | Crea la gerarchia necessaria per il polimorfismo |
| [[replace-type-code-with-state-strategy|Replace Type Code with State/Strategy]] | alternative | Alternativa quando l'oggetto può cambiare tipo |
| [[extract-hierarchy|Extract Hierarchy]] | related | Crea una gerarchia da una classe con troppi condizionali |
| [[form-template-method|Form Template Method]] | complements | Combina polimorfismo con algoritmo scheletro nella superclasse |
| [Replace Conditional with Polymorphism (Martin Fowler)](https://refactoring.com/catalog/replaceConditionalWithPolymorphism.html) | reference | Voce ufficiale nel catalogo di Fowler |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler, 2nd ed.) | 9 | -- | Replace Conditional with Polymorphism |
| Refactoring (Fowler, 1st ed.) | 9 | -- | Replace Conditional with Polymorphism |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
