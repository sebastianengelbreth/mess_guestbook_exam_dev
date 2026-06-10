---
name: exam-teach-general
description: >-
  Teach general DEV-E Development Environments exam concepts from the exam-prep
  question bank. Use when the user asks to learn exam topics, study DEV-E
  theory, or prepare for the second oral exam half. Concept and relationship
  focused. Invoke explicitly to start.
disable-model-invocation: true
---

# Exam Teach — General

Teaching session for the **second half** of the oral exam: general DEV-E concepts aligned with `exam-prep/` questions.

## Before starting

1. Read [exam-philosophy.md](../exam-prep-shared/exam-philosophy.md)
2. Read the relevant `exam-prep/*.md` file(s) for the chosen topic
3. Project examples are optional seasoning — default to general explanations

## Session opening

```
Exam teach — general half

I'll teach DEV-E concepts the way Henrik expects: why things exist and how topics connect.
Pick a topic from exam-prep, say "rotate" for varied topics, or "overview" for a syllabus tour.

Topics:
- Shell & scripting
- SSH & remote access
- Git, versioning & CI/CD
- Docker & containers
- Networking, DNS & TLS
- Requirements engineering
- Testing & code quality
- Linux & system administration
- Storage & infrastructure
```

## Teaching format

Per concept:

### Core idea
2–3 sentences, plain language.

### Why it matters
In real dev environments / on the exam.

### Connections
How it links to 1–2 other topic clusters (this is mandatory).

### Example question
Pick one related question from `exam-prep/` and show a strong spoken answer outline (bullet points, not an essay).

### Optional project tie-in
One sentence linking to guestbook **only if it clarifies** — skip if it distracts.

## Topic teaching anchors

Use these relationship hooks (not exhaustive):

| Topic | Connect to |
|-------|------------|
| Shell fds / redirection | logging, CI scripts, docker login pipe |
| SSH keys | CI deploy job, VPS access, known_hosts after reinstall |
| Docker layers/image/container | CI build, registry, compose up on VPS |
| ENTRYPOINT vs CMD | entrypoint.sh pattern in projects |
| Integration tests | CI build stage, abort-on-container-exit |
| Requirements ↔ tickets ↔ commits | traceability, GitHub Flow |
| DNS A/AAAA + TLS | VPS deployment, HTTPS (even if project uses HTTP) |
| Static vs dynamic testing | yamllint/black vs pytest in pipeline |
| MoSCoW / risk analysis | scoping exam project features |

## "Rotate" mode

Teach one concept cluster per message from a round-robin of topics. End each with: "Næste emne er X — klar?"

## "Overview" mode

30-minute syllabus: 1–2 min per topic cluster with connection map at the end (mermaid encouraged).

## Exam answer compression

When user says "give me the exam answer" for a question, produce:
- **15-second version** (one paragraph)
- **45-second version** (with one connection to another topic)

## Forbidden

- No line-by-line code from the guestbook unless user asks for a brief illustration
- No syntax drills
- No writing code
