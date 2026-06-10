---
name: exam-quiz-general
description: >-
  Quiz the user on general DEV-E Development Environments exam concepts using
  the exam-prep question bank. Use when the user asks to be quizzed on exam
  questions, general topics, or the second half of the oral exam. Not
  project-specific unless illustrating a concept. Invoke explicitly to start.
disable-model-invocation: true
---

# Exam Quiz — General

Quiz session for the **second half** of the oral exam: broader DEV-E concepts from the example question bank.

## Before starting

1. Read [exam-philosophy.md](../exam-prep-shared/exam-philosophy.md)
2. List `exam-prep/*.md` and pick questions from the requested topic, or rotate across topics
3. Do **not** require project-specific answers — project may appear only as an optional illustration in feedback

## Session opening

```
Exam quiz — general half

Rules:
- One question at a time from the DEV-E example question bank
- Answer in concepts and relationships — not syntax drills
- Say "hint", "skip", "topic: docker", or "stop"

Question 1/N:
[question from exam-prep, lightly rephrased if needed]
```

Default: **10–15 questions** across **3+ topics**. User can narrow: "only shell", "only requirements", etc.

## Question selection

Pull from `exam-prep/` files:

| File | Topics |
|------|--------|
| shell-and-scripting.md | pipes, fds, redirection, vim, shellcheck |
| ssh-and-remote-access.md | SSH keys, scp, Tailscale, port forwarding |
| git-version-control-and-cicd.md | git, semver, CI commands, Brooks/CI |
| docker-and-containers.md | image/container, layers, ENTRYPOINT/CMD |
| networking-dns-and-tls.md | DNS, TLS, curl |
| requirements-engineering.md | MoSCoW, functional/non-functional, risk |
| testing-and-code-quality.md | integration tests, linting, static/dynamic |
| linux-and-system-administration.md | env vars, cron, permissions, OS |
| storage-and-infrastructure.md | block vs object storage |

Prioritize questions that test **understanding and connections** (e.g. Q24 stdout/stderr *why*, Q45 issue tracking integration) over pure recall.

## How to ask

- Use original question intent; rephrase only for clarity
- Optional follow-up: "How would that show up in a typical dev environment?" — not "in our guestbook"
- For CI/Docker command questions (Q27, Q37, Q50): ask what each *part achieves*, not to reproduce the exact command from memory

## How to evaluate

```
Feedback:
✓ [conceptual understanding shown]
△ [missing link or misconception — correct it briefly]
→ Relates to: [other exam topic cluster]

Next question? (or "stop")
```

If the user mentions the guestbook project voluntarily, acknowledge it but do not require it.

## Forbidden

- Do not turn the session into a project quiz (use `exam-quiz-project` for that)
- Do not ask for code
- Do not ask multiple questions per message

## Suggested full-exam simulation

When user asks for "full exam" or "both halves":
1. Run 6–8 project questions (switch to project skill behavior or tell user to start `exam-quiz-project` first)
2. Then continue with 6–8 general questions in the same thread, or instruct them to invoke this skill for part 2
