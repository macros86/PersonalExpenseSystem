#!/usr/bin/env python3
"""
Sistema di Gestione delle Spese Personali e del Budget
Progetto finale di programmazione - applicazione console
"""

import os
import sqlite3
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(ROOT_DIR, "database", "spese.db")
SQL_FILE = os.path.join(ROOT_DIR, "sql", "database.sql")


def get_connection():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    return sqlite3.connect(DB_PATH)


def init_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM sqlite_master WHERE type='table' AND name='categorie'"
    )
    table_exists = cursor.fetchone()[0] > 0
    has_data = False
    if table_exists:
        cursor.execute("SELECT COUNT(*) FROM categorie")
        has_data = cursor.fetchone()[0] > 0

    if not has_data:
        with open(SQL_FILE, encoding="utf-8") as f:
            cursor.executescript(f.read())

    conn.commit()
    conn.close()


def gestione_categorie():
    nome = input("Inserisci il nome della categoria: ").strip()

    if not nome:
        print("Errore: il nome della categoria non puo' essere vuoto.")
        return

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM categorie WHERE nome = ?", (nome,))
    if cursor.fetchone():
        print("La categoria esiste gia'.")
        conn.close()
        return

    cursor.execute("INSERT INTO categorie (nome) VALUES (?)", (nome,))
    conn.commit()
    conn.close()
    print("Categoria inserita correttamente.")


def inserisci_spesa():
    data = input("Inserisci la data (YYYY-MM-DD): ").strip()
    importo_str = input("Inserisci l'importo: ").strip()
    nome_categoria = input("Inserisci il nome della categoria: ").strip()
    descrizione = input("Inserisci la descrizione (facoltativa): ").strip()

    try:
        importo = float(importo_str.replace(",", "."))
    except ValueError:
        print("Errore: l'importo deve essere maggiore di zero.")
        return

    if importo <= 0:
        print("Errore: l'importo deve essere maggiore di zero.")
        return

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM categorie WHERE nome = ?", (nome_categoria,))
    row = cursor.fetchone()
    if not row:
        print("Errore: la categoria non esiste.")
        conn.close()
        return

    categoria_id = row[0]
    cursor.execute(
        "INSERT INTO spese (data, importo, categoria_id, descrizione) VALUES (?, ?, ?, ?)",
        (data, importo, categoria_id, descrizione if descrizione else None),
    )
    conn.commit()
    conn.close()
    print("Spesa inserita correttamente.")


def definisci_budget():
    mese = input("Inserisci il mese (YYYY-MM): ").strip()
    nome_categoria = input("Inserisci il nome della categoria: ").strip()
    importo_str = input("Inserisci l'importo del budget: ").strip()

    try:
        importo = float(importo_str.replace(",", "."))
    except ValueError:
        print("Errore: il budget deve essere maggiore di zero.")
        return

    if importo <= 0:
        print("Errore: il budget deve essere maggiore di zero.")
        return

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM categorie WHERE nome = ?", (nome_categoria,))
    row = cursor.fetchone()
    if not row:
        print("Errore: la categoria non esiste.")
        conn.close()
        return

    categoria_id = row[0]

    cursor.execute(
        "SELECT id FROM budget WHERE mese = ? AND categoria_id = ?",
        (mese, categoria_id),
    )
    existing = cursor.fetchone()

    if existing:
        cursor.execute(
            "UPDATE budget SET importo = ? WHERE mese = ? AND categoria_id = ?",
            (importo, mese, categoria_id),
        )
    else:
        cursor.execute(
            "INSERT INTO budget (mese, categoria_id, importo) VALUES (?, ?, ?)",
            (mese, categoria_id, importo),
        )

    conn.commit()
    conn.close()
    print("Budget mensile salvato correttamente.")


def report_totale_per_categoria():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT c.nome, COALESCE(SUM(s.importo), 0)
        FROM categorie c
        LEFT JOIN spese s ON c.id = s.categoria_id
        GROUP BY c.id, c.nome
        ORDER BY c.nome
        """
    )
    rows = cursor.fetchall()
    conn.close()

    print("Categoria........Totale Speso")
    for nome, totale in rows:
        print(f"{nome:.<17}{totale:.2f}")


def report_spese_vs_budget():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT b.mese, c.nome, b.importo,
               COALESCE((
                   SELECT SUM(s.importo)
                   FROM spese s
                   WHERE s.categoria_id = b.categoria_id
                     AND substr(s.data, 1, 7) = b.mese
               ), 0) AS speso
        FROM budget b
        JOIN categorie c ON b.categoria_id = c.id
        ORDER BY b.mese, c.nome
        """
    )
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("Nessun budget definito.")
        return

    for mese, categoria, budget, speso in rows:
        print(f"Mese: {mese}")
        print(f"Categoria: {categoria}")
        print(f"Budget: {budget:g}")
        print(f"Speso: {speso:g}")
        if speso > budget:
            print("Stato: SUPERAMENTO BUDGET")
        else:
            print("Stato: ENTRO BUDGET")
        print()


def report_elenco_spese():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT s.data, c.nome, s.importo, COALESCE(s.descrizione, '')
        FROM spese s
        JOIN categorie c ON s.categoria_id = c.id
        ORDER BY s.data
        """
    )
    rows = cursor.fetchall()
    conn.close()

    print("Data       Categoria   Importo  Descrizione")
    print("-" * 62)
    for data, categoria, importo, descrizione in rows:
        print(f"{data} {categoria:<11} {importo:.2f} {descrizione}")


def visualizza_report():
    while True:
        print()
        print("Menu dei Report")
        print("1. Totale spese per categoria")
        print("2. Spese mensili vs budget")
        print("3. Elenco completo delle spese ordinate per data")
        print("4. Ritorna al menu principale")
        scelta = input("Inserisci la tua scelta: ").strip()

        match scelta:
            case "1":
                report_totale_per_categoria()
            case "2":
                report_spese_vs_budget()
            case "3":
                report_elenco_spese()
            case "4":
                break
            case _:
                print("Scelta non valida. Riprovare.")


def mostra_menu_principale():
    print()
    print("-------------------------")
    print("SISTEMA SPESE PERSONALI")
    print("-------------------------")
    print("1. Gestione Categorie")
    print("2. Inserisci Spesa")
    print("3. Definisci Budget Mensile")
    print("4. Visualizza Report")
    print("5. Esci")
    print("-------------------------")


def main():
    init_database()

    print("Benvenuto nel Sistema di Gestione delle Spese Personali e del Budget!")

    while True:
        mostra_menu_principale()
        scelta = input("Inserisci la tua scelta: ").strip()

        match scelta:
            case "1":
                gestione_categorie()
            case "2":
                inserisci_spesa()
            case "3":
                definisci_budget()
            case "4":
                visualizza_report()
            case "5":
                print("Arrivederci!")
                sys.exit(0)
            case _:
                print("Scelta non valida. Riprovare.")


if __name__ == "__main__":
    main()
