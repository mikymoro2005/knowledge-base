---
dg-publish: true
graph-id: "pipeline-as-code"
category: "methodology"
tags: [methodology]
created: 2026-06-29
---

# Pipeline as Code

> **Categoria**: methodology
> **Priorità**: HIGH
> **ID Grafo**: `pipeline-as-code`

---

## Descrizione

Build pipeline defined in code alongside application code. Jenkinsfile, .gitlab-ci.yml, GitHub Actions. Pipeline versioned with app. Same CI/CD for every branch. Easy to reproduce, modify, review.

## Quando usarlo

See .md

## Quando NON usarlo

See .md

## Best Practices

(da completare)

## Esempi

### ✅ Buon esempio

```yaml
# Pipeline as Code: la pipeline e codice versionato, non click nella UI
pipeline {
    agent any
    environment { DOCKER_REGISTRY = 'registry.example.com' }

    stages {
        stage('Build') { steps { sh './gradlew build' } }

        stage('Test') {
            parallel {
                stage('Unit') { steps { sh './gradlew test' } }
                stage('Integration') { steps { sh './gradlew integrationTest' } }
                stage('Lint') { steps { sh './gradlew checkstyleMain' } }
            }
        }

        stage('Deploy Staging') {
            when { branch 'main' }
            steps {
                sh 'docker build -t ${DOCKER_REGISTRY}/app:${BUILD_NUMBER} .'
                sh 'docker push ${DOCKER_REGISTRY}/app:${BUILD_NUMBER}'
                sh 'kubectl set image deployment/app app=${DOCKER_REGISTRY}/app:${BUILD_NUMBER}'
            }
        }
    }

    post {
        failure { slackSend(channel: '#dev-alerts', color: 'danger',
                  message: "Pipeline failed: ${env.JOB_NAME} #${env.BUILD_NUMBER}") }
    }
}
```

### ❌ Cattivo esempio

```yaml
# CATTIVO: pipeline configurata nella UI di Jenkins
# "Fai click qui, poi qui, installa questo plugin..."
# Problemi:
# 1. Non versionata -> se Jenkins muore, la pipeline e persa
# 2. Non reviewabile -> nessuno puo fare code review
# 3. Non riproducibile -> "funzionava sul mio Jenkins"
# 4. Solo Giuseppe sa come funziona, ed e in ferie
```

## Fonti

| Libro | Capitolo | Pagina | Note |
|-------|----------|--------|------|
| Continuous Delivery (Humble & Farley) |  | — |  |

---

*Creato il: 2026-06-29 | Ultimo aggiornamento: 2026-06-29 | Versione: 1*
