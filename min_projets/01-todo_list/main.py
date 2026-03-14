import os

# =======================
# Classe Tâche
# =======================
class Tache:
    def __init__(self, description):
        self.description = description
        self.terminee = False

    def __str__(self):
        statut = "✅" if self.terminee else "❌"
        return f"{statut} {self.description}"


# =======================
# Classe Gestionnaire
# =======================
class Gestionnaire:
    def __init__(self, fichier):
        self.fichier = fichier
        self.taches = []
        self.charger_taches()

    def charger_taches(self):
        """Charge les tâches depuis un fichier texte"""
        if os.path.exists(self.fichier):
            with open(self.fichier, "r", encoding="utf-8") as f:
                for ligne in f:
                    desc, terminee = ligne.strip().split("|")
                    t = Tache(desc)
                    t.terminee = terminee == "1"
                    self.taches.append(t)

    def sauvegarder(self):
        """Sauvegarde les tâches dans un fichier texte"""
        with open(self.fichier, "w", encoding="utf-8") as f:
            for t in self.taches:
                f.write(f"{t.description}|{'1' if t.terminee else '0'}\n")

    def ajouter(self, description):
        self.taches.append(Tache(description))
        self.sauvegarder()
        print("🟢 Tâche ajoutée avec succès !")

    def afficher(self):
        if not self.taches:
            print("📭 Aucune tâche enregistrée.")
        else:
            print("\n📋 Liste des tâches :")
            for i, t in enumerate(self.taches, 1):
                print(f"{i}. {t}")

    def terminer(self, indice):
        try:
            self.taches[indice - 1].terminee = True
            self.sauvegarder()
            print("✅ Tâche marquée comme terminée !")
        except IndexError:
            print("⚠️ Numéro de tâche invalide.")

    def supprimer(self, indice):
        try:
            t = self.taches.pop(indice - 1)
            self.sauvegarder()
            print(f"🗑️ Tâche supprimée : {t.description}")
        except IndexError:
            print("⚠️ Numéro de tâche invalide.")


# =======================
# Programme principal
# =======================
def menu():
    print("\n=== 📝 GESTIONNAIRE DE TÂCHES ===")
    print("1️⃣  Ajouter une tâche")
    print("2️⃣  Voir les tâches")
    print("3️⃣  Marquer comme terminée")
    print("4️⃣  Supprimer une tâche")
    print("5️⃣  Quitter")


if __name__ == "__main__":
    gestionnaire = Gestionnaire("taches.txt")

    while True:
        menu()
        choix = input("👉 Choisis une option : ")

        if choix == "1":
            desc = input("Entre la description de la tâche : ")
            gestionnaire.ajouter(desc)

        elif choix == "2":
            gestionnaire.afficher()

        elif choix == "3":
            gestionnaire.afficher()
            try:
                num = int(input("Numéro de la tâche à terminer : "))
                gestionnaire.terminer(num)
            except ValueError:
                print("⚠️ Entrée invalide.")

        elif choix == "4":
            gestionnaire.afficher()
            try:
                num = int(input("Numéro de la tâche à supprimer : "))
                gestionnaire.supprimer(num)
            except ValueError:
                print("⚠️ Entrée invalide.")

        elif choix == "5":
            print("👋 À bientôt !")
            break
        else:
            print("⚠️ Choix invalide.")