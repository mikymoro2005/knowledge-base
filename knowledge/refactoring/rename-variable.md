---
dg-publish: true
graph-id: "rename-variable"
category: "refactoring"
tags: [refactoring, clean-code, refactoring-(fowler)]
created: 2026-06-29
---

# Rename Variable

> **Categoria**: refactoring
> **Priorità**: HIGH
> **ID Grafo**: `rename-variable`

---

## Descrizione

Refactoring che modifica il nome di una variabile (locale, parametro, campo, o costante) per rivelarne l'intento. Il nome deve rispondere alle domande "cosa rappresenta questa variabile?" e "perché esiste?" senza richiedere al lettore di decifrare abbreviazioni o commenti. I moderni IDE rendono questa operazione banale (refactoring assistito con aggiornamento di tutti i riferimenti). I nomi dovrebbero evolvere con la comprensione del dominio: non aver paura di rinominare quando si impara qualcosa di nuovo.

## Quando usarlo

- Quando leggete codice e dovete fermarvi per capire cosa rappresenta una variabile
- Quando una variabile ha un nome che descrive il tipo invece del ruolo (`String s` → `String customerName`)
- Quando una abbreviazione non è universalmente riconosciuta (`cust` → `customer`, `amt` → `totalAmount`)
- Quando la comprensione del dominio evolve e il nome attuale non riflette più il concetto
- Durante code review, quando un nome ambiguo causa confusione
- Quando una variabile è usata in un contesto più ampio di quello per cui era stata nominata inizialmente
- Prima di estrarre un metodo — la variabile rinominata può essere il candidato nome del metodo

## Quando NON usarlo

- Se il nome attuale è già auto-esplicativo e ampiamente accettato nel team
- In codice legacy non testato — la rinomina può nascondere bug se fatta con strumenti non affidabili
- Quando si lavora su codice di un'altra squadra con naming convention diverse senza previo accordo
- Se il refactoring è cosmetico e non migliora la comprensione effettiva del codice
- Quando il nome è definito da una specifica esterna (es. campo di un JSON, colonna di database) e rinominarlo creerebbe disallineamento

## Vantaggi

- Migliora immediatamente la leggibilità del codice — il codice si legge come prosa
- Elimina la necessità di commenti che spiegano cosa rappresenta la variabile
- Riduce il carico cognitivo durante la lettura e il debugging
- Previene bug causati da confusione su cosa contiene la variabile
- È il refactoring più economico (spesso un tasto, nessun cambiamento di logica)
- Crea una base migliore per refactoring più complessi (Extract Method, Extract Class)

## Svantaggi

- Può generare conflitti in contesti multi-branch se non comunicato
- IDE diversi gestiscono la rinomina in modo diverso — uno strumento che fallisce può lasciare riferimenti orfani
- In linguaggi dinamici (Python, JavaScript), la rinomina non è sempre affidabile
- Può essere percepito come "lavoro cosmetico" da team che non ne comprendono il valore

## Regole

1. Il nome deve rivelare l'intento — rispondere a cosa rappresenta, non come è implementato
2. La lunghezza del nome deve essere proporzionale allo scope: scope grande → nome descrittivo, scope piccolo → nome breve OK
3. Evitare disinformazione: non chiamare `accountList` una variabile che è un array (usa `accounts`)
4. Usare nomi pronunciabili (`generationTimestamp` invece di `gen_ts`)
5. Usare nomi ricercabili: `7` o `e` sono difficili da cercare, `MAX_ATTEMPTS` è facile

## Best Practices

- Rinominare subito: ogni volta che capite meglio il dominio, aggiornate i nomi
- Usare nomi di variabile abbastanza lunghi da essere descrittivi, ma non più lunghi del necessario
- Preferire nomi che usano il vocabolario del dominio (Ubiquitous Language di DDD)
- Per i booleani, usare predicati: `isReady`, `hasErrors`, `canProcess`
- Per le costanti, usare UPPER_SNAKE_CASE e nomi che spiegano il significato, non il valore
- Coordinare le rinomine con il team — usare PR dedicate se l'impatto è ampio

