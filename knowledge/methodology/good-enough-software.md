# Good-Enough Software

> **Categoria**: methodology
> **Priorità**: HIGH
> **ID Grafo**: `good-enough-software`

---

## Descrizione

Il principio del "buono abbastanza" riconosce che cercare la perfezione assoluta nel software è controproducente. Il software deve soddisfare i requisiti dell'utente, non essere perfetto. "Il perfetto è nemico del buono." La qualità è definita dall'utente e deve essere trattata come un requisito, non come un obiettivo astratto. Bisogna sapere quando fermarsi e consegnare.

## Quando usarlo

- Quando si definiscono i criteri di accettazione con gli stakeholder
- Durante la pianificazione di sprint e release
- Quando si valutano trade-off tra qualità, tempo e funzionalità
- In progetti con deadline definite
- Quando si sviluppa un MVP (Minimum Viable Product)
- Quando si decide quanta cura mettere in un prototipo vs produzione
- Quando il perfezionismo sta rallentando il progresso

## Quando NON usarlo

- In sistemi critici per la sicurezza (medicale, aerospaziale, nucleare)
- In contesti dove un errore causa perdite finanziarie significative
- Come scusa per scrivere codice scadente o per saltare i test
- Quando il "buono abbastanza" diventa una razionalizzazione per mancanza di disciplina
- In componenti fondamentali dell'architettura dove il refactoring futuro è proibitivo

## Vantaggi

- Permette di consegnare valore più rapidamente
- Riduce il perfezionismo paralizzante
- Allinea la qualità alle reali esigenze dell'utente
- Libera risorse per funzionalità ad alto impatto
- Rende il software economicamente sostenibile

## Svantaggi

- Rischio di essere interpretato come "fai schifo e basta"
- Può portare a debito tecnico se non gestito correttamente
- Difficile da dosare: "quanto è abbastanza?"
- Può entrare in conflitto con standard di qualità interni
- Richiede utenti/esperti di dominio che definiscano "abbastanza"

## Regole

1. La qualità è un requisito, non un prodotto. "Make quality a requirements issue."
2. Definisci "abbastanza buono" con l'utente, non da solo.
3. Conosci il tuo pubblico: un gioco per bambini ha standard diversi da un sistema bancario.
4. Tra scope, tempo e qualità, puoi sceglierne solo due. Documenta esplicitamente il trade-off.
5. Non sacrificare mai la qualità interna (architettura, test) per accelerare — è debito tecnico occulto.

## Best Practices

- Coinvolgere gli utenti nella definizione dei criteri di qualità
- Usare il concetto di "definition of done" per stabilire quando qualcosa è "abbastanza buono"
- Separare la qualità esterna (UX, performance percepita) dalla qualità interna (manutenibilità, test)
- Pianificare revisioni periodiche per rivalutare la definizione di "abbastanza buono"
- Documentare esplicitamente i trade-off fatti e perché
- Usare metriche oggettive (tempo di risposta, copertura test) per definire soglie di accettazione

## Errori comuni

- Confondere "buono abbastanza" con "fatto male"
- Lasciare che il principio diventi una scusa per non fare refactoring
- Non rinegoziare i trade-off quando cambiano i requisiti
- Applicare lo stesso standard di qualità a tutto il sistema (alcune parti meritano più cura)
- Ignorare la qualità interna perché "l'utente non la vede" — l'utente vede i bug che ne derivano

## Esempi

### ✅ Buon esempio

```python
# Buon esempio: funzione di ordinamento per un'app interna
# Non serve l'algoritmo ottimale, serve che funzioni e sia leggibile
def sort_invoices(invoices):
    """Ordina le fatture per data di scadenza.
    Abbastanza buono per il nostro volume attuale (< 10k fatture)."""
    return sorted(invoices, key=lambda inv: inv.due_date)
```

L'implementazione è semplice, leggibile e sufficiente per il caso d'uso. Non è l'algoritmo più veloce (quicksort custom), ma non serve. Se il volume crescerà, si ottimizzerà quando servirà.

### ❌ Cattivo esempio

```python
# Cattivo esempio: usare "good enough" come scusa per saltare validazioni
def process_payment(credit_card_number, amount):
    # "Tanto l'utente medio non inserisce valori sbagliati"
    # Saltiamo la validazione per risparmiare tempo
    gateway.charge(credit_card_number, amount)
```

Questo non è "buono abbastanza", è negligente. La validazione dell'input non è perfezionismo — è un requisito fondamentale. Il principio è stato usato male per giustificare una lacuna grave.

## Checklist

- [ ] I criteri di "abbastanza buono" sono definiti e concordati con gli stakeholder
- [ ] I trade-off sono esplicitamente documentati
- [ ] La qualità esterna minima è garantita (nessun bug bloccante)
- [ ] Il codice non ha debito tecnico nascosto in aree critiche
- [ ] Le parti rimandate hanno un piano per essere affrontate
- [ ] L'utente finale è soddisfatto del risultato

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Software Entropy](software-entropy.md) | complementare | Bilanciare qualità e pragmatismo senza creare "finestre rotte" |
| [Estimating](estimating.md) | correlato | Stimare per pianificare i trade-off realisticamente |
| [Prototypes and Post-it Notes](prototypes-post-it.md) | correlato | Prototipare per esplorare prima di decidere qualità |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| The Pragmatic Programmer | 2 | 6-7 | Good-Enough Software: Know When to Stop |
| The Pragmatic Programmer | 2 | 7 | "Make quality a requirements issue." |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
