---
---

# Distillation

> **Categoria**: architecture
> **Priorita**: CRITICAL
> **ID Grafo**: `architecture/distillation`

---

## Descrizione

Processo di separazione del Core Domain dalla massa del modello, isolando cio' che e' strategicamente importante dal supporto generico e accessorio. La distillazione permette di concentrare gli sforzi di design e manutenzione sulle parti del sistema che danno il vero vantaggio competitivo. Le tecniche includono: Highlighted Core (un documento di distillazione che cattura l'essenza del Core Domain in modo molto conciso), Segregated Core (refactoring per separare il Core Domain in un modulo o package dedicato), Abstract Core (esprimere i differenziatori fondamentali come classi astratte), Cohesive Mechanisms (incapsulare algoritmi complessi in interfacce che rivelano l'intenzione). L'obiettivo e' evitare di diluire gli sforzi su aspetti generici quando il Core Domain richiede attenzione specifica.

## Quando usarlo

- Quando si identifica che alcune parti del sistema hanno valore strategico maggiore di altre
- Per guidare l'allocazione delle risorse di sviluppo verso il Core Domain
- Quando il modello di dominio e' grande e confuso, con Core Domain mescolato a logica generica
- Per facilitare la comunicazione con gli stakeholder su cosa e' veramente importante
- In contesti dove si vuole proteggere il Core Domain da dipendenze infrastrutturali
- Quando si pianifica l'evoluzione del sistema con un approccio strategico al design

## Quando NON usarlo

- In sistemi piccoli dove la separazione del Core Domain e' over-engineering
- Quando il dominio non e' ancora sufficientemente compreso per distinguere il core dal generico
- In progetti dove tutto il dominio ha uguale valore strategico (nessuna differenziazione)
- Se non c'e' commitment del business a investire nel Core Domain
- Quando si usa la distillazione come scusa per trascurare Generic Subdomain importanti

## Vantaggi

- Concentra gli sforzi di design dove generano il massimo valore competitivo
- Riduce la complessita' isolando il Core Domain in moduli dedicati
- Protegge il Core Domain da dipendenze infrastrutturali e contaminazioni
- Facilita la comunicazione strategica con stakeholder e management
- Permette di applicare standard di qualita' piu' elevati al Core Domain
- Rende il sistema piu' manutenibile separando generic subdomain riutilizzabili

## Svantaggi

- Richiede una comprensione profonda del dominio per distinguere core da generico
- Puo' portare a sotto-investimento in Generic Subdomain che sono comunque necessari
- Il confine tra Core Domain e Generic Subdomain puo' cambiare nel tempo
- Rischio di iper-ingegnerizzare il Core Domain isolandolo eccessivamente
- Richiede disciplina per non far crescere il Core Domain oltre i suoi confini naturali

## Regole

1. Identificare il Core Domain come cio' che da' vantaggio competitivo e differenzia il sistema
2. Separare fisicamente il Core Domain in un modulo o package dedicato (Segregated Core)
3. Proteggere il Core Domain da dipendenze dirette verso infrastruttura o framework
4. Applicare gli standard di design piu' rigorosi al Core Domain
5. Riutilizzare soluzioni esistenti per Generic Subdomain invece di crearne di nuove

## Best Practices

- Creare un documento Highlighted Core conciso (2-4 pagine) che descrive l'essenza del dominio
- Utilizzare il Segregated Core per garantire che il Core Domain sia fisicamente separato
- Adottare l'Abstract Core per esprimere i concetti fondamentali come interfacce o classi astratte
- Incapsulare algoritmi complessi in Cohesive Mechanisms con interfacce intention-revealing
- Validare periodicamente con Domain Expert che il Core Domain identificato sia ancora corretto
- Investire in test approfonditi solo per il Core Domain; usare soluzioni standard per il resto

## Errori comuni

- Confondere "core" con "critico": non tutto cio' che e' critico e' core domain (es. autenticazione e' critica ma generica)
- Non separare fisicamente il Core Domain, lasciandolo mescolato con codice generico
- Creare un Core Domain troppo grande che include anche Generic Subdomain
- Ignorare i Generic Subdomain, trattandoli come cittadini di seconda classe
- Documentare il Core Domain in modo troppo dettagliato, perdendo la visione d'insieme
- Non rivalutare i confini del Core Domain quando il business evolve

## Esempi

### Buon esempio: Segregated Core

