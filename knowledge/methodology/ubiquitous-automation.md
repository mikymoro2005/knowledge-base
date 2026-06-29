# Ubiquitous Automation

> **Categoria**: methodology
> **Priorità**: HIGH
> **ID Grafo**: `ubiquitous-automation`

---

## Descrizione

Il principio dell'automazione onnipresente sostiene che tutto ciò che è ripetibile dovrebbe essere automatizzato: build, test, deployment, documentazione, e attività amministrative. "Non usare procedure manuali." Il computer è più affidabile, più veloce e più preciso dell'umano nei compiti ripetitivi. Automatizzare libera tempo per attività a maggior valore.

## Quando usarlo

- In qualsiasi progetto software che richieda build frequenti
- Quando un'operazione manuale viene eseguita più di due volte
- Per CI/CD (Continuous Integration / Continuous Deployment)
- Per l'esecuzione automatica dei test a ogni commit
- Per la generazione di documentazione e report
- Per la configurazione di ambienti di sviluppo e staging
- Per la gestione di deployment in produzione
- Per attività di amministrazione di sistema ricorrenti

## Quando NON usarlo

- Per attività che richiedono giudizio umano e contesto
- Per operazioni che cambiano così frequentemente che automatizzarle costa più di farle manualmente
- Quando l'automazione introduce rischi maggiori del processo manuale (es. deployment automatico senza rollback testato)
- In contesti dove la conformità normativa richiede revisione umana obbligatoria
- Quando il tempo per creare l'automazione non si ripagherà mai (operazione una tantum)

## Vantaggi

- Elimina errori umani nei processi ripetitivi
- Riduce il tempo di esecuzione delle attività routinarie
- Libera risorse per lavoro creativo e a valore aggiunto
- Garantisce consistenza e riproducibilità
- Facilita l'onboarding di nuovi membri del team
- Documenta implicitamente il processo (l'automazione è la documentazione)

## Svantaggi

- Richiede investimento iniziale di tempo per creare l'automazione
- Può creare complessità aggiuntiva da mantenere
- Le automazioni non mantenute diventano inaffidabili
- Può dare falsa sicurezza (se l'automazione ha bug, passa inosservata)
- Alcune automazioni sono fragili e si rompono con cambiamenti minori

## Regole

1. "Don't use manual procedures." — ogni procedura manuale è candidata all'automazione.
2. "Let the computer do the repetitious, the mundane — it's better at it than you are."
3. Automatizza solo ciò che capisci prima manualmente.
4. Le automazioni devono essere versionate come il codice.
5. Ogni automazione deve avere un modo per essere testata.
6. Se un'operazione manuale va storta, automatizzala immediatamente.

## Best Practices

- Usare script per tutto: build, test, deploy, backup, pulizia
- Implementare CI/CD dal giorno 1 del progetto
- Versionare gli script di automazione insieme al codice
- Usare make, shell script, o task runner per standardizzare i comandi
- Scrivere script con gestione degli errori esplicita (exit code, logging)
- Documentare brevemente ogni script nella sua intestazione
- Avere un "one-button deploy" o "one-command build"
- Automatizzare anche la configurazione dell'ambiente di sviluppo (devcontainers, dotfiles)

## Errori comuni

- Automatizzare un processo che non si capisce — si automatizzano anche gli errori
- Scrivere script fragili che funzionano solo sulla macchina dello sviluppatore
- Non testare le automazioni (test per lo script di deploy, per esempio)
- Automatizzare troppo presto prima di capire il processo
- Dimenticare di documentare come eseguire l'automazione
- Non gestire i casi di errore negli script

## Esempi

### ✅ Buon esempio

```makefile
# Makefile con automazioni standard per un progetto Python
.PHONY: install test lint build deploy clean

install:
	pip install -r requirements.txt

test:
	python -m pytest tests/ --cov=src

lint:
	flake8 src/ tests/
	mypy src/

build:
	python setup.py sdist bdist_wheel

deploy: test lint build
	aws s3 cp dist/ s3://releases/

clean:
	rm -rf dist/ build/ *.egg-info
	rm -rf __pycache__ .pytest_cache
```

Un singolo comando `make deploy` esegue test, lint, build e deploy in sequenza. Ogni sviluppatore esegue le stesse operazioni con lo stesso risultato.

### ❌ Cattivo esempio

```bash
# Script di deploy non versionato e non testato
# Qualcuno lo ha scritto su un server e ora nessuno sa come funziona
scp -r . user@server:/app
ssh user@server "systemctl restart app"
echo "fatto!"
```

Lo script non ha controllo errori, non verifica che i test passino, non gestisce rollback, e non è versionato. Se la destinazione cambia o la connessione cade, nessuno lo saprà fino al crash.

## Checklist

- [ ] Ogni operazione ripetitiva nel progetto ha un'alternativa automatizzata
- [ ] Tutti gli script di automazione sono versionati nel repository
- [ ] Esiste una CI/CD pipeline funzionante
- [ ] I comandi di build, test, lint, deploy sono standardizzati e documentati
- [ ] Le automazioni hanno gestione degli errori e logging
- [ ] Un nuovo sviluppatore può eseguire l'intero workflow con un solo comando

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Ruthless Testing](ruthless-testing.md) | correlato | Automatizzare i test come parte del processo |
| [Software Entropy](software-entropy.md) | correlato | Automazione per prevenire il degrado |
| [Prototypes and Post-it Notes](prototypes-post-it.md) | correlato | Automatizzare anche la creazione di prototipi |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| The Pragmatic Programmer | 2 | 8-9 | Ubiquitous Automation: Automate Everything Repeatable |
| The Pragmatic Programmer | 2 | 8 | "Don't use manual procedures." |
| The Pragmatic Programmer | 2 | 9 | "Let the computer do the repetitious, the mundane — it's better at it than you are." |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
