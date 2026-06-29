---
---

# Smart UI Anti-Pattern

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `smart-ui`

---

## Descrizione

Lo Smart UI è un anti-pattern architetturale in cui tutta la business logic viene inserita direttamente nell'interfaccia utente, senza un vero layer di dominio separato. È adatto solo per applicazioni semplici con team poco sofisticati, dove la velocità di sviluppo iniziale è più importante della manutenibilità a lungo termine. I suoi vantaggi principali sono la rapidità di sviluppo per applicazioni semplici e il basso livello di competenza richiesto. Tuttavia, presenta svantaggi significativi: nessuna riusabilità del codice, un tetto massimo di complessità oltre il quale diventa ingestibile, e nessun percorso graduale verso comportamenti più ricchi. Evans sottolinea che lo Smart UI è **mutuamente esclusivo** con il Model-Driven Design: non si può iniziare con Smart UI e migrare gradualmente a DDD. Bisogna saper riconoscere quando usarlo e quando evitarlo.

## Quando usarlo

- Applicazioni molto semplici con CRUD elementare e poca logica di business
- Team con competenze tecniche limitate (es. sviluppatori junior, team con poca esperienza OOP/DDD)
- Prototipi rapidi o proof-of-concept con orizzonte temporale breve
- Applicazioni monouso o interne con vita prevista breve
- Quando il costo di un dominio ricco non è giustificato dalla complessità del business

## Quando NON usarlo

- In qualsiasi applicazione con complessità di dominio significativa
- Quando il sistema deve evolvere nel lungo periodo
- Quando ci si aspetta di dover supportare più canali (UI web, mobile, API)
- Quando si vuole applicare Model-Driven Design (i due approcci sono mutuamente esclusivi)
- Quando il team ha le competenze per fare DDD e la complessità lo giustifica
- Quando il software è un asset strategico per l'azienda

## Vantaggi

- **Sviluppo rapido**: per applicazioni semplici, la produttività iniziale è molto alta
- **Bassa soglia di ingresso**: non richiede competenze di modellazione del dominio o pattern complessi
- **Nessun overhead**: nessun layer di astrazione, nessun pattern, nessun mapping
- **Semplicità immediata**: il codice è dove serve, senza indirezione
- **Buono per prototipi**: ideale per validare idee rapidamente

## Svantaggi

- **Nessuna riusabilità**: la logica di business è intrappolata nell'UI e non può essere riusata da altri canali
- **Tetto di complessità**: oltre una certa soglia, il codice diventa ingestibile (punto di rottura)
- **Nessuna evoluzione graduale**: non esiste un percorso di migrazione graduale verso Model-Driven Design
- **Impossibilità di test**: la logica di business è difficile da testare senza UI testing
- **Duplicazione**: la stessa logica deve essere replicata in ogni punto dell'UI che ne ha bisogno
- **Accoppiamento**: logica di business e presentazione sono inestricabilmente legate

## Regole

1. Smart UI e Model-Driven Design sono mutuamente esclusivi — non si può passare gradualmente dall'uno all'altro
2. Lo Smart UI ha un tetto massimo di complessità: superato il punto di rottura, è necessario il reengineering
3. Non usare Smart UI per sistemi che devono supportare più canali (web, mobile, API)
4. La logica di business nell'UI non può essere testata unitariamente
5. Lo Smart UI non permette la riusabilità della logica di business
6. Non usare Smart UI quando il software è un asset strategico a lungo termine
7. Se si sceglie Smart UI, essere pronti a riscrivere da zero se la complessità cresce

## Best Practices

- Valutare onestamente la complessità del dominio prima di scegliere Smart UI
- Stabilire criteri chiari per riconoscere quando si sta superando il punto di rottura
- Per prototipi: usare Smart UI ma pianificare una riscrittura se il prototipo diventa produzione
- Mantenere la logica nei controller (MVVM/MVP) almeno separata dalla vista, anche in Smart UI
- Documentare esplicitamente la scelta di Smart UI e le sue implicazioni
- Se il team è inesperto, investire in formazione DDD invece di adottare Smart UI come scelta permanente
- Valutare framework UI che permettono di separare almeno la logica dalla presentazione

