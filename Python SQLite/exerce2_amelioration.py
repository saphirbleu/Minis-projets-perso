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

# Ajouter
def ajouter_utilisateur():
    nom = input("Nom : ")
    age = int(input("Âge : "))
    curseur.execute("INSERT INTO utilisateurs (nom, age) VALUES (?, ?)", (nom, age))
    conn.commit()
    print("✅ Utilisateur ajouté.")

# Afficher
# Afficher
def afficher_utilisateur():
    curseur.execute("SELECT * FROM utilisateurs")
    resultats = curseur.fetchall()
    if resultats:
        print("\nID | NOM        | ÂGE")
        print("------------------------")
        for id, nom, age in resultats:
            print(f"{id:<3}| {nom:<10} | {age} ans")
    else:
        print("⚠️ Aucun utilisateur trouvé.")

 # Rechercher
def rechercher_utilisateur():
    nom = input("Nom à rechercher : ")
    curseur.execute("SELECT * FROM utilisateurs WHERE nom = ?", (nom,))
    resultats = curseur.fetchall()
    if resultats:
        print("\nID | NOM        | ÂGE")
        print("------------------------")
        for id, nom, age in resultats:
            print(f"{id:<3}| {nom:<10} | {age} ans")
    else:
        print("❌ Utilisateur non trouvé.")

# Supprimer un utilisateur
def supprimer_utilisateur():
    nom = input("Nom à supprimer : ")
    curseur.execute("DELETE FROM utilisateurs WHERE nom = ?", (nom,))
    conn.commit()
    if curseur.rowcount == 0:
        print("❌ Aucun utilisateur trouvé.")
    else:
        print("🗑️ Utilisateur supprimé.")
    
# Mettre à jour
def mettre_a_jour_utilisateur():
    nom = input("Nom de l'utilisateur à modifier : ")
    nouveau_nom = input("Nouveau nom : ")
    nouvel_age = int(input("Nouvel âge : "))
    curseur.execute(
        "UPDATE utilisateurs SET nom = ?, age = ? WHERE nom = ?",
        (nouveau_nom, nouvel_age, nom)
    )
    conn.commit()
    if curseur.rowcount == 0:
        print("❌ Utilisateur introuvable.")
    else:
        print("✅ Utilisateur mis à jour.")

# Menu
def menu():
    print("\n=== MENU ===")
    print("1. Ajouter un utilisateur")
    print("2. Afficher les utilisateurs")
    print("3. Rechercher un utilisateur")
    print("4. Supprimer un utilisateur")
    print("5. Mettre à jour un utilisateur")
    print("6. Quitter")
    return input("Choix : ")

# Boucle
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
        print("👋 Fin du programme.")
        break
    else:
        print("❌ Choix invalide.")

#Fermeture
conn.close()