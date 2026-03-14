import json
from contact import Contact

class Carnet:
    def __init__(self, fichier="contacts.json"):
        self.fichier = fichier
        self.contacts = self.charger_contacts()

    def charger_contacts(self):
        try:
            with open(self.fichier, "r") as f:
                data = json.load(f)
                return [Contact(**c) for c in data]
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def sauvegarder_contacts(self):
        with open(self.fichier, "w") as f:
            json.dump([c.__dict__ for c in self.contacts], f, indent=4)

    def ajouter_contact(self, nom, telephone, email):
        self.contacts.append(Contact(nom, telephone, email))
        self.sauvegarder_contacts()

    def supprimer_contact(self, nom):
        self.contacts = [c for c in self.contacts if c.nom.lower() != nom.lower()]
        self.sauvegarder_contacts()

    def rechercher_contact(self, nom):
        return [c for c in self.contacts if nom.lower() in c.nom.lower()]

    def afficher_contacts(self):
        if not self.contacts:
            print("Aucun contact enregistré.")
        else:
            for c in self.contacts:
                print(c)