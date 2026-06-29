# Prototypes and Post-it Notes

> **Categoria**: methodology
> **Priorità**: MEDIUM
> **ID Grafo**: `prototypes-post-it`

---

## Descrizione

Costruisci prototipi da buttare per esplorare aree rischiose. Prototipizza ciò di cui non sei sicuro: architettura, nuove funzionalità, interfaccia utente. Usa post-it notes per la progettazione dei workflow. I prototipi rispondono a domande specifiche — poi li butti e costruisci la versione reale. "Prototipo per imparare. Poi buttalo via." I prototipi devono costare poco e insegnare molto.

## Quando usarlo

- Quando si esplora una nuova tecnologia o framework
- Per validare un'architettura prima di impegnarsi
- Per progettare workflow UI con post-it (carta, lavagna)
- Quando si ha un'area ad alto rischio tecnico o di business
- Per comunicare un'idea a stakeholder non tecnici
- Quando il costo di sbagliare è alto
- Per esplorare soluzioni alternative rapidamente

## Quando NON usarlo

- Quando si sa già con certezza cosa costruire e come
- Quando il prototipo rischia di diventare il prodotto finale (spesso accade)
- In contesti regulatory/contrattuali che richiedono documentazione formale
- Quando il team non ha la disciplina per buttare via il prototipo
- Per componenti semplici e ben compresi

## Vantaggi

- Riduce il rischio tecnico e di business
- Fornisce apprendimento a basso costo
- Migliora la comunicazione con stakeholder (vedono qualcosa di concreto)
- Permette di esplorare alternative prima di scegliere
- Identifica problemi presto, quando sono economici da risolvere
- Post-it notes: velocissimi da modificare, incoraggiano la collaborazione

## Svantaggi

- Rischio che il prototipo diventi produzione (technical debt iniziale)
- Stakeholder possono fraintendere: "funziona, perché non rilasciamo questo?"
- Richiede disciplina per essere buttato via
- Può dare falsa sicurezza se testato solo su scenari semplici
- Post-it notes: non adatti per dettagli fini di interazione

## Regole

1. "Prototype to learn. Then throw it away." — l'obiettivo è l'apprendimento, non il codice.
2. I prototipi rispondono a domande specifiche. Se non hai una domanda chiara, non prototipare.
3. I prototipi devono costare poco: ore o giorni, non settimane.
4. Sii chiaro con gli stakeholder: è un prototipo, non il prodotto finale.
5. Post-it notes per workflow: ogni post-it è uno schermo/step, spostali per esplorare flussi.
6. Non ottimizzare, non gestire errori, non preoccuparti della qualità nel prototipo.

## Best Practices

- Dichiarare esplicitamente che il prototipo è "usa e getta"
- Usare materiali diversi per prototipi diversi: post-it per UI, script per architettura, wireframe per UX
- Limitare il tempo: timebox da 1-3 giorni per prototipo
- Documentare le lezioni apprese, non il codice
- Coinvolgere gli stakeholder nella valutazione del prototipo
- Post-it notes: fotografia il risultato prima di smontare
- Per prototipi architetturali: scrivere codice che esplora specificamente i rischi

## Errori comuni

- Non buttare via il prototipo e usarlo in produzione
- Passare troppo tempo a perfezionare il prototipo (dovrebbe essere veloce)
- Non avere una domanda specifica da rispondere
- Confondere un prototipo con un MVP (il prototipo si butta, l'MVP no)
- Non comunicare chiaramente che è un prototipo agli stakeholder
- Non documentare ciò che si è imparato

## Esempi

### ✅ Buon esempio

```python
# Prototipo architetturale per esplorare WebSockets vs polling
# Timebox: 1 giorno. Obiettivo: misurare latenza e throughput.

# prototipo_websocket.py — codice minimale, senza error handling
import asyncio
import websockets

async def handler(websocket, path):
    async for message in websocket:
        await websocket.send(f"echo: {message}")

start_server = websockets.serve(handler, "localhost", 8765)
asyncio.get_event_loop().run_until_complete(start_server)
asyncio.get_event_loop().run_forever()
```

Prototipo minimale per rispondere a: "Le WebSocket danno abbastanza throughput per il nostro caso?" Risposta dopo 1 giorno. Il codice viene buttato. La lezione (le WebSocket vanno bene) informa la progettazione reale.

### ❌ Cattivo esempio

```python
# Cattivo esempio: prototipo che diventa produzione
# "Tanto funziona già, perché riscriverlo?" Errori.

# prototipo_ordini.py — due settimane di "prototipo"
def calcola_totale(ordine):
    # Nessuna validazione, nessun test, nessuna gestione errori
    totale = sum([item['prezzo'] for item in ordine['items']])
    if ordine.get('sconto'):
        totale *= (1 - ordine['sconto'] / 100)
    return totale
```

Il prototipo diventa produzione. Dopo 6 mesi: nessuno sa quali sconti sono validi, la gestione errori non esiste, i test sono assenti. Il "risparmio" iniziale è diventato debito tecnico enorme. Il prototipo doveva essere buttato.

## Checklist

- [ ] La domanda specifica che il prototipo deve rispondere è definita
- [ ] Il timebox del prototipo è stabilito e rispettato
- [ ] Gli stakeholder sanno che è un prototipo usa-e-getta
- [ ] Le lezioni apprese sono documentate
- [ ] Il prototipo non contiene logica di produzione
- [ ] C'è un piano per buttare via il prototipo e costruire la versione reale

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Stone Soup](stone-soup.md) | correlato | I prototipi sono lo "stone" per iniziare |
| [Evil Wizards](evil-wizards.md) | complementare | Prototipi vs codice copiato senza comprensione |
| [Good-Enough Software](good-enough-software.md) | complementare | Prototipi per decidere i trade-off |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| The Pragmatic Programmer | 2 | 15-16 | Prototypes and Post-it Notes |
| The Pragmatic Programmer | 2 | 15 | "Prototype to learn. Then throw it away." |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
