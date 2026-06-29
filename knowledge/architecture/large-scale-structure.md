---
---

# Large-Scale Structure

> **Categoria**: architecture
> **Priorita**: CRITICAL
> **ID Grafo**: `architecture/large-scale-structure`

---

## Descrizione

Insieme di pattern architetturali per organizzare il sistema al livello piu' alto di astrazione. Una Large-Scale Structure definisce le relazioni fondamentali tra i moduli del sistema, fornendo una mappa concettuale che guida lo sviluppo senza imporre vincoli eccessivi. Evans identifica diversi pattern: Evolving Order (lasciare che la struttura emerga, senza imporla prematuramente), System Metaphor (un'analogia complessiva che incornicia il design, come "catena di montaggio" per un dominio produttivo), Responsibility Layers (stratificazione per dipendenza concettuale), Knowledge Level (gruppi di oggetti con meta-livelli distinti) e Pluggable Component Framework (implementazioni intercambiabili dietro interfacce astratte). L'obiettivo e' fornire regole di organizzazione che rendano il sistema coerente senza soffocare l'evoluzione del design.

## Quando usarlo

- In sistemi grandi e complessi dove la sola decomposizione per Bounded Context non basta
- Quando il team ha bisogno di una visione condivisa dell'architettura complessiva
- Per guidare l'evoluzione del design senza imporre una struttura rigida
- In domini dove esistono naturalmente piu' livelli di astrazione o responsabilita'
- Quando si vuole prevenire l'accoppiamento indiscriminato tra moduli distanti

## Quando NON usarlo

- In sistemi piccoli o con pochi moduli dove la struttura e' gia' evidente
- Quando il dominio non e' ancora sufficientemente compreso (esplorazione iniziale)
- Se si rischia di fossilizzare prematuramente la struttura architetturale
- In contesti dove l'architettura e' gia' imposta da framework o piattaforme esterne
- Quando il team e' troppo piccolo per beneficiare di una struttura formale

## Vantaggi

- Fornisce una mappa mentale chiara per orientarsi nel sistema
- Coordina team multipli lavorando su parti diverse del sistema
- Previene l'accoppiamento incontrollato tra moduli distanti
- Guida le decisioni di design quotidiane fornendo vincoli coerenti
- Riduce la complessita' cognitiva fornendo una struttura di alto livello comprensibile
- Facilita l'onboarding di nuovi sviluppatori con una visione d'insieme

## Svantaggi

- Rischio di iper-ingegnerizzazione se applicata troppo presto
- Puo' soffocare l'evoluzione organica del design se troppo rigida
- Richiede manutenzione e aggiornamento man mano che il sistema evolve
- Non tutti i pattern sono adatti a tutti i domini (scegliere male puo' essere peggio che non averla)
- Puo' creare resistenza se percepita come burocrazia architetturale

## Regole

1. La struttura deve evolvere insieme al sistema, non essere imposta dall'alto
2. I pattern devono essere scelti in base alle esigenze del dominio, non per moda architetturale
3. Ogni modulo deve avere una responsabilita' chiara e confini ben definiti
4. Le dipendenze tra moduli devono seguire la direzione della struttura scelta (es. verso il basso per i layer)
5. La struttura deve essere abbastanza flessibile da permettere il refactoring locale

## Best Practices

- Iniziare con il pattern Evolving Order e introdurre struttura solo quando necessaria
- Preferire Responsibility Layers per domini con gerarchie naturali di astrazione
- Utilizzare System Metaphor per creare un linguaggio condiviso tra team tecnici e di business
- Applicare Knowledge Level quando il sistema deve gestire meta-dati o configurazioni
- Combinare Pluggable Component Framework con Dependency Injection per flessibilita' controllata
- Documentare la struttura scelta e comunicarla a tutto il team

## Errori comuni

- Imporre una Large-Scale Structure troppo presto, prima di comprendere il dominio
- Scegliere un pattern architetturale per moda (microservizi, event sourcing) senza valutare il dominio
- Rendere la struttura troppo rigida, impedendo l'evoluzione del design
- Non aggiornare la struttura quando il dominio o i requisiti cambiano significativamente
- Creare layer che perdono significato (layer orizzontali che non riflettono dipendenze reali)

## Esempi

### Buon esempio: Responsibility Layers

```java
// --- Layer 1: Potential Layer (Cosa e' possibile fare) ---
package domain.potential;

// Definisce operazioni potenziali, non ancora impegnate
public interface LoanOrigination {
    EligibilityResult checkEligibility(Applicant applicant, LoanProduct product);
    PreApproval preApprove(Applicant applicant, Money amount);
}

// --- Layer 2: Operations Layer (Operazioni concrete) ---
package domain.operations;

// Dipende dal Potential Layer verso il basso
public class LoanApplicationService {
    private final LoanOrigination origination;

    public LoanApplicationService(LoanOrigination origination) {
        this.origination = origination;
    }

    public LoanApplication submitApplication(Applicant applicant, LoanProduct product, Money amount) {
        EligibilityResult eligibility = origination.checkEligibility(applicant, product);
        if (!eligibility.isEligible()) {
            throw new IneligibleApplicantException(eligibility.getReason());
        }
        return new LoanApplication(applicant, product, amount);
    }
}

// --- Layer 3: Policy Layer (Politiche e regole di business) ---
package domain.policy;

// Dipende verso il basso dai layer Operations e Potential
public class LendingPolicy {
    public PolicyDecision evaluate(Applicant applicant, Money requestedAmount) {
        if (requestedAmount.isGreaterThan(new Money(new BigDecimal("1000000")))) {
            return PolicyDecision.REQUIRES_MANAGER_APPROVAL;
        }
        return PolicyDecision.AUTO_APPROVED;
    }
}

// --- Layer 4: Commitment Layer (Impegni formali) ---
package domain.commitment;

public class LoanContract {
    private final LoanAgreement agreement;
    private final LegalTerms terms;

    public LoanContract(LoanAgreement agreement, LegalTerms terms) {
        this.agreement = agreement;
        this.terms = terms;
    }

    public SignedContract sign(Party borrower) {
        return new SignedContract(this, borrower, LocalDate.now());
    }
}

// --- Layer 5: Decisions Layer (Decisioni strategiche) ---
package domain.decisions;

public class CreditCommitteeDecision {
    private final LoanContract contract;
    private final DecisionStatus status;
    private final String rationale;
}
```

Spiegazione: i Responsibility Layers stratificano il dominio in base alla natura delle operazioni: dalla potenzialita' (cosa si puo' fare), alle operazioni (cosa si fa), alle policy (come si decide), agli impegni (cosa si formalizza), fino alle decisioni strategiche. Ogni layer dipende solo da quelli inferiori, creando una struttura prevedibile e manutenibile.

