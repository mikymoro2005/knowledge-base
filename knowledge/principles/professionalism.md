---
dg-publish: true
graph-id: "professionalism"
category: "principle"
tags: [principle, clean-code]
created: 2026-06-29
---

# Professionalism

> **Categoria**: principle
> **Priorità**: CRITICAL
> **ID Grafo**: `professionalism`

---

## Descrizione

I programmatori sono responsabili della difesa della qualità del codice. L'unico modo per andare veloci è mantenere il codice pulito. Scrivere codice scadente per rispettare una scadenza è una falsa economia — non accelera ma rallenta, perché il codice sporco crea debito tecnico che riduce la velocità futura. Il professionalismo significa assumersi la responsabilità della qualità del proprio lavoro e comunicare con trasparenza quando le scadenze sono irrealistiche.

## Quando usarlo

- In ogni decisione tecnica, dalla scrittura del codice alla pianificazione
- Quando si negoziano scadenze e tempistiche con stakeholder non tecnici
- Durante le code review: difendere la qualità con argomentazioni oggettive
- Nel refactoring: riconoscere quando il debito tecnico sta rallentando il team
- Nella gestione del debito tecnico: dare priorità alla pulizia del codice

## Quando NON usarlo

- In ambienti dove il codice viene deliberatamente scartato (prototipi monouso, hackathon)
- In situazioni di emergenza (bug in produzione con perdita di dati) dove una soluzione temporanea è accettabile — con l'impegno di ripulire subito dopo
- Non va usato come scusa per il perfezionismo o per non consegnare mai

## Vantaggi

- Velocità sostenibile: il codice pulito è più veloce da modificare nel lungo periodo
- Riduzione del debito tecnico: ogni commit responsabile riduce il costo futuro
- Reputazione professionale: essere conosciuti come qualcuno che scrive codice di qualità
- Riduzione dello stress: codice pulito è più prevedibile e meno soggetto a bug
- Rispetto del team: codice di qualità mostra rispetto per i colleghi che lo leggeranno
- Minor costo totale di ownership (TCO) del software

## Svantaggi

- Richiede di dire "no" o di negoziare quando le aspettative sono irrealistiche
- Può creare tensione con product manager focalizzati solo sulle feature
- Rischio di essere percepito come "lento" nel breve periodo
- Difficile da misurare e dimostrare il valore del codice pulito a stakeholder non tecnici
- Richiede coraggio per difendere la qualità in contesti aziendali aggressivi

## Regole

1. Mai scrivere codice scadente per rispettare una scadenza — rallenterai comunque
2. La qualità del codice è una responsabilità professionale, non un'opzione
3. Comunicare tempestivamente quando una scadenza è irrealistica senza sacrificare la qualità
4. Il codice che scrivi oggi sarà letto e mantenuto da qualcun altro (forse te stesso tra 6 mesi)
5. Non esiste "non ho tempo per fare le cose per bene": il refactoring è parte del lavoro
6. Ogni modulo, classe e funzione dovrebbe essere scritto come se fosse pubblico e documentato

## Best Practices

- Imparare a dire "no" a scadenze che richiederebbero di sacrificare la qualità
- Mostrare dati oggettivi: "questo bug è costato X ore; una migliore qualità lo avrebbe prevenuto"
- Dedicare il 20% del tempo al refactoring e alla riduzione del debito tecnico
- Usare metriche oggettive (copertura test, complessità ciclomatica, duplicazione) per supportare le decisioni
- Documentare il debito tecnico quando non può essere ripagato immediatamente
- Essere un mentore: insegnare ai colleghi l'importanza della qualità del codice

## Errori comuni

- Accettare scadenze irrealistiche e poi scrivere codice scadente
- Pensare che "tanto lo riscriveremo dopo" — la riscrittura non arriva mai
- Credere che codice sporco = più veloce da scrivere (vero solo nel brevissimo termine)
- Non parlare del debito tecnico con gli stakeholder
- Nascondere la qualità del codice: scrivere codice pulito in privato e non difenderlo pubblicamente
- Giustificare codice scadente con "tanto funziona" — non è sufficiente

