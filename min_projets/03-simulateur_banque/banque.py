import json
from client import Client

class Banque:
    def __init__(self, fichier="data.json"):
        self.fichier = fichier
        self.clients = self.charger_donnees()

    def charger_donnees(self):
        try:
            with open(self.fichier, "r") as f:
                data = json.load(f)
                return [Client.from_dict(c) for c in data]
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def sauvegarder_donnees(self):
        with open(self.fichier, "w") as f:
            json.dump([c.to_dict() for c in self.clients], f, indent=4)

    def creer_compte(self, nom, mot_de_passe):
        if any(c.nom == nom for c in self.clients):
            print("⚠️ Ce nom d'utilisateur existe déjà.")
            return
        nouveau = Client(nom, mot_de_passe)
        self.clients.append(nouveau)
        self.sauvegarder_donnees()
        print("✅ Compte créé avec succès !")

    def connexion(self, nom, mot_de_passe):
        for c in self.clients:
            if c.nom == nom and c.mot_de_passe == mot_de_passe:
                print(f"👋 Bienvenue {c.nom} !")
                return c
        print("❌ Identifiants incorrects.")
        return None