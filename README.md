# Guestbook Exam

En guestbook-webapplikation bygget af gruppe MESS (Marcus, Ester, Sara, Sebastian) som eksamensprojekt i DEV-E kurset

Projektet demonstrerer et komplet udviklingsmiljø med versionsstyring, Software Quality Assurance, containerisering og CI/CD med automatisk deployment til en VPS.

---

## Gruppemedlemmer

| Sara Meisner
| Ester Piazza
| Marcus Brumfield
| Sebastian Engelbreth

---

## Stack

- **Nginx** — modtager requests fra brugeren og sender dem videre til Flask
- **Flask** — kører applikationskoden og taler med databasen
- **PostgreSQL** — gemmer beskeder
- **Docker Compose** — starter hele systemet med én kommando
- **GitLab CI/CD** — tester og deployer koden automatisk ved hvert push

---

## Systemarkitektur

Applikationen er bygget som en tre-lags webapplikation:

```
Browser
  ↓
Nginx (port 8000) — modtager requests og videresender til Flask
  ↓
Flask (port 5000) — håndterer logik og forespørger databasen
  ↓
PostgreSQL (port 5432) — gemmer data permanent
```

Nginx og Flask kommunikerer via `webnet` netværket. Flask og PostgreSQL kommunikerer via `dbnet` netværket. PostgreSQL er ikke tilgængelig direkte fra Nginx eller internet — det er en bevidst sikkerhedsbeslutning

---

## Kom i gang

Klon projektet:

```bash
git clone git@gitlab.com:sarameisner/mess_guestbook_exam.git
cd mess_guestbook_exam
```

Start hele systemet:

```bash
docker compose up -d
```

Provision databasen første gang — dette skal kun gøres én gang:

```bash
docker compose exec db psql -U pguser -d pgdb -f /dbfiles/provisioning.sql
```

Fyld databasen med testdata:

```bash
docker compose exec app uv run python scripts/seed_db.py
```

Stop systemet:

```bash
docker compose down
```

---

## Endpoints

| Method | URL           | Beskrivelse                      |
| ------ | ------------- | -------------------------------- |
| GET    | /             | Vis alle beskeder i guestbooken  |
| POST   | /             | Tilføj en ny besked              |
| DELETE | /entry/\<id\> | Slet en besked med det givne id  |
| GET    | /health       | Tjek om Flask og databasen kører |

---

## Tests

Vi har to typer tests:

**Smoke tests** (`tests/test_unit_smoke.py`) — bruger Flasks `test_client` in-process. Tester validering (400 ved tomme felter) og at uønskede HTTP-metoder på `/` giver 405. Disse tests rammer ikke databasen.

**Runtime tests** (`tests/test_runtime_http.py`) — sender HTTP-requests via Nginx (`BASE_URL=http://nginx`) og verificerer GET `/`, POST `/` og GET `/health` mod hele stacken (Nginx, Flask, PostgreSQL).

Kør hele testsuiten lokalt på samme måde som CI:

```bash
docker build -t test-image .
docker compose -f docker-compose.ci.yml up --abort-on-container-exit --exit-code-from app
docker compose -f docker-compose.ci.yml down -v
```

`entrypoint.sh` provisionerer databasen, seeder testdata, starter Gunicorn og venter på at app og Nginx er klar, før pytest kører.

Generer en testrapport (pytest med coverage til fil):

```bash
sh scripts/generate_test_report.sh
```

---

## CI/CD Pipeline

Pipelinen kører automatisk ved hvert push til GitLab. Tre stages kører sekventielt; jobs i samme stage kan køre parallelt. Fejler et job, stopper pipelinen.

### Static stage

Fire jobs der typisk kører parallelt:

| Job          | Beskrivelse                                       |
| ------------ | ------------------------------------------------- |
| `yamllint`   | Tjekker at YAML-filer er skrevet korrekt          |
| `shellcheck` | Tjekker at shell-scripts er skrevet korrekt       |
| `pip-audit`  | Scanner Python-pakker for kendte sikkerhedshuller |
| `black`      | Tjekker at Python-koden er formateret korrekt     |

### Build stage

- Bygger Docker-image fra Dockerfile
- Kører unit og runtime tests inde i containerne
- Pusher det færdige image til GitLab Container Registry

### Deploy stage

Kører kun på `main` branch:

- SSH'er ind på produktionsserveren `139.162.155.141`
- Logger ind på GitLab Container Registry
- Henter det nye image med `docker compose pull`
- Genstarter containerne med `docker compose up -d`

### Samlet flow

```
git push
    ↓
Static stage — yamllint, black, pip-audit, shellcheck
    ↓
Build stage — byg image, kør tests, push til registry
    ↓
Deploy stage — SSH til VPS, pull nyt image, genstart containere
```

---

## Git-strategi

Vi bruger **GitHub Flow** som versionsstyringsstrategi:

- `main` er altid stabil og klar til produktion
- Alt nyt arbejde laves på feature branches
- Færdig feature → Merge Request → Code review → Merge til main
- Ingen pusher direkte til main
- Pipelinen deployer kun automatisk når kode merges til main

Dette sikrer at ustabil kode aldrig når produktionsserveren.

---

## Projektstruktur

```
mess_guestbook_exam/
├── app/
│   ├── app.py                      # Flask applikation med endpoints
│   └── templates/
│       └── index.html              # HTML template med Jinja2
├── dbfiles/
│   └── provisioning.sql            # SQL der opretter entries tabellen
├── nginx/
│   └── nginx.conf                  # Nginx reverse proxy konfiguration
├── scripts/
│   ├── generate_test_report.sh     # Genererer testrapport med coverage
│   └── seed_db.py                  # Fylder databasen med testdata
├── tests/
│   ├── test_runtime_http.py        # Runtime tests mod hele systemet via Nginx
│   └── test_unit_smoke.py          # Smoke tests med Flask test_client
├── .gitlab-ci.yml                  # CI/CD pipeline konfiguration
├── .yamllint                       # yamllint konfiguration
├── Dockerfile                      # Bygger Flask applikations-image
├── docker-compose.yml              # Dev/prod: db, app, nginx
├── docker-compose.ci.yml           # CI/test: isoleret stack med healthcheck
├── entrypoint.sh                   # Startscript (RTE: dev, test, prod)
├── env-dev                         # Miljøvariabler til docker-compose.yml
├── env-test                        # Miljøvariabler til test (reference)
└── pyproject.toml                  # Python pakker og konfiguration
```

---

## Miljøvariabler

`docker-compose.yml` læser `env-dev`. CI-test bruger miljøvariabler direkte i `docker-compose.ci.yml`.

| Variabel            | Beskrivelse                                                    |
| ------------------- | -------------------------------------------------------------- |
| `RTE`               | `dev` (Flask dev-server), `test` (pytest-stack), ellers prod (Gunicorn) |
| `PGHOST`            | PostgreSQL host (fx `db`)                                      |
| `PGPORT`            | PostgreSQL port (5432)                                         |
| `PGDATABASE`        | Database navn                                                  |
| `PGUSER`            | Database brugernavn                                            |
| `PGPASSWORD`        | Database password                                              |
| `POSTGRES_DB`       | Database navn i Postgres-containeren                           |
| `POSTGRES_USER`     | Bruger i Postgres-containeren                                  |
| `POSTGRES_PASSWORD` | Password i Postgres-containeren                                |

`env-dev` og `env-test` ligger i repoet til eksamensopsætning. Brug ikke de samme credentials i et rigtigt produktionsmiljø.

---

## Produktion

Applikationen kører på:

```
http://139.162.155.141:8000
```


