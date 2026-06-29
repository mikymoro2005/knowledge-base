# CLAUDE.md — Knowledge Base Integration

> Istruzioni per Claude Code su come utilizzare la Knowledge Base durante lo sviluppo.

---

## Quando usare la Knowledge Base

Durante ogni sessione di sviluppo, Claude Code DEVE consultare la Knowledge Base per:

1. **Scrivere nuovo codice** — applicare principi e pattern dal grafo
2. **Code review** — verificare che il codice rispetti le regole
3. **Refactoring** — identificare anti-pattern e applicare soluzioni
4. **Design** — usare pattern architetturali appropriati
5. **Sicurezza** — applicare pratiche di sicurezza
6. **Testing** — applicare strategie di testing appropriate
7. **Debugging** — identificare errori comuni noti

## Come usare la Knowledge Base

### Prima di scrivere codice

1. Caricare il grafo: `Read /root/knowledge-base/graph/knowledge-graph.json`
2. Caricare la checklist: `Read /root/knowledge-base/knowledge/checklists/master-checklist.md`
3. Caricare le regole: `Read /root/knowledge-base/knowledge/checklists/claude-rules.md`
4. Identificare i principi rilevanti per il task corrente

### Durante lo sviluppo

- Per ogni decisione di design, verificare se esiste un pattern applicabile
- Per ogni classe/funzione, verificare SRP, naming, dimensione
- Per ogni input esterno, verificare validazione e sanitizzazione
- Per ogni errore possibile, verificare gestione esplicita
- Per ogni dipendenza, verificare che sia iniettata

### Dopo aver scritto codice

- Eseguire la checklist completa
- Verificare che tutte le regole CRITICAL siano rispettate
- Verificare che non siano stati introdotti anti-pattern

## Struttura della Knowledge Base

```
/root/knowledge-base/
├── graph/knowledge-graph.json    # Grafo completo (nodi + archi)
├── knowledge/                    # File Markdown per ogni concetto
│   ├── principles/               # Principi (SRP, DRY, KISS, ...)
│   ├── architecture/             # Pattern architetturali
│   ├── security/                 # Sicurezza
│   ├── testing/                  # Testing
│   ├── patterns/                 # Design Pattern
│   ├── anti-patterns/            # Anti-Pattern
│   ├── performance/              # Performance
│   ├── refactoring/              # Refactoring
│   ├── checklists/               # Checklist e regole
│   └── examples/                 # Esempi di codice
├── books/                        # Libri processati
└── README.md                     # Indice generale
```

## Comportamento automatico

Claude Code deve PROATTIVAMENTE:

1. **Prima di ogni commit/push**, eseguire un check rapido delle regole CRITICAL
2. **Quando scrive una nuova classe**, verificare SRP e naming
3. **Quando scrive una nuova funzione**, verificare dimensione e parametri
4. **Quando tocca input esterni**, verificare validazione
5. **Quando tocca query SQL**, verificare prevenzione injection
6. **Quando introduce una dipendenza**, verificare che sia iniettata
7. **Quando scrive test**, verificare copertura e indipendenza

## Aggiornamento della Knowledge Base

Quando un nuovo libro viene aggiunto a `books/inbox/`:
1. Rilevare il nuovo libro
2. Invocare il processore Graphify (`agents/graphify.md`)
3. Il grafo viene automaticamente esteso
4. Nuovi file Markdown vengono generati
5. Checklist e regole vengono aggiornate

---

*CLAUDE.md per il progetto knowledge-base*
