# Lab 9 Git : Maîtriser la création d'images Docker avec Dockerfile

Dépôt : `https://github.com/lahsainiyassine/lab9-git`

Application Python Flask (`application.py`, routes `/` et `/health`) packagée avec `Dockerfile` optimisé (ordre des couches pour le cache pip, suppression du cache) et `.dockerignore`.

## Commandes principales

```bash
docker build -t ma-application:1.0 .
docker run -d -p 8080:5000 --name mon-conteneur ma-application:1.0
```

## Captures d'écran d'exécution

### 1. Vérification de l'application Flask (`/` et `/health`)
![Vérification de l'application Flask (`/` et `/health`)](screenshots/01-app-flask-routes.png)

### 2. `Dockerfile` optimisé et `.dockerignore`
![`Dockerfile` optimisé et `.dockerignore`](screenshots/02-dockerfile-optimise.png)

### 3. Workflow `docker build`, `tag`, `run` et optimisation multi-stage
![Workflow `docker build`, `tag`, `run` et optimisation multi-stage](screenshots/03-build-tag-et-logs.png)
