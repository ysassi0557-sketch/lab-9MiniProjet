import sqlite_dao
import mysql_dao


def choisir_dao():
    print("=== Choix de la base de donnees ===")
    print("1. SQLite (boutique.db)")
    print("2. MySQL (boutique)")
    choix = input("Votre choix (1 ou 2) : ").strip()

    if choix == "2":
        print("-> Utilisation de MySQL.")
        return mysql_dao
    print("-> Utilisation de SQLite.")
    return sqlite_dao


def afficher_menu():
    print("\n--- Menu Boutique ---")
    print("1. Ajouter un produit")
    print("2. Lister tous les produits")
    print("3. Modifier le prix d'un produit")
    print("4. Ajouter un client")
    print("5. Lister tous les clients")
    print("6. Rechercher un client par email")
    print("0. Quitter")


def main():
    dao = choisir_dao()
    dao.init_db()

    while True:
        afficher_menu()
        choix = input("Action : ").strip()

        if choix == "1":
            nom = input("Nom du produit : ").strip()
            prix = input("Prix : ").strip()
            p = dao.ajouter_produit(nom, prix)
            if p:
                print("Produit ajoute :", p)

        elif choix == "2":
            produits = dao.lister_produits()
            if not produits:
                print("Aucun produit trouve.")
            for p in produits:
                print(" -", p)

        elif choix == "3":
            pid = input("ID du produit : ").strip()
            prix = input("Nouveau prix : ").strip()
            if dao.modifier_prix_produit(pid, prix):
                print("Prix mis a jour avec succes.")
            else:
                print("Produit introuvable ou erreur.")

        elif choix == "4":
            nom = input("Nom du client : ").strip()
            email = input("Email du client : ").strip()
            c = dao.ajouter_client(nom, email)
            if c:
                print("Client ajoute :", c)

        elif choix == "5":
            clients = dao.lister_clients()
            if not clients:
                print("Aucun client trouve.")
            for c in clients:
                print(" -", c)

        elif choix == "6":
            email = input("Email recherche : ").strip()
            c = dao.rechercher_client_par_email(email)
            if c:
                print("Client trouve :", c)
            else:
                print("Aucun client avec cet email.")

        elif choix == "0":
            print("Au revoir !")
            break

        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()