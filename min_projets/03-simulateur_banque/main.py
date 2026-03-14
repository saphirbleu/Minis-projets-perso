from banque import Banque

def menu_principal():
    banque = Banque()

    while True:
        print("\n🏦 --- BANQUE PYTHON --- 🏦")
        print("1️⃣  Créer un compte")
        print("2️⃣  Se connecter")
        print("3️⃣  Quitter")

        choix = input("👉 Choisissez une option : ")

        if choix == "1":
            nom = input("Nom d'utilisateur : ")
            mdp = input("Mot de passe : ")
            banque.creer_compte(nom, mdp)

        elif choix == "2":
            nom = input("Nom d'utilisateur : ")
            mdp = input("Mot de passe : ")
            client = banque.connexion(nom, mdp)
            if client:
                menu_client(banque, client)

        elif choix == "3":
            print("👋 Merci d’avoir utilisé la Banque Python.")
            break
        else:
            print("⚠️ Choix invalide.")

def menu_client(banque, client):
    while True:
        print(f"\n👤 Menu de {client.nom}")
        print("1️⃣  Voir solde")
        print("2️⃣  Dépôt")
        print("3️⃣  Retrait")
        print("4️⃣  Déconnexion")

        choix = input("👉 Votre choix : ")

        if choix == "1":
            client.compte.afficher_solde()
        elif choix == "2":
            montant = float(input("Montant à déposer : "))
            client.compte.deposer(montant)
            banque.sauvegarder_donnees()
        elif choix == "3":
            montant = float(input("Montant à retirer : "))
            client.compte.retirer(montant)
            banque.sauvegarder_donnees()
        elif choix == "4":
            print("🔒 Déconnexion réussie.")
            break
        else:
            print("⚠️ Choix invalide.")