# EK Development Environments – Exam Prep

Example exam questions grouped by topic (source: Henrik Strøm).

## Start a session (new chat)

In a **new Cursor chat**, invoke one of these skills with `@`:

| Goal | Skill |
|------|-------|
| Quiz me on the **project** (exam part 1) | `@exam-quiz-project` |
| Teach me the **project** (exam part 1) | `@exam-teach-project` |
| Quiz me on **general** topics (exam part 2) | `@exam-quiz-general` |
| Teach me **general** topics (exam part 2) | `@exam-teach-general` |

You can also write e.g. `@exam-quiz-project start` or `@exam-teach-general topic: docker`.

Skills live in `.cursor/skills/`. They follow Henrik's guidance: concepts and relationships, not syntax or line-by-line code.

| Topic | Questions | File |
|-------|-----------|------|
| Shell & scripting | 15 | [shell-and-scripting.md](shell-and-scripting.md) |
| SSH & remote access | 6 | [ssh-and-remote-access.md](ssh-and-remote-access.md) |
| Git, versioning & CI/CD | 9 | [git-version-control-and-cicd.md](git-version-control-and-cicd.md) |
| Docker & containers | 6 | [docker-and-containers.md](docker-and-containers.md) |
| Networking, DNS & TLS | 5 | [networking-dns-and-tls.md](networking-dns-and-tls.md) |
| Requirements engineering | 6 | [requirements-engineering.md](requirements-engineering.md) |
| Testing & code quality | 4 | [testing-and-code-quality.md](testing-and-code-quality.md) |
| Linux & system administration | 7 | [linux-and-system-administration.md](linux-and-system-administration.md) |
| Storage & infrastructure | 1 | [storage-and-infrastructure.md](storage-and-infrastructure.md) |

**Total: 59 questions** (some topics overlap conceptually; each question appears in exactly one file.)

## Project-specific questions

These tie directly to your guestbook exam project — worth reviewing against this repo:

- **Q6** — SSH port forwarding for `dev-vps` → see SSH topic
- **Q7** — `uv run gunicorn … &` → see Docker topic (also relates to `entrypoint.sh`, `Dockerfile`)
- **Q17, Q54** — integration tests → see `tests/test_runtime_http.py`, `.gitlab-ci.yml`
- **Q27, Q37, Q50** — CI commands → see `.gitlab-ci.yml`, `docker-compose.ci.yml`
- **Q33, Q58** — git workflow → your GitLab setup and branch strategy