## Esempi

### ✅ Buon esempio

```java
// Profilo professionale: codice pulito anche sotto pressione
public class PaymentProcessor {

    private final PaymentGateway gateway;
    private final FraudDetectionService fraudDetection;
    private final NotificationService notificationService;

    public PaymentProcessor(PaymentGateway gateway,
                           FraudDetectionService fraudDetection,
                           NotificationService notificationService) {
        this.gateway = gateway;
        this.fraudDetection = fraudDetection;
        this.notificationService = notificationService;
    }

    public PaymentResult processPayment(Payment payment) {
        validatePayment(payment);
        detectAndPreventFraud(payment);
        PaymentResult result = chargePayment(payment);
        notifyCustomer(payment, result);
        return result;
    }

    private void validatePayment(Payment payment) {
        if (payment == null || !payment.isValid()) {
            throw new InvalidPaymentException("Payment is invalid");
        }
    }

    private void detectAndPreventFraud(Payment payment) {
        if (fraudDetection.isSuspicious(payment)) {
            throw new FraudDetectedException("Payment flagged as fraudulent");
        }
    }

    private PaymentResult chargePayment(Payment payment) {
        return gateway.charge(payment.getAmount(), payment.getCurrency());
    }

    private void notifyCustomer(Payment payment, PaymentResult result) {
        if (result.isSuccessful()) {
            notificationService.sendSuccessNotification(payment);
        }
    }
}
```

Il codice è pulito, testabile, con dipendenze iniettate e responsabilità separate. Anche sotto pressione, il professionista mantiene la qualità.

### ❌ Cattivo esempio

```java
// Comportamento non professionale: codice scadente per rispettare una scadenza
public class PaymentService {
    // Dipendenze istanziate direttamente — non testabile
    private PaymentGateway gw = new PaymentGateway();
    private FraudDetection fd = new FraudDetection();
    private static Logger log = Logger.getLogger("PaymentService");

    // Metodo unico che fa tutto — 80 righe di caos
    public String pay(String uid, double amt, String ccy, String src, String dst) {
        log.info("start payment: " + uid + " " + amt + " " + ccy);
        try {
            if (uid == null || uid.isEmpty() || amt <= 0 || ccy == null || src == null || dst == null) {
                return "INVALID";
            }
            // Fraud check inline
            if (amt > 10000) {
                boolean susp = fd.check(uid, amt);
                if (susp) {
                    log.warn("fraud: " + uid);
                    return "FRAUD";
                }
            }
            // Charge inline
            boolean ok = gw.pay(uid, amt, ccy);
            if (!ok) {
                log.error("payment failed: " + uid);
                return "FAILED";
            }
            log.info("payment ok: " + uid);
            return "OK";
        } catch (Exception e) {
            log.error("error: " + e);
            return "ERROR";
        }
    }
}
```

Il codice è stato scritto "velocemente" per rispettare una scadenza, ma è di bassa qualità: parametri come stringhe senza oggetto, dipendenze hard-coded, null check mischiati con logica di business, errori gestiti con stringhe, nessuna astrazione. Il debito tecnico rallenterà ogni modifica futura.

## Checklist

- [ ] Il codice rispetta gli standard di qualità del team
- [ ] Le scadenze sono negoziate considerando il costo della qualità
- [ ] Il debito tecnico è documentato e visibile
- [ ] Le dipendenze sono iniettate, non istanziate direttamente
- [ ] Il codice è testabile (e testato)
- [ ] Non ci sono scorciatoie giustificate da "tanto funziona"
- [ ] Il codice dimostra rispetto per chi lo leggerà

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[boy-scout-rule|Boy Scout Rule]] | practice | Il professionalismo si manifesta nel miglioramento continuo |
| [[readability|Readability]] | related | La leggibilità è un aspetto fondamentale del professionalismo |
| [[dry|DRY]] | related | Eliminare duplicazione è un segno di professionalismo |
| [[naming|Naming]] | related | Nomi significativi sono un segno di rispetto per il lettore |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | Ch. 1 | p. 1-16 | Clean Code — Professionalism e la scusa delle scadenze |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