### Cattivo esempio: architettura imposta prematuramente

```java
// Struttura imposta senza comprensione del dominio
// Layer creati per moda architetturale, non per necessita' del dominio

// "Microservizi" forzati per ogni entita'
@Service
public class CustomerMicroservice {
    @Autowired
    private CustomerRepository repo;

    public CustomerDto getCustomer(Long id) {
        return mapToDto(repo.findById(id).orElseThrow());
    }
}

@Service
public class OrderMicroservice {
    @Autowired
    private OrderRepository orderRepo;

    @Autowired
    private CustomerMicroservice customerService; // Dipendenza tra microservizi!

    public List<Order> getOrdersForCustomer(Long customerId) {
        CustomerDto customer = customerService.getCustomer(customerId);
        return orderRepo.findByCustomerId(customer.getId());
    }
}

// Layer creati per "seguire il pattern" senza coerenza concettuale
// Un layer "Utility" che contiene di tutto
public class UtilityLayer {
    public static String formatDate(Date date) { ... }
    public static Money calculateInterest(Money principal, double rate) { ... }
    public static void sendEmail(String to, String body) { ... } // Side-effect!
}
```

Spiegazione: l'architettura a microservizi e' stata scelta per moda, non per necessita' del dominio. I "microservizi" in realta' dipendono l'uno dall'altro, distruggendo lo scopo della separazione. Il "Utility Layer" non ha coerenza concettuale e mescola calcoli puri con side-effect. Non c'e' una struttura che guida l'evoluzione del sistema; e' caos organizzato in contenitori arbitrari.

## Checklist

- [ ] Il sistema ha una Large-Scale Structure esplicitamente definita e documentata
- [ ] La struttura scelta riflette le necessita' del dominio, non mode architetturali
- [ ] I confini tra moduli sono chiari e rispettati
- [ ] Le dipendenze seguono la direzione definita dalla struttura
- [ ] La struttura non impedisce il refactoring locale
- [ ] Il team condivide e comprende la struttura

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[distillation|Distillation]] | complementare | La distillazione identifica il Core Domain che la Large-Scale Structure deve proteggere |
| [[conceptual-contours|Conceptual Contours]] | correlato | I contorni concettuali si integrano nella Large-Scale Structure |
| [[bounded-context|Bounded Context]] | correlato | I Bounded Context sono elementi fondamentali della Large-Scale Structure |
| [[standalone-classes|Standalone Classes]] | correlato | Le classi standalone sono i mattoni che popolano la struttura |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans, 2003) | 16 | 411-440 | Capitolo "Large-Scale Structure" - pattern Evolving Order, System Metaphor, Responsibility Layers, Knowledge Level, Pluggable Component Framework |
| Domain-Driven Design (Evans, 2003) | 16 | 415 | Pattern Evolving Order: lasciare emergere la struttura |
| Domain-Driven Design (Evans, 2003) | 16 | 419 | System Metaphor: analogia complessiva per il design |
| Domain-Driven Design (Evans, 2003) | 16 | 424 | Responsibility Layers: stratificazione per dipendenza concettuale |
| Domain-Driven Design (Evans, 2003) | 16 | 434 | Knowledge Level: meta-livelli per oggetti di conoscenza |
| Domain-Driven Design (Evans, 2003) | 16 | 437 | Pluggable Component Framework: implementazioni intercambiabili |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
