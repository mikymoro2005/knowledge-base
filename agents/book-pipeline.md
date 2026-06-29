# Book Processing Pipeline

> Pipeline automatica per l'elaborazione dei libri nella Knowledge Base.
> Monitora `books/inbox/` e processa ogni nuovo libro.

---

## Flusso di elaborazione

```
books/inbox/          →  Rilevamento nuovo libro
    ↓
books/processing/     →  Spostamento in elaborazione
    ↓
Graphify Agent        →  Elaborazione completa
    ↓
    ├── Successo  →  books/processed/  +  Knowledge Base aggiornata
    └── Errore    →  books/failed/     +  Error report
```

---

## Come invocare la pipeline

### Manualmente

Quando un libro viene aggiunto a `books/inbox/`, usa il comando:

```
/Agent Graphify
```

E fornisci il percorso del libro come input.

### Automaticamente

Per attivare il monitoraggio automatico, esegui:

```bash
ls books/inbox/
```

Se ci sono file, invoca Graphify per ciascuno.

---

## Istruzioni per Claude Code

Quando rilevi un file in `books/inbox/`:

1. **Identifica il libro**: leggi il nome del file
2. **Sposta in processing/**: `mv books/inbox/<file> books/processing/<file>`
3. **Invoca Graphify**: usa le istruzioni in `agents/graphify.md`
4. **Segui la pipeline STEP 1-9** definita in `README.md`
5. **Al completamento**:
   - Successo: `mv books/processing/<file> books/processed/<file>`
   - Errore: `mv books/processing/<file> books/failed/<file>` + crea error report

---

## Formati supportati

- PDF (`.pdf`) — elaborazione completa
- EPUB (`.epub`) — se disponibile tool di conversione
- Markdown (`.md`) — elaborazione diretta
- Testo (`.txt`) — elaborazione diretta

## Dimensione massima

- PDF fino a 1000 pagine
- Per libri più grandi, considerare l'elaborazione a capitoli

---

## Error report template

Quando un libro fallisce, creare `books/failed/<nome-file>-error-report.md`:

```markdown
# Error Report: <nome-file>

- **Data tentativo**: <data>
- **Fase fallita**: <STEP X>
- **Errore**: <descrizione>
- **Dettagli**: <stack trace o messaggio>
- **Possibile soluzione**: <suggerimento>
```

---

## Stato attuale

| Cartella | Contenuto |
|----------|-----------|
| `inbox/` | Vuoto (in attesa di nuovi libri) |
| `processing/` | Vuoto |
| `processed/` | 13 libri elaborati (PDF + TXT) |
| `failed/` | Vuoto |

---

*Pipeline pronta per l'uso.*
