import sqlite3

# Connection à la base de données
conn = sqlite3.connect("ma_base.db")

# Création du curseur
curseur = conn.cursor()

# Création de la table
curseur.execute("""
    CREATE TABLE IF NOT EXISTS utilisateurs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT,
        age INTEGER
    )
""")
conn.commit()  # Enregistrer les changements

# Ajouter utilisateurs
curseur.executemany("INSERT INTO utilisateurs (nom, age) VALUES (?, ?)", [("Codex", 25), ("Saphir", 22), ("Aria", 16)])
conn.commit()

# Lire les informations
curseur.execute("SELECT * FROM utilisateurs")
resultats = curseur.fetchall()

for ligne in resultats:
    print(ligne)
    
# Mettre à jour les informations
curseur.execute("UPDATE utilisateurs SET age = ? WHERE nom = ?", (26, "Nova"))
conn.commit()

# Fermer la connexion
conn.close()