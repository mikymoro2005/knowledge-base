# Infrastructure as Code

> **Categoria**: methodology
> **Priorita**: CRITICAL
> **ID Grafo**: `infrastructure-as-code`

---

## Descrizione

Infrastructure as Code (IaC) e la pratica di provisioning e configurazione dell'infrastruttura attraverso script e definizioni versionate, invece di processi manuali. Strumenti come Terraform, Ansible, Docker Compose e CloudFormation permettono di descrivere l'infrastruttura desiderata in file dichiarativi o imperativi. Gli ambienti diventano completamente riproducibili, eliminando la deriva di configurazione (configuration drift). Il principio fondamentale e "push-button environment creation": un ambiente identico puo essere creato con un singolo comando. IaC e prerequisito essenziale per pratiche come Continuous Delivery, Blue-Green Deployment e ambienti effimeri.

## Quando usarlo

- In ogni progetto che richiede ambienti multipli (dev, staging, QA, produzione) da mantenere allineati
- Quando si vuole eliminare la deriva di configurazione tra ambienti
- Per team DevOps che praticano Continuous Delivery e deployment automatizzato
- In contesti cloud-native dove l'infrastruttura e effimera e dinamica
- Per garantire riproducibilita completa dell'infrastruttura in caso di disaster recovery
- Quando il provisioning manuale richiede troppo tempo e introduce errori umani

## Quando NON usarlo

- In progetti con infrastruttura fisica non virtualizzabile (es. hardware specializzato)
- In ambienti dove i provider IaC non sono supportati o approvati dalla sicurezza
- Per team senza competenze di scripting e automazione, che potrebbero introdurre piu errori di quanti ne risolvano
- In contesti con requisiti normativi che richiedono provisioning manuale certificato
- Per prototipi monouso dove il tempo di creazione dell'infrastruttura supera la vita del progetto
- Quando il costo di mantenere il codice IaC supera il beneficio dell'automazione

## Vantaggi

- Riproducibilita: stesso identico ambiente ogni volta, senza derive di configurazione
- Velocita: provisioning in minuti invece che giorni
- Versionamento: ogni modifica all'infrastruttura e tracciata nel repository
- Automazione: integrazione con pipeline CI/CD per provisioning automatico
- Disaster recovery: l'intera infrastruttura puo essere ricreata da zero
- Consistenza: eliminazione delle differenze "funziona su dev ma non in produzione"
- Documentazione vivente: il codice IaC descrive esattamente l'infrastruttura

## Svantaggi

- Curva di apprendimento per strumenti e linguaggi di IaC (HCL, YAML, DSL specifici)
- Complessita di debug: errori di provisioning possono essere difficili da diagnosticare
- Rischio di esposizione di segreti: credenziali e chiavi possono finire nei file IaC
- Stato condiviso: strumenti come Terraform richiedono gestione dello stato (state files)
- Costo di sviluppo iniziale per scrivere e testare il codice IaC
- Dipendenza dal provider: cambiare cloud provider richiede riscrittura del codice IaC

## Regole

