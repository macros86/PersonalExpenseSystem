# Sistema di Gestione delle Spese Personali e del Budget

Progetto finale di programmazione — applicazione console in Python con database SQL (SQLite).

## Requisiti per l'esecuzione

- **Interprete:** Python 3.10 o superiore
- **Librerie standard:** `sqlite3`, `os`, `sys`

Non sono richieste librerie esterne.

## Istruzioni per eseguire il programma

1. Clona il repository GitHub.
2. Apri un terminale nella cartella del progetto.
3. Avvia il programma con:

```bash
python3 src/main.py
```

Non e' richiesta alcuna compilazione.

## Struttura del repository

```
PersonalExpenseSystem/
├── src/
│   └── main.py
├── sql/
│   └── database.sql
├── demo/
│   └── demo_video.mp4
└── README.md
```

## Funzionalita'

- Menu principale con gestione categorie, inserimento spese, budget mensile e report
- Report SQL: totale per categoria, spese vs budget, elenco spese per data
- Vincoli SQL: PRIMARY KEY, FOREIGN KEY, CHECK, UNIQUE, NOT NULL

## Repository GitHub

https://github.com/macros86/PersonalExpenseSystem
