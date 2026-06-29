# Strangler Fig Pattern

> **Categoria**: pattern
> **Priorita**: HIGH
> **ID Grafo**: `strangler-fig`

---

## Descrizione

Lo **Strangler Fig Pattern** (o **Strangler Vine Application**) e un pattern per migrare incrementalmente un'applicazione monolitica a microservizi senza rischiare un rewrite completo. Il nome deriva dalla pianta di fico strangolatore, che cresce avvolgendo l'albero ospite fino a sostituirlo completamente.

Il processo si articola in tre fasi: (1) le nuove funzionalita vengono sviluppate direttamente come microservizi, (2) le funzionalita esistenti vengono gradualmente estratte dal monolite e implementate come servizi indipendenti, (3) un **router** (tipicamente un API Gateway o un reverse proxy) intercetta le richieste e le indirizza al monolite o al nuovo servizio a seconda di quale funzionalita e gia stata migrata. Quando tutto il monolite e stato sostituito, il vecchio monolite viene ritirato.

## Quando usarlo

- Migrazione da architettura monolitica a microservizi in produzione
- Sistemi legacy grandi e complessi dove un rewrite totale e troppo rischioso
- Organizzazioni che vogliono ridurre il rischio di migrazione con rollout graduale
- Quando si vuole mantenere il sistema in produzione durante l'intera migrazione
- Quando il business richiede nuove funzionalita durante la migrazione (non si puo fermare lo sviluppo)

## Quando NON usarlo

- Greenfield project: non c'e un monolite da strangolare
- Applicazioni piccole e semplici dove un rewrite e fattibile e meno costoso
- Monoliti senza interfacce chiare o con codice fortemente accoppiato — la migrazione e troppo complessa
- Quando il costo della gestione parallela (monolite + servizi) supera i benefici
- Sistemi con scadenza di fine vita imminente

## Vantaggi

- **Rischio ridotto**: migrazione incrementale invece di un pericoloso big-bang rewrite
- **Rollback sempre possibile**: se un servizio fallisce, il router reindirizza al monolite
- **Valore continuo**: nuove funzionalita possono essere consegnate durante la migrazione
- **Feedback rapido**: ogni modulo migrato fornisce dati reali sull'impatto dell'architettura
- **Apprendimento graduale**: il team impara i microservizi un pezzo alla volta
- **Investimento progressivo**: si investono risorse solo sui moduli che verranno effettivamente migrati

## Svantaggi

- **Periodo di transizione lungo**: monolite e servizi coesistono per mesi o anni
- **Routing complesso**: il router deve sapere quali richieste vanno al monolite e quali ai servizi
- **Duplicazione infrastrutturale**: mantenere due mondi (vecchio e nuovo) aumenta i costi operativi
- **Dati duplicati o sincronizzati**: il monolite e i servizi possono avere copie degli stessi dati
- **Coordinamento tra team**: team diversi lavorano su parti diverse della migrazione con interdipendenze
- **Debito tecnico del monolite**: il monolite non migliora durante la migrazione e puo peggiorare

## Regole

1. **Non fermare il business**: il sistema deve rimanere operativo e si devono poter aggiungere nuove funzionalita durante la migrazione
2. **Intercettare al routing layer**: un reverse proxy o API Gateway decide se instradare al monolite o al servizio
3. **Isolare le estrazioni**: ogni funzionalita estratta deve essere un bounded context completo e indipendente
4. **Feature flag per rollout graduale**: usare feature flag per attivare/disattivare il routing verso i nuovi servizi
5. **Strangolare dall'esterno verso l'interno**: iniziare dai moduli periferici (UI, API esposte) e procedere verso il core
6. **Ritirare il monolite**: una volta che tutto e stato migrato, il monolite deve essere rimosso — non lasciare codice morto
7. **Sempre rollbackabile**: per ogni funzionalita migrata, deve essere possibile tornare al monolite senza impatto

## Best Practices

- Iniziare la migrazione dalle funzionalita a basso accoppiamento e alto valore business (quick wins)
- Mantenere una **matrice di migrazione** che tenga traccia di quali moduli sono stati migrati
- Usare un **API Gateway** con routing dinamico per indirizzare le richieste al target corretto
- Implementare **feature flag** (LaunchDarkly, ConfigCat) per controllare il routing per utente/percentuale
- Estrarre i dati con attenzione: condividere il database solo temporaneamente, poi separare
- Parallelizzare le estrazioni tra team diversi per accelerare la migrazione
- Automatizzare i test di integrazione che verificano il corretto routing tra monolite e servizi
- Comunicare il progresso della migrazione a tutti gli stakeholder

