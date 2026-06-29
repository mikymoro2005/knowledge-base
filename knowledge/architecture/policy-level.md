---
dg-publish: true
graph-id: "policy-level"
category: "architecture"
tags: [architecture, clean-architecture]
created: 2026-06-29
---

# Policy and Level

> **Categoria**: architecture
> **Priorità**: HIGH
> **ID Grafo**: `policy-level`

---

## Descrizione

Policy and Level is a design principle that organizes software components by the level of policy they represent. Policies are grouped into components based on how they change (SRP, CCP). Higher-level policies are farthest from inputs and outputs — they change less frequently and for more important reasons. Lower-level policies are closest to I/O — they change frequently, with urgency, for less important reasons. All source code dependencies must point toward higher-level policies using the Central Transform pattern.

## Quando usarlo

- When designing component boundaries in a layered or clean architecture
- When deciding how to group classes into modules/components
- When managing dependencies between components to ensure stable direction
- When the system has clear stratification of policies (strategic vs. tactical decisions)
- When the goal is to protect high-value business rules from volatile infrastructure changes

## Quando NON usarlo

- For simple, flat applications with no meaningful policy stratification
- When the entire application is a single policy level (e.g., a simple data transformation pipeline)
- When premature stratification would create unnecessary component boundaries
- When the application is a prototype or throwaway code
- When the team would benefit more from simpler dependency management approaches

## Vantaggi

- Protects high-value, stable business rules from volatile, low-level changes
- Makes dependency direction explicit and enforceable (all arrows point inward/upward)
- Groups components by change reason (Common Closure Principle) — things that change together stay together
- Enables independent deployability — higher-level components don't break when lower-level ones change
- Provides a clear principle for deciding where each piece of code belongs
- Reduces the impact of changes — changing a low-level detail doesn't trigger recompilation of high-level policy

## Svantaggi

- Requires careful thought to determine the correct level of each component
- May lead to over-engineering if applied too aggressively to simple systems
- The Central Transform pattern adds indirection at the boundary between high and low policy
- Can create a large number of small components if each level is extracted separately
- Not all code naturally fits into a clear policy hierarchy

## Regole

1. Higher-level policies are those farthest from inputs and outputs (I/O)
2. Lower-level policies are those closest to inputs and outputs (I/O)
3. All source code dependencies must point toward higher-level policies
4. Policies at the same level should be grouped by change reason (CCP — Common Closure Principle)
5. The Central Transform pattern separates high-level policies from low-level policies at the boundary
6. A component's level is determined by how far it is from the system's inputs and outputs

## Best Practices

- Place strategic business rules in the highest-level components (farthest from I/O)
- Place I/O handling, data formatting, and protocol translation in the lowest-level components
- Use the Central Transform pattern to mediate between high and low policy components
- Apply the Common Closure Principle: group classes that change for the same reason into the same component
- Measure level by distance from inputs/outputs — the further, the higher the level
- Use dependency inversion when a low-level component must call a high-level component (define an interface in the high-level component, implement in the low-level)

## Errori comuni

- Placing I/O handling code in high-level policy components (violating the level principle)
- Having high-level components depend on low-level components (reverse dependency direction)
- Mixing policies of different levels in the same component without clear boundaries
- Creating circular dependencies between components at different policy levels
- Assuming all code in a "service layer" is the same policy level
- Neglecting the Central Transform and letting high-level components directly reference low-level I/O types

## Esempi

### ✅ Buon esempio

