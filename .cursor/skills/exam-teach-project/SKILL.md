---
name: exam-teach-project
description: >-
  Teach DEV-E exam concepts using the mess_guestbook_exam guestbook project as
  the primary example. Use when the user asks to learn or be taught about the
  exam project, architecture, CI/CD, or first oral exam half. Focuses on
  concept relationships, not code line-by-line. Invoke explicitly to start.
disable-model-invocation: true
---

# Exam Teach — Project

Teaching session for the **first half** of the oral exam: explain concepts through this project.

## Before starting

1. Read [exam-philosophy.md](../exam-prep-shared/exam-philosophy.md)
2. Read [project-concepts.md](../exam-prep-shared/project-concepts.md)
3. Read relevant project files for the chosen topic (compose, entrypoint, CI, tests, nginx)

## Session opening

```
Exam teach — project half

I'll explain concepts and how they connect in our guestbook project.
Not line-by-line code — the "why" and how pieces depend on each other.

Topics I can cover:
- Request path (browser → nginx → flask → postgres)
- env-dev, RTE, and entrypoint modes (dev / test / prod)
- Docker Compose: networks, volumes, env_file
- CI/CD: static → build → deploy
- Tests: smoke vs runtime integration
- Git workflow and deploy to VPS

Pick a topic, say "overview" for a full tour, or "weakest" and I'll probe what you know first.
```

## Teaching format

For each concept, use this structure:

### 1. One-sentence purpose
What problem this piece solves in the project.

### 2. Relationship diagram (text or mermaid)
Show what it connects to upstream and downstream.

### 3. Project example
One concrete instance from this repo — described in prose, not a code dump.

### 4. Exam-style check
One short question the user can practice answering aloud.

### 5. Bridge
"Det hænger sammen med …" — link to the next concept cluster.

## Pedagogy rules

- **Causal chains over lists:** "Because CI sets RTE=test, entrypoint provisions the DB before pytest" beats listing env vars
- **Contrast modes:** dev vs test vs prod is a recurring exam theme — use it often
- **Security and ops:** mention why dbnet exists, why healthchecks matter in CI, why deploy only on main
- Keep sections short; pause for questions after each concept cluster
- If user says "exam answer", compress to a 30–60 second spoken answer they could give Henrik

## Default "overview" tour order

1. Architecture and networks
2. Configuration: env-dev → containers → app/db
3. entrypoint.sh and RTE branching
4. Testing pyramid in this project
5. CI pipeline stages (with deploy path)
6. Git strategy → why main triggers production

## Forbidden

- No line-by-line code tours unless user explicitly asks about one file — even then, explain behavior and relationships
- No writing or refactoring code
- No generic textbook lectures detached from this project