## Errori comuni

- **Big bang rewrite**: tentare di riscrivere tutto il monolite in una volta — il rischio e altissimo
- **Estrarre funzionalita troppo accoppiate**: tentare di estrarre moduli che condividono profondamente dati e logica con il monolite
- **Mancanza di routing dinamico**: un router statico richiede deploy per cambiare destinazione
- **Non ritirare il monolite**: lasciare il monolite in esecuzione anche dopo la migrazione completa, accumulando costi e confusione
- **Feature flag non rimossi**: lasciare feature flag nel codice dopo la migrazione completa
- **Ignorare la migrazione dei dati**: estrarre un servizio senza pianificare come migrare i dati esistenti
- **Troppa velocita**: estrarre troppe funzionalita contemporaneamente, perdendo il controllo della qualita

## Esempi

### Buon esempio — Migrazione incrementale con router dinamico

```typescript
// ── Router: indirizza richieste al monolite o al nuovo servizio ──
import express from 'express';
import { createProxyMiddleware } from 'http-proxy-middleware';
import { FeatureFlagService } from './services/FeatureFlagService';

const router = express.Router();

// Monolite legacy
const MONOLITH_URL = 'http://legacy-monolith:8080';

// Nuovi servizi
const SERVICE_URLS = {
  products: 'http://product-service:3001',
  users: 'http://user-service:3002',
  orders: 'http://order-service:3003',
};

// Middleware di routing dinamico basato su feature flag
router.use('/api/v1/products', async (req, res, next) => {
  // Verifica se la funzionalita "products" e stata migrata
  const useNewService = await FeatureFlagService.isEnabled('strangler.products', {
    userId: req.headers['x-user-id'] as string,
    ip: req.ip,
  });

  const target = useNewService ? SERVICE_URLS.products : MONOLITH_URL;
  console.log(`[Router] products → ${useNewService ? 'NEW SERVICE' : 'MONOLITH'}`);

  createProxyMiddleware({ target, changeOrigin: true })(req, res, next);
});

router.use('/api/v1/orders', async (req, res, next) => {
  const useNewService = await FeatureFlagService.isEnabled('strangler.orders', {
    userId: req.headers['x-user-id'] as string,
    ip: req.ip,
  });

  const target = useNewService ? SERVICE_URLS.orders : MONOLITH_URL;
  console.log(`[Router] orders → ${useNewService ? 'NEW SERVICE' : 'MONOLITH'}`);

  createProxyMiddleware({ target, changeOrigin: true })(req, res, next);
});

// Funzionalita non ancora migrata → va al monolite
router.use('/api/v1/inventory', createProxyMiddleware({
  target: MONOLITH_URL,
  changeOrigin: true,
}));

// Nuova funzionalita sviluppata direttamente come microservizio
router.use('/api/v2/recommendations', createProxyMiddleware({
  target: 'http://recommendation-service:3004',
  changeOrigin: true,
}));

export { router };
```

```typescript
// ── FeatureFlagService: decide il routing basato su rollout graduale ──
class FeatureFlagService {
  static async isEnabled(
    flag: string,
    context: { userId?: string; ip?: string }
  ): Promise<boolean> {
    // Esempio: rollout al 10% degli utenti per test
    const rolloutPercentage = 10; // Configurabile
    const hash = this.hash(`${flag}:${context.userId ?? context.ip}`);
    return hash % 100 < rolloutPercentage;
  }

  private static hash(value: string): number {
    let hash = 0;
    for (let i = 0; i < value.length; i++) {
      hash = ((hash << 5) - hash) + value.charCodeAt(i);
      hash |= 0;
    }
    return Math.abs(hash);
  }

  // Abilita gradualmente: 10% → 50% → 100%
  // Quando al 100%, la feature e considerata migrata
  static async setRollout(flag: string, percentage: number): Promise<void> {
    console.log(`[FeatureFlag] ${flag} rollout set to ${percentage}%`);
  }
}
```

