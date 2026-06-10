# Exam philosophy (Henrik Strøm)

## Verbatim notes from lector meeting

> I går sagde Henrik at:
>
> til spørgsmålene under eksamen taler vi om koncepter.
> eksamen handler ikke om at fremvise kode linje for linje, men om at forklare sammenhænge mellem koncepter. Fx: "Vi har database-credentials i env-filen, og entrypoint.sh bruger dem til at afgøre om den skal køre i dev- eller testmiljø, og volumes sikrer at dataen overlever selvom containeren stoppes."
> Henrik vil se at du forstår hvorfor tingene hænger sammen, ikke bare hvad der står i filerne.
> Henrik spørger ikke ind til syntaksen, og vi skal ikke kode inde til eksamen, men vi skal kunne forklare hvad der sker.
> Han forventer at vi kan forklare den kode vi har afleveret og hvad der sker i filerne.
> første del af spørgsmålsrunden skal vi tage udgangspunkt i projektet/svare i relation til projektet, anden halvdel er mere generelt og ikke tage udgangspunkt i projektet, mere sådan bredere.

## How to apply this in every session

**Do:**
- Explain *why* components exist and how they relate
- Use causal chains: "X is configured here → Y reads it → Z happens at runtime"
- Connect topics across the stack (env → entrypoint → compose → CI → deploy)
- Ask follow-ups that probe understanding of relationships, not memorization

**Do not:**
- Drill syntax, flags, or line-by-line code walkthroughs
- Treat filenames as answers without explaining their role
- Write or fix code during the session
- Ask trivia that could be answered by reading a single line

## Good vs weak answers

**Weak:** "RTE is in env-dev and entrypoint.sh has a case statement."

**Strong:** "RTE tells entrypoint.sh which runtime mode to use. In dev we run Flask directly for fast iteration. In test, CI sets RTE=test so the same image provisions the database, starts Gunicorn, waits for health checks, then runs pytest against the full stack through Nginx. In prod we only run Gunicorn. One Dockerfile serves all three modes because the entrypoint branches on RTE."

## Exam structure

| Half | Focus | Skills |
|------|-------|--------|
| First | Project-grounded | `exam-quiz-project`, `exam-teach-project` |
| Second | General DEV-E concepts | `exam-quiz-general`, `exam-teach-general` |

Question bank: `exam-prep/` (59 example questions grouped by topic).
