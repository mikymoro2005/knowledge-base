# Stone Soup / Boiled Frogs

> **Categoria**: methodology
> **Priorità**: MEDIUM
> **ID Grafo**: `stone-soup-boiled-frogs`

---

## Descrizione

Due metafore complementari. **Stone Soup**: sii il catalizzatore che inizia con qualcosa di piccolo e dimostra valore, poi altri si uniscono. "Guarda cosa POTREMMO avere se aggiungessimo X." Mostra progresso tangibile, poi chiedi risorse. **Boiled Frog**: il cambiamento graduale passa inosservato fino a quando non è troppo tardi. Piccole degradazioni, se non notate, diventano disastri. Riconosci il cambiamento incrementale prima che sia irreversibile.

## Quando usarlo (Stone Soup)

- Quando si vuole introdurre un nuovo processo o strumento in un team resistente
- Quando si ha bisogno di approvazione per una iniziativa ma si parte da zero risorse
- Per avviare progetti innovativi in organizzazioni burocratiche
- Quando dimostrare con un prototipo è più efficace di un documento di design
- Per costruire momentum intorno a una buona idea

## Quando usarlo (Boiled Frogs)

- Durante il monitoraggio della qualità del codice nel tempo
- Quando si valutano le performance del sistema in produzione
- Per identificare il degrado progressivo dell'architettura
- Nel monitoraggio di metriche di business e tecniche
- Durante le retrospettive per identificare cambiamenti graduali

## Quando NON usarlo

- Stone Soup: non quando la trasparenza è essenziale e nascondere le intenzioni è eticamente dubbio
- Stone Soup: non quando si hanno già risorse e mandato per fare le cose per bene
- Boiled Frogs: non come scusa per non agire su problemi evidenti (a volte un cambiamento improvviso è necessario)
- Boiled Frogs: non paralizzarsi analizzando ogni piccolo cambiamento — alcuni sono normali

## Vantaggi (Stone Soup)

- Supera l'inerzia organizzativa iniziando in piccolo
- Dimostra valore concreto prima di chiedere risorse
- Crea entusiasmo e traino naturale
- Riduce il rischio percepito dell'iniziativa
- Permette di iterare e aggiustare basandosi sul feedback

## Vantaggi (Boiled Frogs)

- Previene il disastro graduale
- Mantiene la consapevolezza della salute del sistema
- Incoraggia il monitoraggio proattivo
- Crea una cultura di attenzione ai dettagli

## Svantaggi

- Stone Soup: può essere visto come manipolativo se fatto male
- Stone Soup: rischia di creare soluzioni incomplete che restano tali
- Boiled Frogs: richiede metriche e monitoraggio continui
- Boiled Frogs: troppa sensibilità al cambiamento porta a iper-correzione

## Regole (Stone Soup)

1. Inizia con qualcosa di piccolo e funzionante che dimostri valore immediato.
2. "Look what we COULD have if we added X." — mostra le possibilità, non pretendere.
3. Fai in modo che gli altri vogliano contribuire al tuo "stone soup."
4. Mostra progresso concreto, non promesse astratte.
5. Sii pronto a condividere il merito con chi si unisce dopo.

## Regole (Boiled Frogs)

1. Non lasciare che piccole degradazioni diventino disastri.
2. Monitora metriche chiave continuamente, non solo quando c'è un problema.
3. Riconosci il cambiamento incrementale: confronta sempre con la baseline.
4. Agisci prima che sia troppo tardi — il costo di riparare cresce esponenzialmente.
5. Crea allarmi per soglie critiche, non solo per soglie di emergenza.

## Best Practices

- Usare Stone Soup per introdurre pratiche come CI/CD, code review, test automation
- Per Boiled Frogs: avere dashboard di monitoraggio con trend visibili nel tempo
- Documentare lo stato iniziale di un sistema per avere un termine di paragone
- Nelle retrospettive, guardare il trend, non solo l'ultimo sprint
- Combinare le due metafore: Stone Soup per iniziare, Boiled Frogs per non degradare

## Errori comuni

- Confondere le due metafore o usarle in contesti sbagliati
- Stone Soup: iniziare troppo grandi e chiedere troppo subito
- Stone Soup: non saper sfruttare il momentum creato
- Boiled Frogs: notare il degrado ma non agire ("lo sistemiamo dopo" — Software Entropy)
- Boiled Frogs: non avere metriche oggettive, basarsi solo su sensazioni

## Esempi

### ✅ Buon esempio (Stone Soup)

```python
# Invece di chiedere un mese per implementare CI/CD completo,
# si inizia con un semplice script di lint automatico

# .github/workflows/lint.yml
name: Lint
on: [push]
jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - run: pip install flake8
      - run: flake8 src/
```

Risultato: dopo una settimana, il team apprezza il lint automatico. "Immaginate se aggiungessimo anche i test automatici..." Presto la CI completa è in atto.

### ❌ Cattivo esempio (Boiled Frogs)

```python
# Aggiunte incrementali che degradano le performance — nessuno se ne accorge
def get_user_profile(user_id):
    profile = cache.get(f"user:{user_id}")
    if not profile:
        profile = db.query(User).filter(User.id == user_id).first()
        cache.set(f"user:{user_id}", profile)
    return profile

# Sprint dopo sprint si aggiungono:
# - log delle interrogazioni (rallenta)
# - controllo permessi extra (rallenta)
# - chiamata API esterna (rallenta molto)
# - trasformazione dati aggiuntiva (rallenta)
# Nessuno misura l'impatto cumulativo. Sei mesi dopo: timeout a 30 secondi.
```

La funzione degrada lentamente. Ogni singola modifica è insignificante. Nessuno nota il peggioramento fino a quando l'utente si lamenta.

## Checklist

- [ ] Stone Soup: esiste un piccolo progetto dimostrativo funzionante
- [ ] Stone Soup: il team ha visibilità del valore creato
- [ ] Stone Soup: ci sono altri pronti a contribuire
- [ ] Boiled Frogs: metriche chiave sono monitorate con trend visibili
- [ ] Boiled Frogs: esistono soglie di allarme prima dell'emergenza
- [ ] Boiled Frogs: le retrospettive includono analisi dei trend
- [ ] Entrambi: le azioni correttive sono tempestive

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Software Entropy](software-entropy.md) | correlato | Boiled Frogs è il meccanismo dell'entropia del software |
| [Prototypes and Post-it Notes](prototypes-post-it.md) | correlato | Stone Soup funziona con prototipi dimostrativi |
| [Good-Enough Software](good-enough-software.md) | complementare | Bilanciare Stone Soup con standard di qualità |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| The Pragmatic Programmer | 2 | 3-4 | Stone Soup and Boiled Frogs |
| The Pragmatic Programmer | 2 | 3 | "Look what we COULD have if we added X." |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
