class Utilisateur:
    def __init__(self, nom):
        self.nom = nom
        self.livres_empruntes = []

    def emprunter(self, livre):
        if livre.est_disponible():
            livre.emprunte_par = self
            self.livres_empruntes.append(livre)
            print(f"📚 {self.nom} a emprunté le livre '{livre.titre}'.")
        else:
            print(f"⚠️ Le livre '{livre.titre}' est déjà emprunté.")

    def retourner(self, livre):
        if livre in self.livres_empruntes:
            livre.emprunte_par = None
            self.livres_empruntes.remove(livre)
            print(f"🔁 {self.nom} a rendu le livre '{livre.titre}'.")
        else:
            print(f"⚠️ {self.nom} n'a pas ce livre.")