Spiegazione: Il router usa feature flag per decidere se inviare una richiesta al monolite o al nuovo servizio. Il rollout e graduale — inizia con una percentuale bassa di utenti (10%) e aumenta man mano che il servizio viene validato. Le nuove funzionalita (come `/api/v2/recommendations`) vengono sviluppate direttamente come microservizi, aggirando completamente il monolite.

### Cattivo esempio — Big bang rewrite (anti-pattern)

```typescript
// CATTIVO: big bang rewrite — si riscrive tutto in una volta
// File: legacy-migration-plan.md (documento di pianificazione)

// 📋 PIANO DI MIGRAZIONE (6 mesi)
// 1. Riscrivere TUTTO il monolite in TypeScript + microservizi
// 2. 5 team lavorano su 5 moduli contemporaneamente
// 3. Dopo 6 mesi, si butta giu il monolite e si accende il nuovo sistema

// ⚠️ NESSUNA STRATEGIA DI ROLLBACK
// ⚠️ NESSUNA COESISTENZA
// ⚠️ NESSUNA VALIDAZIONE INCREMENTALE

// Dopo 6 mesi...
console.log('🚀 Cutover day: spegniamo il monolite e accendiamo il nuovo sistema');

// ERRORE: se un servizio fallisce, non c'e modo di tornare indietro
// Il monolite e stato cancellato o e incompatibile
// Tutti i client sono stati reindirizzati al nuovo sistema
// Qualsiasi bug/blocco blocca TUTTO il business

// Esempio di problemi reali in big bang rewrite:
const NEW_SYSTEM_ISSUES = [
  'API contracts diversi dal monolite originale',
  'Dati non migrati correttamente (mancano 3 anni di storico)',
  'Timeout e performance peggiori del monolite',
  'Bug nel nuovo sistema di autenticazione — nessun utente riesce a fare login',
  'Nessuna possibilita di ritorno — il monolite e stato rimosso',
];
```

Spiegazione: Il big bang rewrite e esattamente cio che lo Strangler Fig Pattern cerca di evitare. In questo esempio, 5 team riscrivono tutto in parallelo per 6 mesi senza rilasciare valore intermedio. Il cutover e un evento ad altissimo rischio — se qualcosa va storto, l'intera applicazione e down. Con lo Strangler Fig, ogni modulo viene migrato e validato singolarmente, con rollback sempre possibile.

## Checklist

- [ ] Esiste una lista prioritaria delle funzionalita da strangolare (quick wins first)?
- [ ] Il router e configurato per instradare dinamicamente tra monolite e nuovi servizi?
- [ ] Ogni funzionalita migrata ha un piano di rollback?
- [ ] Le nuove funzionalita vengono sviluppate come microservizi (non aggiunte al monolite)?
- [ ] I dati sono migrati con un piano chiaro (database separato vs condiviso)?
- [ ] E` stato definito il criterio per considerare una funzionalita "completamente migrata"?
- [ ] Il monolite verra ritirato dopo la migrazione completa?
- [ ] I feature flag vengono rimossi dopo la migrazione completa?
- [ ] Il team ha un piano di comunicazione sull'avanzamento della migrazione?

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | strangler-fig incapsula una responsabilità infrastrutturale specifica |
| [[circuit-breaker|Circuit Breaker]] | RELATED_TO | circuit-breaker e strangler-fig sono pattern infrastrutturali per microservizi |
| [[service-discovery|Service Discovery]] | RELATED_TO | service-discovery e strangler-fig sono pattern infrastrutturali per microservizi |
| [[api-gateway|API Gateway]] | RELATED_TO | api-gateway e strangler-fig sono pattern infrastrutturali per microservizi |
| [Microservice Architecture](../architecture/microservice-architecture.md) | implementa | Lo Strangler Fig realizza la migrazione verso i microservizi |
| [API Gateway](../patterns/api-gateway.md) | utilizza | API Gateway e il router ideale per lo Strangler Fig |
| [Service Discovery](../patterns/service-discovery.md) | utilizza | Dopo la migrazione, i servizi usano Service Discovery |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Microservices Patterns (C. Richardson) | 2 | 41-78 | Decomposition patterns — Strangler Fig |
| Microservices Patterns (C. Richardson) | 2 | 73-78 | Strategia di migrazione incrementale |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
