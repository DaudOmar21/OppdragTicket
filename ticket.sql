CREATE DATABASER ticketsystem;
USE ticketsystem;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    brukernavn VARCHAR(50) NOT NULL UNIQUE,
    passord VARCHAR(255) NOT NULL,
    rolle VARCHAR(20) NOT NULL
);

CREATE TABLE ticket(
    id INT AUTO_INCREMENT PRIMARY KEY,
    bruker_id INT NOT NULL,
    tittel VARCHAR(100) NOT NULL,
    beskrivelse TEXT,
    status VARCHAR(20) DEFAULT 'open',
    behandler_id INT,
    FOREIGN KEY (bruker_id) REFERENCES user(id),
    FOREIGN KEY (behandler_id) REFERENCES user(id)
);