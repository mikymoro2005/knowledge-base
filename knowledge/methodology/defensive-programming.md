# Defensive Programming

> **Categoria**: principle
> **Priorita**: CRITICAL
> **ID Grafo**: `defensive-programming`

---

## Descrizione

Il Defensive Programming e l'insieme di pratiche che proteggono il codice da input errati, errori di altri componenti e dai propri bug. Si basa sul principio che "non ci si puo fidare" dei dati esterni, dello stato del sistema o delle chiamate ad altri moduli. Le tecniche includono: asserzioni, gestione strutturata degli errori, validazione degli input, barricate (compartimenti stagni) e degradazione graduale. L'obiettivo e "garbage in, nothing out" o "error message out" (non "garbage in, garbage out"). Come la guida difensiva: assumere che gli altri guidatori faranno errori e prepararsi.

## Quando usarlo

- Per ogni input esterno: utente, file, rete, API, database
- Per codice che altri team o sviluppatori modificheranno in futuro
- Per sistemi critici dove un errore puo causare danni (finanziari, sicurezza, sicurezza fisica)
- Per API pubbliche e librerie riutilizzabili
- Quando si lavora con dati provenienti da fonti non controllate
- In codebase di grandi dimensioni dove e difficile tracciare tutte le chiamate

## Quando NON usarlo

- Quando la protezione rende il codice illeggibile e i dati sono completamente fidati (raro)
- In contesti dove le performance sono estremamente critiche e il costo della validazione e troppo alto
- Quando si puo garantire che l'input e gia stato validato da un livello superiore
- Per codice strettamente interno con contratti garantiti dal compilatore (es. tipi forti)
- Come sostituto di test adeguati (il defensive programming non elimina il testing)

## Vantaggi

- Robustezza: il codice sopravvive a condizioni impreviste
- Debugging facilitato: gli errori vengono catturati presto e con messaggi chiari
- Sicurezza: previene exploit basati su input malformati
- Chiarezza del contratto: le asserzioni documentano le precondizioni e le invarianti
- Manutenibilita: il codice protegge se stesso da modifiche accidentali

## Svantaggi

- Codice piu verboso: la validazione aggiunge linee di codice
- Performance overhead: ogni controllo ha un costo (minimo nella maggior parte dei casi)
- Falso senso di sicurezza: non sostituisce i test o l'analisi formale
- Rischio di duplicazione: la validazione puo essere ripetuta in piu livelli
- Puo mascherare bug invece di rivelarli se usato male (es. catturare eccezioni senza loggarle)

## Regole

1. Validare sempre gli input esterni: utente, file, rete, API, database -- non fidarsi mai.
2. Usare le asserzioni per documentare e verificare precondizioni, postcondizioni e invarianti.
3. Gestire gli errori in modo strutturato: non catturare eccezioni senza gestirle o registrarle.
4. Applicare il principio delle barricate: isolare i moduli vulnerabili dietro interfacce validate.
5. Degradare gradualmente: in caso di errore, il sistema deve continuare a funzionare con capacita ridotta, non crashare.

## Best Practices

- Usare `assert` in Java per verificare condizioni che dovrebbero sempre essere vere
- Preferire eccezioni checked per condizioni recuperabili, unchecked per errori di programmazione
- Restituire oggetti `Optional` invece di `null` per indicare assenza di valore
- Validare gli input nei metodi pubblici, usare asserzioni in quelli privati
- Non catturare eccezioni generiche (`Exception`) senza motivo specifico
- Loggare sempre l'errore prima di rigettarlo o gestirlo (con contesto sufficiente)
- Usare oggetti Value Object per incapsulare la validazione dei dati

## Errori comuni

- Catturare eccezioni e non fare nulla (catch and swallow)
- Restituire `null` invece di un valore significativo o un'eccezione
- Validare solo nei livelli alti e fidarsi ciecamente nei livelli bassi
- Usare eccezioni per controllo di flusso (es. try/catch per condizioni prevedibili)
- Asserzioni disabilitate in produzione (le asserzioni in Java sono disabilitate di default)
- Ignorare i warning del compilatore che potrebbero indicare problemi

## Esempi

### Buon esempio

```java
/**
 * Rappresenta un indirizzo email valido.
 * Incapsula la validazione e garantisce che l'oggetto sia sempre valido.
 */
public class Email {
    private final String indirizzo;

    public Email(String indirizzo) {
        if (indirizzo == null || indirizzo.isBlank()) {
            throw new IllegalArgumentException("L'email non puo essere nulla o vuota");
        }
        if (!indirizzo.matches("^[\\w.-]+@[\\w.-]+\\.\\w{2,}$")) {
            throw new IllegalArgumentException("Formato email non valido: " + indirizzo);
        }
        this.indirizzo = indirizzo;
    }

    public String indirizzo() {
        return indirizzo;
    }

    @Override
    public boolean equals(Object o) {
        return o instanceof Email that && this.indirizzo.equalsIgnoreCase(that.indirizzo);
    }

    @Override
    public int hashCode() {
        return indirizzo.toLowerCase().hashCode();
    }
}

// Uso
public void registraUtente(Email email, String nome) {
    // email e gia valida -- garantito dal costruttore
    utenteRepository.salva(new Utente(email, nome));
}
```

La validazione e incapsulata nel costruttore, l'oggetto e sempre valido dopo la costruzione, e il contratto e chiaro tramite eccezioni.

### Cattivo esempio

```java
public void elabora(String input) {
    try {
        // Nessuna validazione -- fiducia cieca nell'input
        int valore = Integer.parseInt(input);
        int risultato = 100 / valore;
        System.out.println("Risultato: " + risultato);
    } catch (Exception e) {
        // Ingoia l'eccezione -- nessun log, nessuna informazione
    }
}
```

Nessuna validazione dell'input, eccezione generica catturata senza log, divisione per zero non gestita separatamente, errore silenzioso.

## Checklist

- [ ] Tutti gli input esterni sono validati (utente, file, rete, DB)
- [ ] I metodi pubblici validano i parametri, i metodi privati usano asserzioni
- [ ] Le eccezioni sono catturate e gestite specificamente, non genericamente
- [ ] Non ci sono blocchi catch vuoti o che loggano solo senza gestire
- [ ] Le asserzioni documentano precondizioni, postcondizioni e invarianti
- [ ] `Optional` e usato al posto di `null` dove appropriato
- [ ] I value object incapsulano la validazione dei dati
- [ ] Il log include contesto sufficiente per il debugging

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Software Construction](software-construction.md) | padre | Contesto della costruzione |
| [Code Complete 2](code-complete.md) | padre | Capitolo 8 sul defensive programming |
| [Design in Construction](design-in-construction.md) | complementare | Design che facilita la protezione del codice |
| [Code Reviews](code-reviews.md) | complementare | Le review individuano vulnerabilita difensive |
| [Software Quality](software-quality.md) | complementare | Qualita e robustezza del software |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Code Complete 2 | 8 (Defensive Programming) | 195-228 | Tecniche di programmazione difensiva |
| Code Complete 2 | 9 (The Pseudocode Programming Process) | 229-248 | Processo PPP per ridurre errori |
| Code Complete 2 | 10 (General Issues in Using Variables) | 249-284 | Uso difensivo delle variabili |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