## Errori comuni

- Usare abbreviazioni criptiche: `int cc; int r;` (contatore? codice?) — scrivere `int customerCount`
- Usare nomi che disinformano: `String name` dove `name` è in realtà il nome utente, non il nome completo
- Usare variazioni minori: `CustomerData customerDataObj` — `CustomerData customerData` o `CustomerData customer`
- Non rinominare per "paura di rompere le cose" — i moderni IDE gestiscono la rinomina in modo sicuro
- Usare tipi nel nome (Hungarian notation) in linguaggi tipizzati: in Java, `String strName` è ridondante

## Esempi

### ✅ Buon esempio

```java
// PRIMA — nomi criptici
public List<int[]> getP(String d) {
    List<int[]> r = new ArrayList<>();
    DateFormat df = new SimpleDateFormat(d);
    for (int i = 0; i < 12; i++) {
        Calendar c = Calendar.getInstance();
        c.set(Calendar.MONTH, i);
        r.add(new int[]{i + 1, c.getActualMaximum(Calendar.DAY_OF_MONTH)});
    }
    return r;
}

// DOPO — nomi che rivelano l'intento
public List<int[]> getMonthlyDayRanges(String dateFormatPattern) {
    List<int[]> monthlyDayRanges = new ArrayList<>();
    DateFormat formatter = new SimpleDateFormat(dateFormatPattern);
    for (int month = 0; month < 12; month++) {
        Calendar calendar = Calendar.getInstance();
        calendar.set(Calendar.MONTH, month);
        int[] monthDayRange = new int[]{
            month + 1,
            calendar.getActualMaximum(Calendar.DAY_OF_MONTH)
        };
        monthlyDayRanges.add(monthDayRange);
    }
    return monthlyDayRanges;
}
```

Spiegazione: La versione originale usa nomi di una lettera (`d`, `i`, `r`, `c`) che obbligano il lettore a decifrarli mentalmente. La versione rinominata si legge quasi come linguaggio naturale — ogni nome racconta cosa rappresenta.

### ❌ Cattivo esempio

```java
// Nomi disinformanti e incoerenti
public class OrderService {
    private List<String> data; // "data" è troppo generico
    private HashMap<String, Double> m; // "m" non dice nulla

    public void proc(ArrayList<Item> il) { // "il" = itemList? abbreviazione opaca
        double a = 0.0; // "a" non rivela che è un totale
        for (Item i : il) {
            double p = i.getPrice(); // "p" = price? ok ma fragile
            a += p;
        }
        System.out.println(a);
    }
}
```

Spiegazione: `data` è eccessivamente generico, `m` e `a` non dicono nulla. `il` è una abbreviazione non standard. Il lettore deve decifrare ogni variabile prima di capire la logica. Il costo cognitivo cumulativo di questi nomi è alto.

## Checklist

- [ ] Ogni nome di variabile rivela l'intento senza richiedere di leggere il codice circostante?
- [ ] I nomi sono pronunciabili e ricercabili?
- [ ] I nomi non contengono abbreviazioni non standard?
- [ ] I nomi non disinformano (es. non chiamare una lista "array", non chiamare un intero "string")?
- [ ] I booleani usano forme predicative (`is`, `has`, `can`, `should`)?
- [ ] Le costanti usano UPPER_SNAKE_CASE con nomi descrittivi?
- [ ] Il nome è proporzionato allo scope della variabile?
- [ ] Il nome riflette il linguaggio del dominio?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[extract-method|Extract Method]] | complementare | I nomi dei metodi seguono le stesse regole — un buon nome per un metodo è come un buon nome per una variabile |
| [[code-smells|Code Smells]] | correlato | G15: Selector Arguments, G21: Obscured Intent, G24: Follow Standard Conventions |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | 2 (Meaningful Names) | p. 17-33 | Tutto il capitolo: nomi che rivelano intento, pronuncia, evitare disinformazione |
| Clean Code | 17 (Smells and Heuristics) | p. 285-296 | G21-G31: naming heuristics |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
