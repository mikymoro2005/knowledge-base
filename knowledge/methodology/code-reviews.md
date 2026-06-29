# Code Reviews

> **Categoria**: methodology
> **Priorita**: HIGH
> **ID Grafo**: `code-reviews`

---

## Descrizione

Le Code Reviews sono la revisione del codice da parte di pari (peer review) per identificare difetti, migliorare la qualita e condividere conoscenza. Le ispezioni formali (metodo Fagan) possono trovare fino al 60% dei difetti, contro il ~30% del testing. Le modalita includono: ispezioni formali, walkthrough informali, e pair programming. L'uso di checklist specifiche (difetti comuni, design, naming, formattazione) aumenta l'efficacia. "Le review complementano il testing, non lo sostituiscono."

## Quando usarlo

- Prima di ogni merge in branch principale
- Per codice critico (sicurezza, performance, core business logic)
- Quando un nuovo membro del team contribuisce per la prima volta
- Per cambiamenti architetturali significativi
- Come parte della definizione di "done" per ogni story/task
- Per codebase condivise con piu team

## Quando NON usarlo

- Come sostituto del testing (review e testing trovano difetti diversi)
- Quando la pressione del tempo e estrema (ma valutare il rischio)
- Per codice generato automaticamente (valutare caso per caso)
- Come strumento di valutazione delle performance individuali
- Quando il team e troppo piccolo per una review imparziale
- Per modifiche banali (formattazione, rename) -- valutare usare tool automatici

## Vantaggi

- Alta efficacia: le ispezioni formali trovano il 60% dei difetti, piu del testing
- Costo ridotto: trovare difetti in review costa meno che in test o produzione
- Condivisione conoscenza: il team impara il codice e le buone pratiche
- Standardizzazione: promuove coding standard consistenti
- Miglioramento continuo: le review identificano pattern di errore ricorrenti
- Sicurezza: riduce i bug legati alla sicurezza che i test potrebbero non catturare

## Svantaggi

- Costo in tempo: review approfondite richiedono tempo del team
- Rischio di conflitti: review male gestite possono creare tensioni
- Fatica da review: troppe review o review troppo lunghe riducono l'attenzione
- Bias: tendenza a non criticare il codice dei colleghi (o viceversa)
- Richiede skill specifiche: non tutti sono bravi a fare review
- Puo diventare un collo di bottiglia nel processo di sviluppo

## Regole

1. Le review sono tecniche, non personali -- criticare il codice, non la persona.
2. Limitare la dimensione della review: < 400 righe per sessione, < 60 minuti per massima efficacia.
3. Usare checklist specifiche per tipo di review (design, sicurezza, performance).
4. Preparare il codice prima della review: l'autore deve verificarlo autonomamente.
5. Seguire i ruoli nelle ispezioni formali: moderatore, autore, revisori, lettore.

## Best Practices

- Iniziare la review con una panoramica del contesto (cosa fa il cambiamento e perche)
- Leggere il codice dal punto di vista del manutentore, non dell'autore
- Separare le review di design dalle review di implementazione
- Usare tool di review (GitHub PR, Gerrit, Crucible) per tracciare commenti e risoluzioni
- Mantenere un ritmo sostenibile: massimo 2 ore di review al giorno
- Documentare le review e le decisioni prese
- Includere nella checklist: naming, design pattern, error handling, test coverage

## Errori comuni

- Review troppo grandi: oltre 400 righe l'efficacia cala drasticamente
- Micro-review su formattazione (usare strumenti automatici come linter)
- Non preparare la review: iniziare senza contesto porta a superficialita
- Fare review solo per "procedura" senza impegno reale
- Ignorare i commenti della review senza discussione
- Non fare follow-up per verificare che i problemi siano risolti
- Mescolare review di refactoring con review di nuova funzionalita

## Esempi

### Buon esempio

```java
// Codice da revieware
public class EmailValidator {
    private static final Pattern EMAIL_PATTERN =
        Pattern.compile("^[\\w.-]+@[\\w.-]+\\.\\w{2,}$");

    public boolean isValid(String email) {
        return email != null && EMAIL_PATTERN.matcher(email).matches();
    }
}
```

Commenti della review:
- "Buon uso di Pattern.compile per caching dell'espressione regolare."
- "Potremmo aggiungere un test per email null e stringa vuota? Sembrerebbero casi limite importanti."
- "Il pattern copre tutti i casi d'uso del business?"

### Cattivo esempio

```java
// Codice da revieware
public class Validator {
    public boolean check(String e) {
        if (e == null || e.isEmpty()) return false;
        return e.contains("@") && e.contains(".") && !e.endsWith(".");
    }
}
```

Commenti inefficaci della review:
- "Rinominare 'e' in 'email'." (singolo micro-commento)
- "Ok per me." (nessuna analisi reale)
- La review ignora: assenza di pattern compilato, validazione insufficiente, nome classe generico, nessun test.

## Checklist

- [ ] La review e limitata a < 400 righe di modifica
- [ ] La review dura meno di 60 minuti
- [ ] L'autore ha preparato il codice (riletto, testato, lintato) prima della review
- [ ] Il contesto del cambiamento e chiaro ai revisori
- [ ] La checklist appropriata e stata usata (design, sicurezza, performance)
- [ ] I commenti sono tecnici e specifici, non personali
- [ ] Ogni commento e stato discusso e risolto o accettato
- [ ] I test sono stati revisionati insieme al codice
- [ ] Il follow-up e stato programmato per le modifiche concordate

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Software Construction](software-construction.md) | padre | La costruzione come contesto delle review |
| [Code Complete 2](code-complete.md) | padre | Capitolo 21 sulle ispezioni |
| [Defensive Programming](defensive-programming.md) | complementare | Le review trovano errori difensivi |
| [Software Quality](software-quality.md) | complementare | Le review migliorano la qualita |
| [Design in Construction](design-in-construction.md) | complementare | Validazione del design attraverso review |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Code Complete 2 | 21 (Collaborative Construction) | 507-544 | Pratiche di costruzione collaborativa: review, pair programming |
| Code Complete 2 | 22 (Developer Testing) | 545-588 | Test degli sviluppatori -- complementare alle review |
| Code Complete 2 | 24 (Debugging) | 615-654 | Debugging strutturato |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
