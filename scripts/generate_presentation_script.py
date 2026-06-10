#!/usr/bin/env python3
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

OUTPUT = "exam-prep/guestbook-fremlaeggelse-manuskript.docx"

SLIDES = [
    (
        "Slide 1 — Titel",
        "Guestbook — DEV-E Eksamensprojekt",
        """Hej, vi er gruppe MESS — Sara, Ester, Marcus og Sebastian.

Vi præsenterer vores eksamensprojekt: en guestbook-webapplikation, som vi har bygget i DEV-E-kurset.

Projektet handler ikke kun om selve appen. Det viser et komplet udviklingsmiljø med versionsstyring, automatiserede tests, Docker-containere og en CI/CD-pipeline, der deployer til en VPS.

Vi går nu igennem, hvordan de forskellige dele hænger sammen.""",
    ),
    (
        "Slide 2 — Formål",
        "Hvad vi har bygget",
        """Vores guestbook lader brugere se, oprette og slette beskeder.

Men formålet med projektet er bredere: vi skulle demonstrere, at vi kan sætte et helt udviklingsmiljø op fra bunden — med Git, kvalitetssikring, containerisering og automatisk deployment.

Det vigtige er, at vi bruger den samme kodebase tre steder: lokalt under udvikling, i CI når vi tester, og i produktion på serveren. Vi bygger ét Docker-image, og så styrer miljøvariablen RTE, hvilken adfærd entrypoint-scriptet vælger. Det er en central idé i hele projektet.""",
    ),
    (
        "Slide 3 — Arkitektur",
        "Request flow og netværksisolation",
        """Arkitekturen er en klassisk tre-lags webapplikation.

Når en bruger åbner guestbooken, rammer requesten først Nginx på port 8000. Nginx fungerer som reverse proxy og videresender trafikken til Flask på port 5000. Flask håndterer applikationslogikken og forespørger PostgreSQL, hvor beskederne gemmes.

Vi har bevidst delt netværket op i to dele. Webnet forbinder Nginx og Flask — det er web-trafikken. Dbnet forbinder kun Flask og databasen. PostgreSQL sidder altså ikke på det netværk, som Nginx har adgang til.

Det betyder, at databasen ikke er direkte tilgængelig fra internettet. Kun Flask kan tale med den. Det er et bevidst sikkerhedsvalg: Nginx er det eneste offentlige indgangspunkt.""",
    ),
    (
        "Slide 4 — Docker Compose",
        "Hvordan stacken kører",
        """Hele systemet startes med Docker Compose. Vi har tre services: db, app og nginx.

Når vi kører docker compose up, starter Compose alle tre containere og forbinder dem på de netværk, vi lige har talt om.

Data i databasen ligger i et navngivet volume kaldet pgdata. Hvis vi stopper containere med docker compose down, overlever dataen — fordi den ligger i volumet, ikke i containerens forbigående filsystem.

Konfigurationen flyder ind via env-dev-filen. Compose læser den med env_file og injicerer variablerne i containerne. Flask læser database-credentials fra miljøet, og entrypoint-scriptet læser RTE for at vide, hvilken tilstand den skal køre i.

Til sidst eksponerer vi kun Nginx mod hosten med port-mapping 8000 til 80. Brugeren rammer altså aldrig Flask eller databasen direkte.""",
    ),
    (
        "Slide 5 — Ét image, tre tilstande",
        "Dockerfile, entrypoint.sh og RTE",
        """Vi bygger ét Docker-image fra én Dockerfile. Men det image skal kunne bruges i tre forskellige situationer — og det løser vi med entrypoint-scriptet og miljøvariablen RTE.

Når RTE er dev, starter entrypoint Flask's udviklingsserver. Det giver hurtig feedback, når vi koder lokalt.

Når RTE er test — som i vores CI — gør entrypoint noget helt andet: den provisionerer databasen, seeder testdata, starter Gunicorn, venter på at både app og Nginx er klar via health-checks med curl, og kører derefter pytest mod hele stacken gennem Nginx.

I produktion — altså når RTE ikke er dev eller test — kører entrypoint kun Gunicorn som WSGI-server.

Pointen er, at vi ikke bygger tre forskellige images. Vi bygger én gang og lader entrypoint afgøre runtime-adfærden. Og i test-mode tester vi bevidst gennem Nginx — ikke direkte mod Flask — fordi vi vil verificere, at hele kæden virker: proxy, app og database.""",
    ),
    (
        "Slide 6 — Teststrategi",
        "Smoke tests vs. integrationstests",
        """Vi har to typer tests, og de har forskellige formål.

Smoke- eller unit-tests i test_unit_smoke.py kører Flask in-process med test_client. De tester valideringslogik — for eksempel at tomme felter giver 400 — uden at røre databasen. De er hurtige og isolerer applikationslogikken.

Runtime- eller integrationstests i test_runtime_http.py sender rigtige HTTP-requests via Nginx med BASE_URL sat til http://nginx. De verificerer GET, POST og health mod hele stacken.

Hvorfor begge? Unit-tests fanger logikfejl hurtigt. Integrationstests fanger fejl i wiring — forkert netværk, proxy der ikke videresender, database der ikke er klar. Det er præcis den slags fejl, som unit-tests ikke kan se.

I CI kører begge dele, når RTE er test, inde i den samme container-stack som i produktion.""",
    ),
    (
        "Slide 7 — CI/CD pipeline",
        "Fra git push til produktion",
        """Vores GitLab-pipeline kører automatisk ved hvert push og har tre stages.

Static stage er vores billige kvalitetsport. Her kører yamllint på YAML-filer, shellcheck på entrypoint-scriptet, black og ruff på Python-koden, og pip-audit scanner dependencies for kendte sårbarheder. Hvis noget fejler her, bygger vi slet ikke et image — vi fanger fejlene tidligt og billigt.

Build stage bygger Docker-imaget med docker build --pull, så base-layers er opdaterede. Så kører vi hele test-stacken med docker-compose.ci.yml, RTE sat til test, og pipelinen fejler hvis pytest fejler. Når tests er grønne, pusher vi imaget til GitLab Container Registry.

Deploy stage kører kun på main-branchen. Den SSH'er til vores VPS, logger ind på registry, puller det nye image og genstarter med docker compose up. Så det image, vi testede i build, er det samme der kører i produktion.""",
    ),
    (
        "Slide 8 — Git workflow",
        "GitHub Flow",
        """Vi bruger GitHub Flow som versionsstyringsstrategi.

Main er altid stabil og klar til produktion. Alt nyt arbejde sker på feature branches. Når en feature er færdig, laver vi en merge request, får den reviewed, og merger først derefter til main.

Ingen pusher direkte til main. Det sikrer, at ustabil kode aldrig trigger deployment.

Og det hænger direkte sammen med pipelinen: deploy-jobbet kører kun når der merges til main. Så vores Git-strategi og vores CI/CD er koblet sammen — main er både vores stabile branch og vores deployment-trigger.

Vi kan også spore commits og merge requests tilbage til krav og tickets, så der er en rød tråd fra kravspecifikation til den kode der kører i produktion.""",
    ),
    (
        "Slide 9 — De vigtigste sammenhænge",
        "Opsummering",
        """Til sidst de vigtigste sammenhænge, som binder projektet sammen.

Konfigurationskæden går fra env-dev, via Compose, ind i container-miljøet, og derfra til Flask og entrypoint.

Persistens håndteres af pgdata-volumet — data overlever container-livscyklussen.

Sikkerhed handler om dbnet-isolation, at secrets ligger i GitLab CI variables, og at databasen aldrig eksponeres direkte.

Build versus run: Dockerfile og image er det vi bygger én gang; containere er det vi starter ved compose up.

Og dev, CI og prod bruger samme image med forskellig RTE og forskellige compose-filer.

Hele kæden ender med: merge til main, pipeline bygger og tester, image pushes til registry, SSH til VPS, og den nye version kører på 139.162.155.141 port 8000.

Tak — vi er klar til spørgsmål.""",
    ),
]


def main() -> None:
    doc = Document()

    title = doc.add_heading("Fremlæggelsesmanuskript — Guestbook", level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    intro = doc.add_paragraph()
    intro.add_run("Gruppe MESS · DEV-E eksamen · ca. 10 minutter · 9 slides").italic = True

    doc.add_paragraph(
        "Tip: Sig manuskriptet med egne ord. Fokusér på hvorfor ting hænger sammen — "
        "ikke på at læse kode op."
    )

    for slide_no, (slide_label, slide_title, script) in enumerate(SLIDES, start=1):
        doc.add_page_break()
        doc.add_heading(f"{slide_label}", level=1)
        doc.add_heading(slide_title, level=2)

        timing = doc.add_paragraph()
        timings = [0.5, 1, 1.5, 1, 1.5, 1, 1.5, 1, 1]
        timing.add_run(f"Ca. {timings[slide_no - 1]} minut").italic = True

        for paragraph in script.strip().split("\n\n"):
            p = doc.add_paragraph(paragraph.strip())
            for run in p.runs:
                run.font.size = Pt(11)

    doc.save(OUTPUT)
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