## Errori comuni

- Iniziare con Smart UI pensando di poter migrare gradualmente a DDD (non è possibile — è una riscrittura)
- Sottovalutare la complessità futura: "tanto è semplice" oggi, ma crescerà
- Usare Smart UI perché il team non conosce DDD, invece di investire in formazione
- Non riconoscere il punto di rottura, continuando ad aggiungere logica nell'UI fino al collasso
- Confondere Smart UI con UI che contiene solo logica di presentazione (pattern MVVM/MVP)
- Applicare Smart UI a sistemi enterprise che richiedono longevità e manutenibilità

## Esempi

### ✅ Buon esempio (quando Smart UI è appropriato)

```java
// Smart UI per un piccolo tool interno di gestione turni
// - Team piccolo, competenze base
// - Applicazione monouso, vita prevista 6 mesi
// - Logica di business molto semplice

package com.hotel.shifts.ui;

import javax.swing.*;
import java.awt.*;
import java.time.LocalDate;
import java.util.*;

public class TurniFrame extends JFrame {
    private final JComboBox<String> dipendentiCombo;
    private final JSpinner oreSpinner;
    private final JTextArea turniArea;

    public TurniFrame() {
        setTitle("Gestione Turni");
        setLayout(new FlowLayout());

        dipendentiCombo = new JComboBox<>(new String[]{"Mario", "Luisa", "Anna"});
        oreSpinner = new JSpinner(new SpinnerNumberModel(8, 0, 12, 1));
        JButton aggiungiBtn = new JButton("Aggiungi Turno");
        turniArea = new JTextArea(10, 30);

        aggiungiBtn.addActionListener(e -> {
            // Business logic DENTRO l'UI — accettabile per un tool semplice
            String dipendente = (String) dipendentiCombo.getSelectedItem();
            int ore = (int) oreSpinner.getValue();
            String oggi = LocalDate.now().toString();

            // Business rule: max 10 ore per turno
            if (ore > 10) {
                ore = 10;
            }

            turniArea.append(String.format("%s - %s: %d ore%n", oggi, dipendente, ore));
        });

        add(dipendentiCombo);
        add(oreSpinner);
        add(aggiungiBtn);
        add(new JScrollPane(turniArea));

        setSize(400, 300);
        setDefaultCloseOperation(EXIT_ON_CLOSE);
    }

    public static void main(String[] args) {
        new TurniFrame().setVisible(true);
    }
}
```

*Spiegazione: Per un piccolo tool interno con vita breve e logica semplice, lo Smart UI è una scelta pragmatica. Il costo di un modello di dominio separato non sarebbe giustificato.*

### ❌ Cattivo esempio (Smart UI dove serve un Domain Model)