1. Tutta l'infrastruttura deve essere definita come codice versionato nel repository
2. Le modifiche all'infrastruttura devono passare attraverso code review come il codice applicativo
3. I segreti non devono mai essere hard-coded nei file IaC (usare vault o variabili d'ambiente)
4. Un ambiente identico deve poter essere creato da zero con un singolo comando
5. L'infrastruttura deve essere immutabile: si sostituiscono le risorse, non si modificano

## Best Practices

- Separare il codice IaC per ambiente usando directory o workspace (dev, staging, prod)
- Usare moduli riusabili per componenti comuni (VPC, database, load balancer)
- Implementare drift detection per rilevare modifiche manuali all'infrastruttura
- Testare il codice IaC con strumenti come Terratest o InSpec
- Bloccare le versioni dei provider e dei moduli per garantire riproducibilita
- Eseguire plan/dry-run prima di apply per verificare le modifiche
- Gestire lo stato di Terraform in remote backend (S3, GCS, Terraform Cloud)

## Errori comuni

- Modificare manualmente l'infrastruttura (console cloud) senza aggiornare il codice IaC
- Hard-codare segreti e credenziali nei file IaC
- Non gestire correttamente lo stato condiviso di Terraform, causando conflitti
- Definire l'infrastruttura con dettagli insufficienti, lasciando spazio a interpretazioni
- Non testare il codice IaC e scoprire errori solo al momento del provisioning
- Usare tag di versione non concreti (es. "latest") per moduli e provider

## Esempi

### ✅ Buon esempio

```hcl
# terraform/main.tf - Infrastruttura definita come codice con moduli e variabili
terraform {
  backend "s3" {
    bucket = "myapp-terraform-state"
    key    = "production/terraform.tfstate"
    region = "us-east-1"
  }
}

module "vpc" {
  source = "./modules/vpc"
  environment = var.environment
  cidr_block  = var.vpc_cidr
}

module "web_app" {
  source = "./modules/web-app"
  environment    = var.environment
  instance_count = var.instance_count
  vpc_id         = module.vpc.vpc_id

  # Configurazioni ambiente-specifiche iniettate all'esterno
  db_url     = var.db_url
  log_level  = var.log_level
}
```

Codice IaC modulare con backend remoto per lo stato, variabili per configurazioni ambiente-specifiche e moduli riusabili. L'ambiente puo essere creato con un singolo `terraform apply`.

### ❌ Cattivo esempio

```hcl
# terraform/main.tf - Configurazione con segreti hard-coded e nessun modulo
resource "aws_instance" "web" {
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = "t2.micro"

  user_data = <<-EOF
    export DB_URL="jdbc:postgresql://prod-db:5432/mydb"
    export DB_USERNAME="admin"
    export DB_PASSWORD="password123"  # Segreto in chiaro!
  EOF

  tags = {
    Name = "web-server"
  }
}

resource "aws_db_instance" "db" {
  engine  = "postgres"
  port    = 5432
  storage = 100
  username = "admin"
  password = "password123"  # Stesso segreto duplicato!
}
```

Codice IaC con segreti hard-coded, risorse monolitiche senza moduli e configurazioni non estraibili. Le password sono esposte nel repository e non possono essere rotate senza modificare il codice.

## Checklist

- [ ] Tutta l'infrastruttura e definita come codice versionato nel repository
- [ ] I segreti sono gestiti tramite vault esterno (AWS Secrets Manager, Vault, etc.)
- [ ] Il codice IaC e stato testato in un ambiente di sviluppo isolato
- [ ] Lo stato di Terraform e archiviato in un remote backend con locking
- [ ] I moduli IaC sono riusabili e parametrizzati con variabili
- [ ] Le modifiche IaC passano attraverso code review
- [ ] Esiste un ambiente di staging identico alla produzione per validare le modifiche
- [ ] Il disaster recovery e stato testato creando un ambiente da zero

## Collegamenti

| Concetto | Relazione | Descrizione |
|----------|-----------|-------------|
| [Configuration Management](configuration-management.md) | estende | IaC e un'applicazione specifica del configuration management |
| [Deployment Pipeline](deployment-pipeline.md) | prerequisite | IaC definisce gli ambienti in cui la pipeline deploya |
| [Blue-Green Deployment](blue-green-deployment.md) | prerequisite | IaC abilita la creazione degli ambienti duplicati per Blue-Green |
| [Zero-Downtime Deployment](zero-downtime-deployment.md) | prerequisite | IaC permette la creazione e gestione di ambienti per deploy senza downtime |

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Continuous Delivery (Humble & Farley, 2010) | 2 | p. 31-56 | Principi di configuration management e automazione dell'infrastruttura |
| Continuous Delivery (Humble & Farley, 2010) | 8 | p. 181-210 | Gestione degli ambienti e provisioning automatizzato |
| Continuous Delivery (Humble & Farley, 2010) | 9 | p. 211-240 | Gestione della configurazione e dipendenze dell'infrastruttura |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
