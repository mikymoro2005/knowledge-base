---
---

# Closure of Operations

> **Categoria**: principle
> **Priorita**: HIGH
> **ID Grafo**: `principle/closure-of-operations`

---

## Descrizione

Principio di design per cui un'operazione e' definita come "chiusa" quando il suo tipo di ritorno corrisponde al tipo (o ai tipi) degli argomenti. L'operazione e' chiusa rispetto all'insieme su cui opera. Questo consente di incatenare le operazioni in modo fluido e prevedibile, semplificando il ragionamento sul comportamento. Funziona particolarmente bene con i Value Object, dove l'immutabilita' permette di restituire sempre nuove istanze dello stesso tipo. L'esempio classico e' `money1.add(money2)` che restituisce `Money`, o `paint.mixedWith(anotherPaint)` che restituisce `Paint`.

## Quando usarlo

- Quando si implementano Value Object con operazioni aritmetiche o di trasformazione
- Per operazioni di composizione su oggetti di dominio (mix, merge, combine)
- In domini dove le operazioni binarie tra oggetti dello stesso tipo sono comuni
- Per creare API fluide che permettono il chaining delle operazioni
- Quando si definisce un "insieme chiuso" di valori che condividono operazioni comuni

## Quando NON usarlo

- In operazioni che modificano lo stato (Entity) dove il tipo di ritorno puo' essere void
- Quando il tipo di ritorno e' semanticamente diverso dal tipo degli argomenti
- In operazioni che coinvolgono tipi eterogenei dove la chiusura non ha senso concettuale
- Quando il chaining forzato compromette la leggibilita' o l'intenzione del codice
- In contesti dove il tipo di ritorno deve essere un'interfaccia o un tipo piu' astratto

## Vantaggi

- Permette il chaining naturale delle operazioni (es. money.add(tax).subtract(discount))
- Semplifica il ragionamento: un'operazione su T restituisce T
- Migliora la leggibilita' e la fluenza del codice
- Riduce la necessita' di variabili temporanee
- Facilita la composizione funzionale e il pattern Builder

## Svantaggi

- Non tutte le operazioni di dominio sono naturalmente chiuse
- Puo' portare a codice forzato se applicato dove non appropriato
- Richiede Value Object immutabili per funzionare correttamente
- L'incatenamento eccessivo puo' ridurre la leggibilita' se le operazioni sono complesse

## Regole

