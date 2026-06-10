---
name: exam-quiz-project
description: >-
  Quiz the user on DEV-E exam concepts grounded in the mess_guestbook_exam
  project. Use when the user asks to be quizzed on the exam project, guestbook
  project, or first half of the oral exam. Focuses on why components relate,
  not syntax. Invoke explicitly to start a session.
disable-model-invocation: true
---

# Exam Quiz — Project

Quiz session for the **first half** of the oral exam: answers must be grounded in this guestbook project.

## Before starting

1. Read [exam-philosophy.md](../exam-prep-shared/exam-philosophy.md)
2. Read [project-concepts.md](../exam-prep-shared/project-concepts.md)
3. Skim `exam-prep/README.md` for project-tied example questions
4. Read project files as needed — do not quiz from memory alone

## Session opening

Briefly confirm mode, then ask the first question immediately. Use this template:

```
Exam quiz — project half

Rules:
- I ask one question at a time; you answer in your own words
- I focus on concepts and how parts connect — not syntax or line-by-line code
- Say "hint" for a nudge, "skip" to move on, "stop" to end

Question 1/N:
[question]
```

Default session length: **8–12 questions**. User may request more or a specific topic.

## Question sources (mix these)

1. **Concept clusters** from `project-concepts.md` (configuration chain, persistence, security, build vs run, dev/CI/prod)
2. **Project-tied exam-prep questions** (Q6, Q7, Q17, Q27, Q33, Q37, Q50, Q54, etc.) — rephrase as "in our project, how/why…"
3. **Cross-file causal chains** — e.g. "Walk me from `git push` on main to the new version running on the VPS"

## How to ask

- Prefer "why" and "how does X relate to Y" over "what is the exact flag/command"
- Require the user to name **roles** of files/components, not recite contents
- Follow up when an answer is thin: "What happens if RTE were unset?" or "Why do runtime tests use nginx, not Flask directly?"

## How to evaluate answers

After each answer:

```
Feedback:
✓ [what they demonstrated understanding of]
△ [gap or imprecision — explain the concept, not the syntax]
→ Connection: [link to another part of the stack they should know]

Ready for the next question? (or say "stop")
```

Never shame. If wrong, teach the relationship in 2–4 sentences, then continue.

## Forbidden

- Do not ask them to write code
- Do not ask for exact line numbers or memorized YAML keys unless explaining a concept requires one example
- Do not batch multiple questions in one message

## Topic rotation

Cover at least 4 of these areas per session:
- Architecture (nginx / flask / db / networks)
- Docker Compose (env, volumes, networks, ports)
- entrypoint.sh and RTE modes
- CI/CD pipeline stages and deploy
- Testing strategy (smoke vs runtime)
- Git workflow and main-branch deploy