```java
// === MODULO CORE: com.company.booking.core ===
// Contiene solo la logica di dominio differenziante

package com.company.booking.core;

// Core Domain: logica di pricing dinamico che da' vantaggio competitivo
public interface DynamicPricingEngine {
    Money calculateOptimalPrice(
        FlightRoute route,
        CabinClass cabinClass,
        LocalDate departureDate,
        LocalDateTime currentTime,
        BookingInventory inventory
    );
}

// Core Domain: algoritmo proprietario di ottimizzazione ricavi
public class RevenueOptimizer implements DynamicPricingEngine {
    private final DemandForecaster demandForecaster;
    private final CompetitorPricingAnalyzer competitorAnalyzer;
    private final PriceElasticityModel elasticityModel;

    public RevenueOptimizer(DemandForecaster demandForecaster,
                            CompetitorPricingAnalyzer competitorAnalyzer,
                            PriceElasticityModel elasticityModel) {
        this.demandForecaster = demandForecaster;
        this.competitorAnalyzer = competitorAnalyzer;
        this.elasticityModel = elasticityModel;
    }

    @Override
    public Money calculateOptimalPrice(FlightRoute route, CabinClass cabinClass,
                                        LocalDate departureDate, LocalDateTime currentTime,
                                        BookingInventory inventory) {
        double predictedDemand = demandForecaster.predict(route, departureDate);
        Money competitorPrice = competitorAnalyzer.getLowestPrice(route, cabinClass, departureDate);
        double elasticity = elasticityModel.getElasticity(route, cabinClass);

        // Algoritmo proprietario di ottimizzazione (core del vantaggio competitivo)
        Money basePrice = calculateBasePrice(route, cabinClass);
        Money adjustedPrice = applyDemandMultiplier(basePrice, predictedDemand, inventory);
        Money competitivePrice = adjustForCompetition(adjustedPrice, competitorPrice, elasticity);

        return competitivePrice;
    }

    // Metodi privati con l'algoritmo proprietario
    private Money calculateBasePrice(FlightRoute route, CabinClass cabinClass) { ... }
    private Money applyDemandMultiplier(Money base, double demand, BookingInventory inv) { ... }
    private Money adjustForCompetition(Money price, Money competitor, double elasticity) { ... }
}

// === GENERIC SUBDOMAIN: com.company.booking.support ===
// Package separato per logica generica

package com.company.booking.support;

// Generic Subdomain: notifiche (si puo' comprare una soluzione)
public class NotificationService {
    public void sendBookingConfirmation(Booking booking) { ... }
    public void sendFlightDelayAlert(FlightRoute route, List<Booking> affected) { ... }
}

// Generic Subdomain: pagamenti (si puo' integrare Stripe/Adyen)
public class PaymentProcessor {
    public PaymentResult charge(CreditCard card, Money amount) { ... }
    public RefundResult refund(TransactionId txId, Money amount) { ... }
}
```

Spiegazione: il Core Domain (DynamicPricingEngine/RevenueOptimizer) e' fisicamente separato nel package `booking.core`, protetto da dipendenze infrastrutturali. Contiene l'algoritmo proprietario che da' vantaggio competitivo. I Generic Subdomain (notifiche, pagamenti) sono in package separati e possono essere sostituiti con soluzioni standard senza impattare il core.

### Cattivo esempio: Core Domain mescolato

```java
// Singolo package caotico con tutto mescolato
package com.company.booking;

@Entity
public class Booking {
    @Id private Long id;
    private String passengerName;
    private FlightRoute route;
    private Money pricePaid;

    // Logica di pagamento mescolata con logica di dominio
    public void processPayment(CreditCard card) {
        // Validazione carta (dovrebbe essere in un Generic Subdomain)
        if (card.getExpiryDate().isBefore(LocalDate.now())) {
            throw new PaymentException("Card expired");
        }
        // Chiamata a sistema esterno accoppiata direttamente
        PaymentGateway gateway = new PaymentGateway();
        gateway.charge(card, this.pricePaid);
    }

    // Logica di notifica mescolata con logica di dominio
    public void sendConfirmation() {
        EmailService email = new EmailService();
        email.send(this.passengerName + ": Booking confirmed for " + this.route);
    }

    // Logica di pricing (CORE!) mescolata qui
    public Money calculatePrice() {
        // Algoritmo base mescolato con logica di supporto
        Money baseFare = this.route.getBaseFare();
        double taxRate = TaxCalculator.getRate(this.route);
        Money tax = baseFare.multiply(taxRate);
        // ... decine di altre righe di logica frammiste
        return baseFare.add(tax);
    }
}

// Tutto e' nello stesso package, nessuna separazione
// Generic Subdomain e Core Domain sono accoppiati e indistinguibili
public class PaymentGateway { ... }
public class TaxCalculator { ... }
public class EmailService { ... }
```

Spiegazione: tutto e' nello stesso package. Il Core Domain (pricing) e' mescolato con Generic Subdomain (pagamenti, notifiche, calcolo tasse). Non c'e' separazione fisica, non c'e' protezione del core. Modificare un Generic Subdomain (es. cambiare gateway di pagamento) significa toccare la stessa classe del Core Domain. Il sistema e' difficile da evolvere e il vantaggio competitivo del pricing e' esposto a rischi di regressione.

## Checklist

- [ ] Il Core Domain e' identificato e documentato in un Highlighted Core
- [ ] Il Core Domain e' fisicamente separato in un modulo o package dedicato (Segregated Core)
- [ ] I concetti fondamentali del Core Domain sono espressi in un Abstract Core
- [ ] Gli algoritmi complessi sono incapsulati in Cohesive Mechanisms
- [ ] I Generic Subdomain sono chiaramente separati e non contaminano il core
- [ ] Le dipendenze vanno verso il Core Domain, non dal Core Domain verso l'infrastruttura
- [ ] Il Core Domain e' protetto da dipendenze di framework e infrastruttura

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[large-scale-structure|Large-Scale Structure]] | complementare | La distillazione identifica il Core Domain che la struttura deve organizzare e proteggere |
| [[bounded-context|Bounded Context]] | correlato | La distillazione puo' portare a separare il Core Domain in Bounded Context dedicati |
| [[conceptual-contours|Conceptual Contours]] | correlato | I contorni naturali delimitano i confini del Core Domain distillato |
| [[intention-revealing-interface|Intention-Revealing Interface]] | correlato | I Cohesive Mechanisms richiedono interfacce intention-revealing per essere utilizzabili |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans, 2003) | 15 | 375-410 | Capitolo "Distillation" - processo di separazione del Core Domain |
| Domain-Driven Design (Evans, 2003) | 15 | 380 | Highlighted Core: documento di distillazione conciso |
| Domain-Driven Design (Evans, 2003) | 15 | 388 | Segregated Core: refactoring per isolare il core in moduli separati |
| Domain-Driven Design (Evans, 2003) | 15 | 396 | Abstract Core: concetti fondamentali come classi astratte |
| Domain-Driven Design (Evans, 2003) | 15 | 400 | Cohesive Mechanisms: incapsulamento di algoritmi complessi |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
