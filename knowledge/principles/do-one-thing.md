---
dg-publish: true
graph-id: "do-one-thing"
category: "principle"
tags: [principle, clean-code]
created: 2026-06-29
---

# Do One Thing

> **Categoria**: principle
> **Priorità**: HIGH
> **ID Grafo**: `do-one-thing`

---

## Descrizione

Una funzione deve fare una cosa sola, farla bene e farla soltanto. Una funzione fa una cosa sola se tutti i suoi passi sono allo stesso livello di astrazione — e se non puoi estrarre un'altra funzione da essa con un nome che non sia una mera riaffermazione della sua implementazione. Una funzione che fa una cosa sola non può essere divisa ragionevolmente in sezioni.

## Quando usarlo

- In ogni funzione del codice di produzione
- Quando durante una code review una funzione ha più sezioni distinte
- Quando una funzione ha parametri booleani che ne alterano il comportamento
- Quando una funzione ha più di un "perché" per essere modificata

## Quando NON usarlo

- In funzioni di colla o orchestrazione che devono coordinare più operazioni allo stesso livello di astrazione (es. un metodo `main()` che chiama `init()`, `run()`, `cleanup()`)
- In funzioni che implementano un algoritmo monolitico dove ogni passo è allo stesso livello di astrazione e la separazione ridurrebbe la leggibilità complessiva

## Vantaggi

- Facilità di testing: ogni funzione ha un percorso di test chiaro e definito
- Manutenibilità: modificare una funzione non rischia di rompere altre funzionalità
- Riutilizzo: funzioni focalizzate sono naturalmente riutilizzabili in contesti diversi
- Leggibilità: una funzione che fa una cosa sola si capisce senza doverne seguire la logica interna
- Isolamento dei bug: un errore è facilmente attribuibile a una funzione specifica

## Svantaggi

- Può portare a troppe funzioni nel codebase se applicato senza giudizio
- Rischio di over-engineering su problemi semplici che non giustificano la scomposizione
- Richiede pratica per riconoscere quando una funzione fa davvero "una cosa sola"

## Regole

1. Una funzione fa una cosa sola se non puoi estrarre un'altra funzione con un nome che non sia una re-implementazione
2. Tutti i passi di una funzione devono essere allo stesso livello di astrazione
3. Se una funzione può essere divisa in sezioni (es. "inizializzazione", "elaborazione", "pulizia"), non fa una cosa sola
4. Parametri booleani sono un segnale che la funzione fa due cose: una col true e una col false
5. Ogni funzione dovrebbe avere una sola ragione per cambiare (SRP applicato alle funzioni)

## Best Practices

- Se fai fatica a trovare un nome per una funzione, probabilmente fa più di una cosa
- Estrarre cicli, condizioni e blocchi try/catch in funzioni separate
- Trasformare parametri booleani in due funzioni distinte (es. `renderPlainText()` e `renderHtml()`)
- Preferire la composizione di funzioni a funzioni con flag che cambiano comportamento
- Validare che ogni funzione abbia un singolo output (return) o eccezione

## Errori comuni

- Funzioni con "and" nel nome (es. `validateAndSave()`): fanno due cose
- Parametri booleani che attivano comportamenti alternativi
- Funzioni che validano input, elaborano dati e aggiornano lo stato: tre cose
- Commenti che separano sezioni ("// validation", "// processing", "// cleanup")
- Funzioni che lanciano eccezioni di tipi diversi per ragioni diverse

## Esempi

### ✅ Buon esempio

```java
// Ogni funzione fa una cosa sola
public class UserService {

    public void createUser(CreateUserRequest request) {
        validateRequest(request);
        User user = buildUser(request);
        saveUser(user);
        notifyNewUser(user);
    }

    private void validateRequest(CreateUserRequest request) {
        if (request.getEmail() == null || !request.getEmail().contains("@")) {
            throw new ValidationException("Invalid email");
        }
        if (request.getName() == null || request.getName().isBlank()) {
            throw new ValidationException("Name is required");
        }
    }

    private User buildUser(CreateUserRequest request) {
        return new User(
                request.getName(),
                request.getEmail(),
                PasswordEncoder.encode(request.getPassword())
        );
    }

    private void saveUser(User user) {
        userRepository.save(user);
    }

    private void notifyNewUser(User user) {
        notificationService.sendWelcomeEmail(user.getEmail());
    }
}
```

Ogni funzione ha una responsabilità singola. `createUser` orchestrafa chiamando funzioni allo stesso livello di astrazione. Ogni funzione ha un nome che ne descrive l'unica azione.

### ❌ Cattivo esempio

```java
// Un'unica funzione che fa tutto
public User createUser(String name, String email, String password, boolean sendEmail) {
    // Validation
    if (email == null || !email.contains("@")) {
        throw new RuntimeException("Invalid email");
    }
    if (name == null || name.isBlank()) {
        throw new RuntimeException("Name is required");
    }

    // Build and save
    String encodedPassword = PasswordEncoder.encode(password);
    User user = new User(name, email, encodedPassword);
    userRepository.save(user);

    // Notification
    if (sendEmail) {
        EmailService emailService = new EmailService();
        emailService.send(email, "Welcome", "Thank you for registering");
    }

    return user;
}
```

La funzione fa tre cose: validare, creare/salvare, notificare (condizionata da flag booleano). Il nome `createUser` non dice che invia anche email. Il parametro `sendEmail` indica che la funzione ha due comportamenti distinti.

## Checklist

- [ ] La funzione ha un nome che descrive esattamente ciò che fa
- [ ] Non ci sono parametri booleani che alterano il comportamento
- [ ] Non ci sono commenti che dividono la funzione in sezioni
- [ ] Non è possibile estrarre una sotto-funzione con un nome diverso
- [ ] Tutti i passi sono allo stesso livello di astrazione
- [ ] La funzione ha una sola ragione per cambiare

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[small-functions|Small Functions]] | complementary | Do One Thing è il prerequisito per funzioni piccole |
| [[one-level-of-abstraction|One Level of Abstraction]] | prerequisite | Riconoscere i livelli di astrazione per sapere se una funzione fa una cosa sola |
| [[command-query-separation|Command Query Separation]] | related | Un comando o una query fa una cosa sola |
| [[no-side-effects|No Side Effects]] | related | Gli effetti collaterali indicano che la funzione fa più di una cosa |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Code | Ch. 3 | p. 43-74 | Functions — il principio "Do One Thing" e come riconoscerlo |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
