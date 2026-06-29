# Estimating

> **Categoria**: methodology
> **Priorità**: HIGH
> **ID Grafo**: `estimating`

---

## Descrizione

Imparare a stimare è una competenza fondamentale per ogni sviluppatore. Il processo di stima richiede: capire cosa viene chiesto, costruire un modello del sistema, scomporre in componenti, dare stime in range (non punti singoli), e tracciare/raffinare le stime nel tempo. "Il tempo speso a stimare si ripagherà molte volte." Distinguere tra durata (calendar time) e effort (person-hours). Usare PERT: stimare optimistico, più probabile, pessimistico.

## Quando usarlo

- Durante la pianificazione di sprint e release
- Quando si valutano nuove iniziative o feature
- Per rispondere a "quanto tempo ci vuole?"
- Durante la negoziazione di scope e deadline
- Per confrontare approcci tecnici alternativi
- Quando si fa budget e capacity planning
- In ogni fase del progetto, non solo all'inizio

## Quando NON usarlo

- Per attività già stimate con dati storici affidabili (usare quelli)
- Quando la richiesta è troppo vaga per essere stimata (prima chiarire i requisiti)
- Per decisioni dove l'errore di stima non cambia la scelta
- In contesti esplorativi dove il tempo è fisso (hackathon, innovation time)
- Quando la stima viene usata come deadline punitiva

## Vantaggi

- Migliora la pianificazione e il process decisionale
- Allinea le aspettative con stakeholder e management
- Identifica rischi e incognite prima di iniziare
- "The time spent estimating will pay for itself many times over"
- Crea dati storici per stime future più accurate
- Aiuta a distinguere effort da durata

## Svantaggi

- Le stime sono intrinsecamente inaccurate — dare una falsa precisione è pericoloso
- Possono essere usate come metriche di performance (stima vs reale)
- Richiedono esperienza e dati storici per essere accurate
- Possono portare a anchoring bias (la prima stima influenza tutto)
- In contesti politici, le stime possono essere manipolate

## Regole

1. Capisci cosa viene chiesto: chiarisci i requisiti prima di stimare.
2. Costruisci un modello del sistema — scomponi in componenti stimabili.
3. Dai stime in range, non punti singoli: "3-5 giorni", non "4 giorni".
4. Usa PERT: stima ottimistica (O), più probabile (M), pessimistica (P). Formula: (O + 4M + P) / 6.
5. Distingui durata (calendar time) da effort (person-hours).
6. Traccia le tue stime e raffinale confrontando stima vs reale.

## Best Practices

- Scomporre il lavoro in unità piccole (ogni task 2-16 ore)
- Usare dati storici da progetti precedenti come riferimento
- Coinvolgere chi farà il lavoro nella stima
- Tecnica Delphi / Planning Poker per stime di gruppo
- Distinguere tra stima (forecast) e commitment (promessa)
- Aggiornare le stime man mano che si impara
- Documentare le assunzioni alla base di ogni stima
- Per stime grandi: includere buffer per rischi noti e sconosciuti

## Errori comuni

- Dare stime precise per lavoro mai fatto prima
- Confondere stima con deadline
- Non distinguere tra effort (ore uomo) e durata (tempo calendario)
- Ottimismo eccessivo: dimenticare riunioni, revisioni, imprevisti
- Pressione sociale: adeguare la stima a ciò che il management vuole sentire
- Non aggiornare le stime quando emergono nuove informazioni
- Dimenticare il moltiplicatore di comunicazione (più persone, più overhead)

## Esempi

### ✅ Buon esempio

```python
# Buon esempio: stima con range e PERT per una nuova API endpoint

# Componenti:
# 1. Modello dati e migrazione DB: 2-4h (O=2, M=3, P=4)
# 2. Endpoint REST + validazione: 3-6h (O=3, M=4, P=6)
# 3. Test unitari e integrazione: 2-5h (O=2, M=3, P=5)
# 4. Documentazione: 1-2h (O=1, M=1.5, P=2)

# PERT: O=2+3+2+1=8, M=3+4+3+1.5=11.5, P=4+6+5+2=17
# Stima PERT = (8 + 4*11.5 + 17) / 6 = (8 + 46 + 17) / 6 = 71/6 ≈ 11.8h

# Report: "Stima: 8-17 ore effort, valore PERT ~12 ore.
# Durata calendario: 2-3 giorni considerando riunioni e context switching.
# Assunzioni: DB schema già approvato, API documentazione interna sufficiente."
```

La stima è in range, basata su componenti, usa PERT, documenta le assunzioni, e distingue effort da durata.

### ❌ Cattivo esempio

```python
# Cattivo esempio: stima puntuale senza scomposizione
# "Quanto ci vuole per la nuova feature di report?"
# ---
# Management: "2 settimane?"
# Sviluppatore: "Ok, 2 settimane."
# ---
# Dopo 3 settimane: la feature non è finita.
# Lavoro dimenticato: progettazione UI, query performance, permessi, export PDF.
```

Stima senza scomposizione, senza range, senza documentare assunzioni. Il management chiede una data, lo sviluppatore accetta per pressione. Nessuno considera cosa include "feature di report." Risultato: stima sbagliata, deadline saltata, fiducia persa.

## Checklist

- [ ] I requisiti sono chiari prima di stimare
- [ ] Il lavoro è scomposto in componenti piccole e indipendenti
- [ ] La stima è espressa in range (min-max), non come punto singolo
- [ ] Effort e durata sono distinti
- [ ] Le assunzioni sono documentate
- [ ] PERT o tecnica simile è usata per combinare le stime
- [ ] Le stime passate sono tracciate per confronto e miglioramento
- [ ] È chiaro se si tratta di stima o di commitment

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Good-Enough Software](good-enough-software.md) | correlato | Stime per decidere trade-off qualità/tempo/scope |
| [Stone Soup](stone-soup.md) | correlato | Iniziare piccolo per validare stime |
| [Prototypes and Post-it Notes](prototypes-post-it.md) | correlato | Prototipi per ridurre l'incertezza nelle stime |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| The Pragmatic Programmer | 2 | 17-19 | Estimating: Learn to Estimate |
| The Pragmatic Programmer | 2 | 17 | "The time spent estimating will pay for itself many times over." |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
