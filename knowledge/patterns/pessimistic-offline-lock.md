---
dg-publish: true
graph-id: "pessimistic-offline-lock"
category: "patterns"
tags: [patterns]
created: 2026-06-29
---

# Pessimistic Offline Lock

> **Categoria**: patterns
> **Priorità**: HIGH
> **ID Grafo**: `pessimistic-offline-lock`

---

## Descrizione

Prevent conflicts by locking record when loaded until transaction completes. Traditional locking. Guarantees no conflicts. Risk: forgotten locks, deadlocks. Use when high conflict probability.

## Quando usarlo

See .md

## Quando NON usarlo

See .md

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```java
@Service
public class SeatReservationService {
    @Transactional
    public Reservation reserveSeat(Long eventId, String seatNumber, Long userId) {
        // SELECT ... FOR UPDATE -> lock pessimistico
        Seat seat = seatRepo.findByIdWithLock(eventId, seatNumber);
        if (seat.isReserved()) throw new SeatAlreadyReservedException();
        seat.reserve(userId);
        return reservationRepo.save(new Reservation(eventId, seatNumber, userId));
    }
}

@Repository
public interface SeatRepository extends JpaRepository<Seat, Long> {
    @Lock(LockModeType.PESSIMISTIC_WRITE)
    @Query("SELECT s FROM Seat s WHERE s.eventId = :eid AND s.seatNumber = :sn")
    Seat findByIdWithLock(@Param("eid") Long eventId, @Param("sn") String seatNumber);
}
```

### ❌ Cattivo esempio

```java
// CATTIVO: lock tenuto durante chiamate esterne -> sistema bloccato
@Service
public class BadReservationService {
    @Transactional(timeout = 300) // 5 minuti con lock!
    public void reserveWithExternalCall(Long eid, String seat, Long uid) {
        Seat s = seatRepo.findByIdWithLock(eid, seat); // lock!
        boolean ok = externalIdentityService.verifyUser(uid); // 3 secondi con lock!
        sendEmailToUser(uid, "Verifica..."); // altri 2 secondi con lock!
        s.reserve(uid); // Tutti gli altri utenti bloccati per 5 secondi
    }
}
```


## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[single-responsibility-principle|Single Responsibility Principle]] | IMPLEMENTS | Pessimistic Offline Lock incapsula la logica di lock preventivo per gestire conflitti |
| [[concurrency|Concurrency]] | RELATED_TO | Pessimistic Offline Lock previene conflitti di concorrenza bloccando le risorse |
| [[optimistic-offline-lock|Optimistic Offline Lock]] | ALTERNATIVE_TO | Pessimistic lock blocca prima di accedere; Optimistic lock verifica conflitti solo al commit |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| PoEAA (Fowler) |  | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
