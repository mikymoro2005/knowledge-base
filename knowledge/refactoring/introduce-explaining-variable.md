---
dg-publish: true
graph-id: "introduce-explaining-variable"
category: "refactoring"
tags: [refactoring, refactoring]
created: 2026-06-29
---

# Introduce Explaining Variable

> **Categoria**: refactoring
> **Priorita**: MEDIUM
> **ID Grafo**: `refactoring-introduce-explaining-variable`

---

## Descrizione

Inserisce il risultato di un'espressione complessa in una variabile temporanea con un nome che ne spiega lo scopo. Quando un'espressione e difficile da leggere e non si puo o non si vuole ancora applicare Extract Method, una variabile ben nominata funge da commento inline, rendendo il codice auto-documentante.

## Quando usarlo

- Un'espressione condizionale e complessa e difficile da capire a colpo d'occhio.
- Un'espressione composta da piu operazioni annidate o concatenate.
- Non si puo (o non si vuole) applicare ancora Extract Method, ma serve chiarezza immediata.
- Il codice sta subendo un refactoring e l'estrazione in metodo e prevista per una fase successiva.
- In contesti dove la creazione di un nuovo metodo sarebbe eccessiva (es. espressioni usate una sola volta).

## Quando NON usarlo

- L'espressione e gia semplice e chiara (la variabile aggiungerebbe solo rumore).
- Si potrebbe applicare Extract Method: estrarre l'espressione in un metodo e generalmente preferibile perche:
  - Il metodo e riutilizzabile.
  - Il metodo e testabile.
  - Il metodo non inquina lo scope locale con variabili.
- L'espressione e utilizzata in piu punti: in quel caso e meglio Extract Method per evitare duplicazione.
- La variabile verrebbe usata una sola volta e non migliora significativamente la leggibilita.

## Vantaggi

- Migliora immediatamente la leggibilita delle espressioni complesse.
- Non richiede la creazione di un nuovo metodo (meno codice strutturale).
- Funge da documentazione inline senza bisogno di commenti.
- Prepara il terreno per futuri refactoring: se la variabile viene usata in piu punti, si puo poi applicare Extract Method.
- Aiuta nel debugging: si puo ispezionare il valore intermedio della variabile.

## Svantaggi

- Inquina lo scope del metodo con variabili temporanee.
- Non abilita il riuso come farebbe un metodo.
- Se l'espressione deve cambiare, la modifica va propagata a tutte le variabili esplicative (duplicazione).
- Non e testabile isolatamente a differenza di un metodo estratto.
- Puo creare confusione se la variabile ha lo stesso nome di un campo o di un'altra variabile nello scope.

## Regole

1. La variabile DEVE avere un nome che spiega il significato dell'espressione, non la sua implementazione.
2. La variabile DEVE essere dichiarata `final` per segnalare che non viene riassegnata.
3. Se l'espressione e usata in piu punti, preferire Extract Method invece di duplicare la variabile.
4. La variabile DEVE essere introdotta prima del punto in cui viene usata la prima volta.
5. Se dopo l'introduzione la variabile viene usata solo una volta, considerare se e ancora necessaria.

## Best Practices

- Usare nomi che descrivono il "cosa", non il "come" (es. `isEligibleForDiscount` non `customer.isPremium() && orderTotal > 100`).
- Preferire nomi boolean-style per espressioni condizionali (`isReady`, `hasPermission`, `isOverLimit`).
- Se l'espressione e molto lunga, considerare comunque Extract Method.
- In Java, dichiarare sempre `final` per le variabili esplicative.
- Usare Introduce Explaining Variable come passo intermedio verso Extract Method.

## Errori comuni

- Dare nomi poco descrittivi come `temp`, `value`, `result`.
- Introdurre troppe variabili esplicative, appesantendo il metodo.
- Non rimuovere la variabile quando si passa da Introduce Explaining Variable a Extract Method.
- Usare variabili esplicative per espressioni che appaiono in piu punti (duplicazione).
- Dichiarare variabili non-final se l'espressione non viene mai modificata.

## Esempi

### ✅ Buon esempio

```java
// PRIMA: condizione complessa difficile da leggere
public class LoanService {

    public boolean isEligible(Customer customer, double loanAmount) {
        return customer.getCreditScore() >= 700
                && customer.getAnnualIncome() / loanAmount > 0.3
                && !customer.hasHistoryOfDefaults()
                && customer.getEmploymentYears() >= 2;
    }
}

// DOPO: variabili esplicative rendono la condizione leggibile
public class LoanService {

    public boolean isEligible(Customer customer, double loanAmount) {
        final boolean hasGoodCredit = customer.getCreditScore() >= 700;
        final boolean isIncomeSufficient = customer.getAnnualIncome() / loanAmount > 0.3;
        final boolean hasCleanHistory = !customer.hasHistoryOfDefaults();
        final boolean isEmployedLongEnough = customer.getEmploymentYears() >= 2;

        return hasGoodCredit && isIncomeSufficient && hasCleanHistory && isEmployedLongEnough;
    }
}
```

Ogni componente della condizione e ora descritta da una variabile con nome esplicativo. Il codice e auto-documentante: il nome della variabile spiega perche quel controllo esiste. Inoltre, ogni variabile e dichiarata `final`, comunicando l'intento che non cambiera.

### ❌ Cattivo esempio

```java
// ERRATO: nome generico e variabile usata una sola volta
public class ShippingService {

    public double calculateShipping(Address address) {
        double temp = address.getState().equals("CA") || address.getState().equals("NY") ? 15.0 : 10.0;
        return temp * 1.1;
    }
}

// ANCORA ERRATO: troppe variabili microscopiche
public class ShippingService {

    public double calculateShipping(Address address) {
        final boolean isInState = address.getState().equals("CA") || address.getState().equals("NY");
        final double rate = isInState ? 15.0 : 10.0;
        final double surcharge = rate * 1.1;
        return surcharge;
    }
}
```

Nel primo esempio errato, la variabile `temp` non spiega nulla. Nel secondo, le variabili sono eccessive: l'espressione originale era gia abbastanza chiara senza bisogno di scomporla in tre variabili. In questi casi, meglio un singolo metodo `calculateBaseShippingRate(Address)` con Extract Method.

## Checklist

- [ ] L'espressione originale era difficile da leggere a colpo d'occhio.
- [ ] Il nome della variabile spiega il significato dell'espressione.
- [ ] La variabile e dichiarata `final`.
- [ ] La variabile riduce il carbo cognitivo del metodo.
- [ ] Non ci sono troppe variabili esplicative che appesantiscono il metodo.
- [ ] L'espressione non e usata in piu punti (altrimenti usare Extract Method).

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[extract-method|Extract Method]] | evoluzione | Dopo aver introdotto variabili esplicative, valutarne l'estrazione in metodo |
| [[replace-temp-with-query|Replace Temp with Query]] | alternativo | Se la variabile esplicativa puo diventare un metodo query riutilizzabile |
| [[decompose-conditional|Decompose Conditional]] | correlato | Applicare a condizionali complessi lo stesso pattern di scomposizione |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Refactoring (Fowler, 2nd ed.) | 6 | p.163 | Composing Methods -- Introduce Explaining Variable |
| Clean Code (Martin) | 17 | p.295 | G28: Encapsulate Conditionals |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
