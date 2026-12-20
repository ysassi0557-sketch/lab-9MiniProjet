import sqlite3
from models import Produit, Client

DB_NAME = "boutique.db"


def get_connection():
    # Retourne une connexion a la base SQLite locale
    return sqlite3.connect(DB_NAME)


def init_db():
    # Cree les tables si elles n'existent pas
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS produits (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    prix REAL NOT NULL
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS clients (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE
                )
            """)
            conn.commit()
    except sqlite3.Error as e:
        print(f"[ERREUR SQLite - init_db] {e}")


def ajouter_produit(nom, prix):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO produits (nom, prix) VALUES (?, ?)",
                (nom, float(prix)),
            )
            conn.commit()
            return Produit(cursor.lastrowid, nom, prix)
    except (sqlite3.Error, ValueError) as e:
        print(f"[ERREUR SQLite - ajouter_produit] {e}")
        return None


def lister_produits():
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, nom, prix FROM produits")
            return [Produit(id, nom, prix) for id, nom, prix in cursor.fetchall()]
    except sqlite3.Error as e:
        print(f"[ERREUR SQLite - lister_produits] {e}")
        return []


def modifier_prix_produit(produit_id, nouveau_prix):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE produits SET prix = ? WHERE id = ?",
                (float(nouveau_prix), int(produit_id)),
            )
            conn.commit()
            return cursor.rowcount > 0
    except (sqlite3.Error, ValueError) as e:
        print(f"[ERREUR SQLite - modifier_prix_produit] {e}")
        return False


def ajouter_client(nom, email):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO clients (nom, email) VALUES (?, ?)",
                (nom, email),
            )
            conn.commit()
            return Client(cursor.lastrowid, nom, email)
    except sqlite3.IntegrityError:
        print(f"[ERREUR SQLite] L'email '{email}' existe deja.")
        return None
    except sqlite3.Error as e:
        print(f"[ERREUR SQLite - ajouter_client] {e}")
        return None


def lister_clients():
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, nom, email FROM clients")
            return [Client(id, nom, email) for id, nom, email in cursor.fetchall()]
    except sqlite3.Error as e:
        print(f"[ERREUR SQLite - lister_clients] {e}")
        return []


def rechercher_client_par_email(email):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, nom, email FROM clients WHERE email = ?",
                (email,),
            )
            row = cursor.fetchone()
            return Client(*row) if row else None
    except sqlite3.Error as e:
        print(f"[ERREUR SQLite - rechercher_client_par_email] {e}")
        return None