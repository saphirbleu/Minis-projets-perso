
import sqlite3

# Connexion à la base
conn = sqlite3.connect("base.db")
curseur = conn.cursor()

# Création de la table
curseur.execute("""
    CREATE TABLE IF NOT EXISTS utilisateurs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT,
        age INTEGER
    )
""")
conn.commit()

# Ajouter un utilisateur
def ajouter_utilisateur():
    nom = input("Nom : ")
    age = int(input("Âge : "))
    curseur.execute("INSERT INTO utilisateurs (nom, age) VALUES (?, ?)", (nom, age))
    conn.commit()
    print("Utilisateur ajouté avec succès !")

# Afficher tous les utilisateurs
def afficher_utilisateur():
    curseur.execute("SELECT * FROM utilisateurs")
    resultats = curseur.fetchall()
    if resultats:
        for ligne in resultats:
            print(ligne)
    else:
        print("Aucun utilisateur trouvé.")

# Rechercher un utilisateur
def rechercher_utilisateur():
    nom = input("Nom à rechercher : ")
    curseur.execute("SELECT * FROM utilisateurs WHERE nom = ?", (nom,))
    resultats = curseur.fetchall()
    if resultats:
        for ligne in resultats:
            print(ligne)
    else:
        print("Aucun utilisateur trouvé.")
# Supprimer un utilisateur
def supprimer_utilisateur():
    nom = input("Nom à supprimer : ")
    curseur.execute("DELETE FROM utilisateurs WHERE nom = ?", (nom,))
    conn.commit()
    print("Suppression effectuée.")
    
# Mettre à jour les informations
def mettre_a_jour_utilisateur():
    nom = input("Nom de l'utilisateur à modifier : ")
    nouvel_age = int(input("Nouvel âge : "))
    curseur.execute("UPDATE utilisateurs SET age = ? WHERE nom = ?", (nouvel_age, nom))
    conn.commit()
    print("Mise à jour effectuée.")
# Menu principal
def menu():
    print("\n=== MENU ===")
    print("1. Ajouter un utilisateur")
    print("2. Afficher les utilisateurs")
    print("3. Rechercher un utilisateur")
    print("4. Supprimer un utilisateur")
    print("5. Mettre à jour un utilisateur")
    print("6. Quitter")
    return input("Choix : ")

# Boucle principale
while True:
    choix = menu()
    if choix == "1":
        ajouter_utilisateur()
    elif choix == "2":
        afficher_utilisateur()
    elif choix == "3":
        rechercher_utilisateur()
    elif choix == "4":
        supprimer_utilisateur()
    elif choix == "5":
    	mettre_a_jour_utilisateur()
    elif choix == "6":
    	print("Fermeture...")
        break
    else:
        print("Choix invalide.")

# Fermer la base
conn.close()