```java
// ERRORE: Smart UI per un sistema complesso di revenue management
// Stessa business logic sparsa in più UI, nessun testing, nessuna riusabilità

package com.hotel.revenue.ui;

@Controller
public class PricingController {
    // TUTTA la business logic nel controller UI
    @PostMapping("/calcola-prezzo")
    @ResponseBody
    public BigDecimal calcolaPrezzo(@RequestParam String cameraId,
                                     @RequestParam String data,
                                     @RequestParam int occupazione,
                                     @RequestParam boolean isWeekend,
                                     @RequestParam String tipoCliente) {
        // Business logic complessa DENTRO il controller web
        BigDecimal prezzoBase = getPrezzoBase(cameraId);

        // Regola 1: sovrapprezzo weekend
        if (isWeekend) {
            prezzoBase = prezzoBase.multiply(BigDecimal.valueOf(1.2));
        }

        // Regola 2: sconto per clienti fedeltà
        if ("VIP".equals(tipoCliente)) {
            prezzoBase = prezzoBase.multiply(BigDecimal.valueOf(0.9));
        }

        // Regola 3: sovrapprezzo alta occupazione
        if (occupazione > 80) {
            prezzoBase = prezzoBase.multiply(BigDecimal.valueOf(1.3));
        } else if (occupazione > 60) {
            prezzoBase = prezzoBase.multiply(BigDecimal.valueOf(1.1));
        }

        // Regola 4: supplemento vista mare
        if (hasSeaView(cameraId)) {
            prezzoBase = prezzoBase.add(BigDecimal.valueOf(50));
        }

        return prezzoBase;
    }

    // La stessa logica deve essere replicata per l'API mobile
    @PostMapping("/mobile/calcola-prezzo")
    @ResponseBody
    public BigDecimal calcolaPrezzoMobile(@RequestParam String cameraId,
                                           @RequestParam String data,
                                           @RequestParam int occupazione,
                                           @RequestParam boolean isWeekend,
                                           @RequestParam String tipoCliente) {
        // DUPLICAZIONE della stessa logica!
        BigDecimal prezzoBase = getPrezzoBase(cameraId);
        if (isWeekend) { prezzoBase = prezzoBase.multiply(BigDecimal.valueOf(1.2)); }
        if ("VIP".equals(tipoCliente)) { prezzoBase = prezzoBase.multiply(BigDecimal.valueOf(0.9)); }
        if (occupazione > 80) { prezzoBase = prezzoBase.multiply(BigDecimal.valueOf(1.3)); }
        else if (occupazione > 60) { prezzoBase = prezzoBase.multiply(BigDecimal.valueOf(1.1)); }
        if (hasSeaView(cameraId)) { prezzoBase = prezzoBase.add(BigDecimal.valueOf(50)); }
        return prezzoBase;
    }

    // Nessun Domain Model, nessun Value Object, nessuna testabilità
    // Ogni modifica richiede di trovare e aggiornare TUTTE le copie della logica
}
```

*Spiegazione: Un sistema di revenue management complesso non dovrebbe MAI usare Smart UI. La business logic è duplicata tra endpoint web e mobile (e si duplicherà per ogni nuovo canale). Non è testabile, non è riusabile, non è manutenibile. È necessario un Domain Model separato con logica centralizzata.*

## Checklist

- [ ] La complessità del dominio è stata valutata onestamente prima di scegliere Smart UI
- [ ] Se si usa Smart UI, è per un'applicazione davvero semplice o un prototipo a vita breve
- [ ] Il team è consapevole che Smart UI e Model-Driven Design sono mutuamente esclusivi
- [ ] Se la complessità cresce oltre il punto di rottura, la riscrittura è pianificata
- [ ] La decisione di usare Smart UI è documentata con le motivazioni
- [ ] Se il sistema deve supportare più canali (API, mobile, web), NON si usa Smart UI
- [ ] La logica di business è almeno separata dalla vista (es. in controller/ViewModel)

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[domain-model|Domain Model]] | complementare | Il Domain Model è l'alternativa allo Smart UI per sistemi complessi |
| [[model-driven-design|Model-Driven Design]] | complementare | Lo Smart UI è mutuamente esclusivo con il Model-Driven Design |
| [[layered-architecture|Layered Architecture]] | complementare | La Layered Architecture è l'approccio opposto allo Smart UI |
| [[service-layer|Service Layer]] | relazionato | Lo Smart UI salta il service layer mettendo la logica nell'UI |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Domain-Driven Design (Evans) | 4 | 75-78 | Definizione dello Smart UI anti-pattern |
| Domain-Driven Design (Evans) | 4 | 75-76 | Vantaggi: sviluppo rapido, bassa competenza richiesta |
| Domain-Driven Design (Evans) | 4 | 76-77 | Svantaggi: nessuna riusabilità, tetto di complessità |
| Domain-Driven Design (Evans) | 4 | 77-78 | Mutua esclusione con Model-Driven Design |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
