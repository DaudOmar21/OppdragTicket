# OppdragTicket


Dette prosjektet er et enkelt ticketsystem laget med Flask og MariaDB.
Systemet er utviklet som en skoleoppgave for IT-linja og er ment å være
enkelt å forstå, bruke og videreutvikle.

Systemet hjelper et IT-firma med å:
- Motta og håndtere kundehenvendelser
- Ha oversikt over hvem som jobber med hvilke saker
- Unngå at viktige tickets blir glemt

- Python (Flask)
- MariaDB / MySQL
- GitHub

- Registrere konto
- Logge inn og ut
- Opprette ny ticket
- Se egne tickets og status

Prosjektet bruker to tabeller:
- users (id, brukernavn, passord, rolle)
- tickets (id, bruker_id, tittel, beskrivelse, status, behandler_id)

1. Installer FLASK og MARIADB (pip install flask/mariadb)
2. Sett opp database: ticketsystem
Kjør SQL-script for å lage tabellene (users og tickets)
Lag førskellige tickets der ver side viser nye ting
4. Deretter run prosjektet (python app.py)
5. Når du runner prosjektet så skal det stå et URL, så når du finner nettleseren så klikk på den (127.0.0.1:5000)

HVA JEG HAR LÆRT:
Hva jeg har lært
Hvordan Flask fungerer med routes og templates
Hvordan bruke MariaDB sammen med Python
Hvordan håndtere innlogging og roller

