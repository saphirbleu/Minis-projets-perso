class Livre:
    def __init__(self, titre, auteur):
        self.titre = titre
        self.auteur = auteur
        self.emprunte_par = None

    def est_disponible(self):
        return self.emprunte_par is None

    def __str__(self):
        statut = "✅ Disponible" if self.est_disponible() else f"❌ Emprunté par {self.emprunte_par.nom}"
        return f"{self.titre} - {self.auteur} ({statut})"