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
## ▶️ Slik kjører du prosjektet
1. Klon repository:
