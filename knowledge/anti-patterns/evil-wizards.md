# Evil Wizards

> **Categoria**: anti-pattern
> **Priorità**: HIGH
> **ID Grafo**: `evil-wizards`

---

## Descrizione

L'anti-pattern "Evil Wizards" si verifica quando si utilizza codice o strumenti generati automaticamente senza comprenderne il funzionamento. "Non usare codice wizard che non capisci." Il codice generato è comunque di tua responsabilità. Copiare codice da StackOverflow, usare framework senza capirli, o fare affidamento su generatori di codice senza revisione sono tutte manifestazioni di questo anti-pattern.

## Quando riconoscerlo

- Quando si usa un generatore di codice (scaffholding, codegen) senza leggere l'output
- Quando si copia codice da StackOverflow senza comprenderlo appieno
- Quando si aggiunge una libreria senza capire cosa fa internamente
- Quando si usa un framework come "scatola nera" e ci si stupisce dei comportamenti
- Quando il team non sa spiegare come funziona una parte del sistema
- Quando si accettano bug fix generati da AI senza review approfondita

## Quando NON confonderlo

- Usare framework e librerie è normale e necessario — l'anti-pattern è l'uso senza comprensione
- Usare wizard per generare boilerplate è accettabile se si revisiona e comprende l'output
- Delegare a esperti di dominio specifico non è un evil wizard
- Strumenti di basso livello (compilatori, linker) non contano — il loro comportamento è ben definito

## Svantaggi (conseguenze)

- Incapacità di mantenere o debuggare il codice generato
- Bug che nessuno sa risolvere
- Dipendenza dal tool che ha generato il codice
- Codice gonfio, ridondante, o con pattern inappropriati
- Problemi di sicurezza nascosti nel codice non compreso
- Impossibilità di fare code review significativa

## Vantaggi (perché si usa)

- Velocità iniziale: si ottiene codice funzionante in pochi secondi
- Riduzione del boilerplate
- Curva di apprendimento apparentemente più breve
- Accesso a soluzioni già pronte su StackOverflow e forum
- Gli IDE moderni incoraggiano l'uso di wizard e generatori

## Regole

1. "Don't use wizard code you don't understand." — se non sai cosa fa, non usarlo.
2. Il codice generato è tua responsabilità: revisionalo, testalo, mantienilo.
3. Se non puoi spiegare una parte di codice a un collega, non la capisci abbastanza per usarla in produzione.
4. Copiare da StackOverflow non è una soluzione — è l'inizio di un problema.
5. Ogni dipendenza esterna va valutata: costo di apprendimento, manutenzione, sostituzione.

## Best Practices

- Leggere e comprendere il codice generato prima di integrarlo
- Usare wizard solo per generare boilerplate, non logica di business
- Dedicare tempo a capire i framework che si usano (leggere documentazione, sorgenti)
- Quando si copia codice, riscriverlo nel proprio stile e adattarlo al contesto
- Fare code review approfondita del codice generato automaticamente
- Mantenere una lista di "cose che usiamo ma non capiamo" e pianificare di studiarle
- Preferire librerie minimali che fanno una cosa sola a framework onnicomprensivi

## Errori comuni

- Fidarsi ciecamente del codice generato: "se lo ha generato il tool, sarà corretto"
- Copiare codice senza leggere i commenti o la licenza
- Usare framework sovradimensionati per problemi semplici
- Non sapere cosa fa una dipendenza trasitiva (la dependency hell)
- Aggiornare dipendenze senza leggere le breaking changes
- Non testare il codice generato perché "è già stato testato dal tool"

## Esempi

### ✅ Buon esempio

```python
# Buon esempio: usare un ORM ma capire cosa genera
from sqlalchemy import Column, Integer, String

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String(50))

# Lo sviluppatore capisce che questo genera:
# CREATE TABLE users (id INTEGER PRIMARY KEY, name VARCHAR(50))
# Sa come funzionano le session, le transaction, e il lazy loading
```

Lo sviluppatore usa SQLAlchemy ma ha letto la documentazione, capisce come genera le query SQL, e sa debuggare quando qualcosa va storto.

### ❌ Cattivo esempio

```python
# Cattivo esempio: copiato da StackOverflow senza capirlo
# "Funziona, non toccarlo"
result = list(map(lambda x: x.strip() if x else None, 
    filter(None, re.split(r'[,;\s]+', raw_input))))
```

Lo sviluppatore ha copiato questa riga perché "funziona". Non sa cosa fa `filter(None, ...)`, non capisce la regex, e non saprebbe modificarla se i requisiti cambiassero. Quando il codice rompe in produzione, nessuno sa come sistemarlo.

## Checklist

- [ ] Ogni pezzo di codice generato è stato revisionato e compreso
- [ ] Il team può spiegare come funzionano le dipendenze principali
- [ ] Non ci sono porzioni di codice "magiche" che nessuno capisce
- [ ] Le dipendenze sono deliberate, non accidentali
- [ ] Esiste un processo di valutazione per nuove dipendenze
- [ ] Il codice copiato da fonti esterne è stato adattato e testato

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Software Entropy](software-entropy.md) | correlato | Codice non capito è una "finestra rotta" |
| [Ruthless Testing](ruthless-testing.md) | complementare | Testare spietatamente il codice generato |
| [Prototypes and Post-it Notes](prototypes-post-it.md) | complementare | Prototipi da buttare vs codice generato da mantenere |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| The Pragmatic Programmer | 2 | 13-14 | Evil Wizards: Using Code You Don't Understand |
| The Pragmatic Programmer | 2 | 13 | "Don't use wizard code you don't understand." |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