1. Il tipo di ritorno deve essere lo stesso tipo del parametro principale (self-type o generico)
2. L'operazione non deve modificare l'oggetto corrente (immutabilita')
3. L'operazione deve essere semanticamente significativa nel dominio
4. La chiusura deve essere riflessiva: l'operazione ha senso per qualsiasi coppia dello stesso tipo

## Best Practices

- Combinare Closure of Operations con Side-Effect-Free Function per massima sicurezza
- Usare il chaining solo quando migliora la leggibilita', non per estetica
- Preferire nomi di metodo che esprimono l'operazione binaria (add, multiply, mixWith, merge)
- Documentare la proprieta' di chiusura nelle specifiche dell'operazione
- Verificare che la chiusura sia concettualmente corretta nel dominio, non solo tecnicamente

## Errori comuni

- Applicare closure a Entity (dove la mutabilita' e' intrinseca) invece che a Value Object
- Forzare la chiusura su operazioni che non sono naturalmente binarie
- Ignorare le proprieta' algebriche (commutativita', associativita') quando rilevanti
- Creare metodi chiusi che lanciano eccezioni per combinazioni non valide (chiusura parziale)

## Esempi

### Buon esempio

```java
// Value Object immutabile con operazioni chiuse
public final class Paint {
    private final PigmentColor color;
    private final double volumeInLiters;

    public Paint(PigmentColor color, double volumeInLiters) {
        this.color = color;
        this.volumeInLiters = volumeInLiters;
    }

    // Operazione chiusa: Paint.mixedWith(Paint) restituisce Paint
    // Chiusura sull'insieme Paint
    public Paint mixedWith(Paint other) {
        double totalVolume = this.volumeInLiters + other.volumeInLiters;
        PigmentColor mixedColor = this.color.mixWith(other.color);
        return new Paint(mixedColor, totalVolume);
    }

    // Overload: Paint.mixedWith(PigmentColor) restituisce Paint
    public Paint mixedWith(PigmentColor newColor) {
        return new Paint(this.color.mixWith(newColor), this.volumeInLiters);
    }

    // Chaining naturale grazie alla closure
    public Paint diluted(double factor) {
        return new Paint(this.color, this.volumeInLiters * factor);
    }
}

// Chaining fluido e prevedibile
Paint base = new Paint(new PigmentColor(255, 0, 0), 1.0); // rosso, 1L
Paint result = base
    .mixedWith(new Paint(new PigmentColor(0, 0, 255), 0.5)) // mix con blu, 0.5L
    .diluted(0.8);                                           // diluisci

// risultato: viola chiaro, 1.2L -- sempre Paint
```

Spiegazione: `Paint.mixedWith(Paint)` e' un'operazione chiusa sull'insieme `Paint`: prende un Paint e restituisce un Paint. Questo permette di incatenare le operazioni in modo prevedibile. Il risultato di ogni operazione e' sempre dello stesso tipo, semplificando il ragionamento e permettendo la composizione.

### Cattivo esempio

```java
// Operazione non chiusa: il tipo di ritorno e' diverso dal tipo degli argomenti
public class Paint {
    private PigmentColor color;
    private double volumeInLiters;

    // Restituisce PigmentColor, non Paint -- rompe la chiusura
    public PigmentColor getMixedColor(Paint other) {
        return this.color.mixWith(other.color);
    }

    // Restituisce double, non Paint -- rompe la chiusura
    public double getTotalVolume(Paint other) {
        return this.volumeInLiters + other.volumeInLiters;
    }

    // Operazione che modifica this invece di restituire un nuovo Paint
    public void mix(Paint other) {
        this.color = this.color.mixWith(other.color);
        this.volumeInLiters += other.volumeInLiters;
    }
}

// Impossibile incatenare: ogni operazione cambia il tipo di ritorno
Paint blue = new Paint(new PigmentColor(0, 0, 255), 1.0);
Paint red = new Paint(new PigmentColor(255, 0, 0), 0.5);

PigmentColor mixedColor = blue.getMixedColor(red); // PigmentColor, non Paint
double totalVolume = blue.getTotalVolume(red);       // double, non Paint
// Per ottenere un nuovo Paint devo ricostruirlo manualmente
Paint mixed = new Paint(mixedColor, totalVolume);
```

Spiegazione: `getMixedColor()` restituisce `PigmentColor` e `getTotalVolume()` restituisce `double`, rompendo la chiusura sull'insieme `Paint`. Per ottenere un nuovo Paint combinato, il chiamante deve ricostruirlo manualmente. Il chaining e' impossibile e il codice e' meno espressivo.

## Checklist

- [ ] Le operazioni su Value Object restituiscono lo stesso tipo degli argomenti
- [ ] Il chaining delle operazioni e' possibile e semanticamente corretto
- [ ] Le operazioni non modificano l'oggetto corrente (immutabilita')
- [ ] La chiusura e' concettualmente corretta nel dominio
- [ ] Esiste la possibilita' di esprimere operazioni in forma fluida
- [ ] Le eccezioni per operazioni non valide sono gestite come casi di bordo

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[side-effect-free-function|Side-Effect-Free Function]] | prerequisite | La closure richiede funzioni pure per essere sicura e prevedibile |
| [[standalone-classes|Standalone Classes]] | complementare | Le classi standalone espongono naturalmente operazioni chiuse |
| [[intention-revealing-interface|Intention-Revealing Interface]] | correlato | I nomi delle operazioni chiuse devono rivelare la relazione tra input e output |
| [[conceptual-contours|Conceptual Contours]] | correlato | I contorni naturali del dominio determinano quali operazioni sono chiuse |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans, 2003) | 10 | 263-265 | Sezione "Closure of Operations" - principio del Supple Design |
| Domain-Driven Design (Evans, 2003) | 10 | 264 | Esempio di Paint con operazione mixedWith chiusa sull'insieme Paint |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
