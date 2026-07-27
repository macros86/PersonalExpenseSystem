-- Script di creazione del database e dati di esempio
-- Sistema di Gestione delle Spese Personali e del Budget

CREATE TABLE IF NOT EXISTS categorie (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS spese (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data TEXT NOT NULL CHECK(length(data) = 10),
    importo REAL NOT NULL CHECK(importo > 0),
    categoria_id INTEGER NOT NULL,
    descrizione TEXT,
    FOREIGN KEY (categoria_id) REFERENCES categorie(id)
);

CREATE TABLE IF NOT EXISTS budget (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mese TEXT NOT NULL CHECK(length(mese) = 7),
    categoria_id INTEGER NOT NULL,
    importo REAL NOT NULL CHECK(importo > 0),
    FOREIGN KEY (categoria_id) REFERENCES categorie(id),
    UNIQUE(mese, categoria_id)
);

INSERT INTO categorie (nome) VALUES ('Alimentari');
INSERT INTO categorie (nome) VALUES ('Trasporti');
INSERT INTO categorie (nome) VALUES ('Svago');
INSERT INTO categorie (id, nome) VALUES (4, 'Salute');

INSERT INTO spese (data, importo, categoria_id, descrizione)
VALUES ('2026-07-05', 45.50, 1, 'Spesa settimanale');

INSERT INTO spese (data, importo, categoria_id, descrizione)
VALUES ('2026-07-10', 120.00, 2, 'Abbonamento mensile');

INSERT INTO spese (data, importo, categoria_id, descrizione)
VALUES ('2026-07-15', 25.00, 1, 'Pranzo');

INSERT INTO spese (data, importo, categoria_id, descrizione)
VALUES ('2026-07-20', 250.00, 1, 'Supermercato');

INSERT INTO spese (data, importo, categoria_id, descrizione)
VALUES ('2026-07-22', 35.00, 3, 'Cinema');

INSERT INTO budget (mese, categoria_id, importo)
VALUES ('2026-07', 1, 300.00);

INSERT INTO budget (mese, categoria_id, importo)
VALUES ('2026-07', 2, 150.00);

INSERT INTO budget (mese, categoria_id, importo)
VALUES ('2026-07', 3, 100.00);

INSERT INTO spese (data, importo, categoria_id, descrizione)
VALUES ('2026-07-10', 42.50, 4, 'Visita medica');

INSERT INTO budget (mese, categoria_id, importo)
VALUES ('2026-07', 4, 100.00);
