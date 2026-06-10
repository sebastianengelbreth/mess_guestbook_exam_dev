# Guestbook project — concept map

Read relevant source files before quizzing or teaching. This map lists *relationships* to probe, not code to recite.

## Request flow (production)

```
Browser → Nginx :8000 → Flask :5000 → PostgreSQL
```

- **Nginx** (`nginx/nginx.conf`): reverse proxy; only public entry point. Forwards `/` to `app:5000` on `webnet`.
- **Flask** (`app/app.py`): HTTP logic, templates, DB pool. Reads DB credentials from environment (set by compose).
- **PostgreSQL**: persistent storage. Not on `webnet` — only `app` reaches it via `dbnet` (network isolation).

## Docker Compose (`docker-compose.yml`)

| Concept | Relationship |
|---------|--------------|
| `env-dev` | Injected into `db` and `app`; supplies `RTE`, `PG*` credentials |
| `pgdata` volume | DB data survives `docker compose down` (without `-v`) |
| `./dbfiles` mount | Provisioning SQL available inside containers |
| `webnet` / `dbnet` | Segregation: nginx↔app vs app↔db |
| `depends_on` | Startup order; not the same as "ready" (CI uses healthcheck for that) |
| Port `8000:80` | Host access to nginx only |

## Single image, three modes (`entrypoint.sh` + `RTE`)

| RTE | What happens | Why |
|-----|--------------|-----|
| `dev` | `uv run python app/app.py` | Fast local development |
| `test` | provision → seed → gunicorn → wait health → pytest via nginx | CI integration test of full stack |
| prod (`*`) | `uv run gunicorn …` | Production WSGI server |

Key relationships:
- Same **Dockerfile** builds one image; **entrypoint** decides behavior via `RTE`
- Test mode uses **curl** + `wait_for_url` because compose `depends_on` does not guarantee app/nginx readiness
- `BASE_URL=http://nginx` makes runtime tests hit the proxy, not Flask directly

## CI/CD (`.gitlab-ci.yml`)

```
push → static (lint/audit) → build+test (image) → deploy (main only)
```

| Stage | Purpose | Project tie-in |
|-------|---------|----------------|
| static | Quality gate before build | yamllint, shellcheck on entrypoint, black/ruff, pip-audit |
| build | `docker build`, `docker-compose.ci.yml` test, push registry | `RTE=test`, `--abort-on-container-exit`, `--exit-code-from app` |
| deploy | SSH to VPS, pull image, restart | GitLab registry auth, key-based SSH, only on `main` |

Relationships to explain:
- Static tests = cheap failures early; integration test = expensive but validates real wiring
- `docker login --password-stdin` avoids password in shell history
- `docker build --pull` refreshes base image layers
- Deploy reuses same compose file as dev but pulls pre-built image from registry

## Testing strategy

| Type | File | What it proves |
|------|------|----------------|
| Smoke/unit | `test_unit_smoke.py` | Flask validation logic in-process, no DB |
| Runtime/integration | `test_runtime_http.py` | Full path: nginx → flask → db |

Why both: unit tests are fast and isolate logic; integration tests catch misconfigured networks, proxy, or DB wiring.

## Git workflow

- GitHub Flow: feature branches → MR → review → merge to `main`
- `main` always deployable; pipeline deploys only from `main`
- Commits/MRs should trace to requirements/tickets (exam topic: Requirement Spec ↔ VCS)

## Concept clusters (cross-topic)

Use these as quiz/teach themes:

1. **Configuration chain:** `env-dev` → compose `env_file` → container env → Flask/psql/entrypoint
2. **Persistence:** volumes (`pgdata`) vs ephemeral container filesystem
3. **Security:** dbnet isolation, registry/SSH secrets in CI variables, no direct DB exposure
4. **Build vs run:** Dockerfile layers/image vs `docker compose up` containers
5. **Dev vs CI vs prod:** same image, different `RTE` and compose files (`docker-compose.ci.yml`)

## Exam-prep questions with strong project ties

Q6 (SSH port forwarding), Q7 (gunicorn), Q17/Q54 (integration tests), Q27/Q37/Q50 (CI commands), Q33/Q58 (git), Q15/Q25/Q26 (Docker), Q28 (curl/health), Q34 (env vars), Q22 (shellcheck on entrypoint)