```java
// ============ HIGH-LEVEL POLICY (far from I/O) ============
// This component knows nothing about input sources or output destinations.
// It changes only when business rules change — rarely, for important reasons.

package com.company.payroll.policy;

public class PayrollCalculator {
    private final TaxPolicy taxPolicy;
    private final BenefitPolicy benefitPolicy;

    public PayrollCalculator(TaxPolicy taxPolicy, BenefitPolicy benefitPolicy) {
        this.taxPolicy = taxPolicy;
        this.benefitPolicy = benefitPolicy;
    }

    public Paycheck calculate(Employee employee, TimePeriod period) {
        Money grossPay = employee.calculateGrossPay(period);
        Money taxes = taxPolicy.calculateWithholding(grossPay, employee);
        Money benefits = benefitPolicy.calculateDeductions(grossPay, employee);
        Money netPay = grossPay.subtract(taxes).subtract(benefits);
        return new Paycheck(employee.getId(), period, grossPay, netPay, taxes, benefits);
    }
}

// ============ CENTRAL TRANSFORM (boundary between high and low policy) ============
// Mediates between high-level policy components and low-level I/O components.
// The high-level side uses domain objects; the low-level side uses I/O formats.

package com.company.payroll.transform;

public class PayrollTransform {
    public static PayrollRequest toDomain(ImportFileRow row) {
        // Transform from low-level I/O format to high-level domain
        return new PayrollRequest(row.getEmployeeId(), new TimePeriod(
            LocalDate.parse(row.getPeriodStart()),
            LocalDate.parse(row.getPeriodEnd())
        ));
    }

    public static ExportRow toExportRow(Paycheck paycheck) {
        // Transform from high-level domain to low-level output format
        return new ExportRow(
            paycheck.getEmployeeId(),
            paycheck.getPeriod().toString(),
            paycheck.getNetPay().getAmount()
        );
    }
}

// ============ LOW-LEVEL POLICY (close to I/O) ============
// This component handles file I/O. It changes when the import/export format changes —
// frequently, for less important reasons.

package com.company.payroll.io;

public class CsvPayrollFileProcessor {
    public void processFile(File inputFile, File outputFile) {
        List<ImportFileRow> rows = readCsv(inputFile);
        for (ImportFileRow row : rows) {
            // Transform from low-level I/O to high-level domain
            PayrollRequest request = PayrollTransform.toDomain(row);
            // Call high-level policy
            Paycheck paycheck = payrollCalculator.calculate(
                employeeRepository.findById(request.getEmployeeId()),
                request.getPeriod()
            );
            // Transform back and write
            ExportRow exportRow = PayrollTransform.toExportRow(paycheck);
            writeCsv(outputFile, exportRow);
        }
    }
}
```

Spiegazione: PayrollCalculator (alta policy) non sa nulla di file CSV, formati di import/export, o I/O. PayrollTransform funge da Central Transform, convertendo tra formati I/O e oggetti di dominio. CsvPayrollFileProcessor (bassa policy) gestisce I/O e chiama la policy alta attraverso il trasformatore. Le dipendenze vanno dal basso (CsvPayrollFileProcessor) verso l'alto (PayrollCalculator, PayrollTransform).

### ❌ Cattivo esempio

```java
// ERRORE: Alta policy dipende da bassa policy — dipendenza nella direzione sbagliata

// Package di basso livello (I/O)
package com.company.payroll.io;

public class ImportFileRow {
    public String employeeId;
    public String periodStart;
    public String periodEnd;
}

// Package di alto livello (business rules)
package com.company.payroll.policy;

import com.company.payroll.io.ImportFileRow;  // VIOLAZIONE: alta policy dipende da bassa policy

public class PayrollCalculator {
    public Paycheck calculate(ImportFileRow row) {  // Dipende da formato I/O!
        // ... business logic mescolata con formato di input
        LocalDate start = LocalDate.parse(row.periodStart);
        LocalDate end = LocalDate.parse(row.periodEnd);
        // ...
    }
}
```

Spiegazione: PayrollCalculator (alta policy, business logic) dipende da ImportFileRow (bassa policy, formato I/O). Questo viola il principio del Policy Level — le dipendenze vanno dalle componenti di basso livello verso quelle di alto livello. Se il formato del file CSV cambia, la business logic deve cambiare. Inoltre, la business logic non può essere testata senza creare ImportFileRow, che è un dettaglio del formato di input.

## Checklist

- [ ] High-level policy components have no imports from low-level I/O components
- [ ] All dependencies point toward higher-level components (check each component's imports)
- [ ] Components are grouped by change reason (Common Closure Principle)
- [ ] A Central Transform mediates between high-level policy and low-level I/O
- [ ] Changing a database, file format, or web framework does not affect high-level policy components
- [ ] High-level policy can be tested without any low-level I/O infrastructure
- [ ] No circular dependencies exist between components at different policy levels

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [[clean-architecture|Clean Architecture]] | implementa | Policy Level è il principio che determina la stratificazione dei cerchi |
| [[entities|Entities]] | esempio | Entities hanno il policy level più alto (più lontane da I/O) |
| [[use-cases|Use Cases]] | esempio | Use Cases hanno policy level intermedio |
| [[database-web-details|Database and Web Are Details]] | estende | Database e Web hanno il policy level più basso |
| [[frameworks-are-details|Frameworks Are Details]] | correlato | Framework sono bassa policy — non devono influenzare alta policy |
| [[plugin-architecture|Plugin Architecture]] | implementa | Plugin architecture realizza la separazione per policy level |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Clean Architecture | 19 | p. 177 | Definizione di Policy e Level |
| Clean Architecture | 19 | p. 179 | Tutte le dipendenze devono puntare verso policy di livello più alto |
| Clean Architecture | 19 | p. 180 | Schema Central Transform |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1.0*
