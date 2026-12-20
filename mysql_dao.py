import mysql.connector
from mysql.connector import Error
from models import Produit, Client

CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "boutique",
}


def get_connection():
    # Retourne une connexion a la base MySQL
    return mysql.connector.connect(**CONFIG)


def init_db():
    # Cree la base 'boutique' et les tables si elles n'existent pas
    conn = None
    try:
        conn = mysql.connector.connect(
            host=CONFIG["host"],
            user=CONFIG["user"],
            password=CONFIG["password"],
        )
        cursor = conn.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS boutique")
        cursor.execute("USE boutique")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS produits (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(255) NOT NULL,
                prix DOUBLE NOT NULL
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(255) NOT NULL,
                email VARCHAR(255) NOT NULL UNIQUE
            )
        """)
        conn.commit()
    except Error as e:
        print(f"[ERREUR MySQL - init_db] {e}")
    finally:
        if conn and conn.is_connected():
            conn.close()


def ajouter_produit(nom, prix):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO produits (nom, prix) VALUES (%s, %s)",
            (nom, float(prix)),
        )
        conn.commit()
        return Produit(cursor.lastrowid, nom, prix)
    except (Error, ValueError) as e:
        print(f"[ERREUR MySQL - ajouter_produit] {e}")
        return None
    finally:
        if conn and conn.is_connected():
            conn.close()


def lister_produits():
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nom, prix FROM produits")
        return [Produit(id, nom, prix) for id, nom, prix in cursor.fetchall()]
    except Error as e:
        print(f"[ERREUR MySQL - lister_produits] {e}")
        return []
    finally:
        if conn and conn.is_connected():
            conn.close()


def modifier_prix_produit(produit_id, nouveau_prix):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE produits SET prix = %s WHERE id = %s",
            (float(nouveau_prix), int(produit_id)),
        )
        conn.commit()
        return cursor.rowcount > 0
    except (Error, ValueError) as e:
        print(f"[ERREUR MySQL - modifier_prix_produit] {e}")
        return False
    finally:
        if conn and conn.is_connected():
            conn.close()


def ajouter_client(nom, email):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO clients (nom, email) VALUES (%s, %s)",
            (nom, email),
        )
        conn.commit()
        return Client(cursor.lastrowid, nom, email)
    except Error as e:
        print(f"[ERREUR MySQL - ajouter_client] {e}")
        return None
    finally:
        if conn and conn.is_connected():
            conn.close()


def lister_clients():
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nom, email FROM clients")
        return [Client(id, nom, email) for id, nom, email in cursor.fetchall()]
    except Error as e:
        print(f"[ERREUR MySQL - lister_clients] {e}")
    finally:
        if conn and conn.is_connected():
            conn.close()


def rechercher_client_par_email(email):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, nom, email FROM clients WHERE email = %s",
            (email,),
        )
        row = cursor.fetchone()
        return Client(*row) if row else None
    except Error as e:
        print(f"[ERREUR MySQL - rechercher_client_par_email] {e}")
        return None
    finally:
        if conn and conn.is_connected():
            conn.close()