class Bibliotheque:
    def __init__(self):
        self.livres = []

    def ajouter_livre(self, livre):
        self.livres.append(livre)
        print(f"➕ Livre '{livre.titre}' ajouté à la bibliothèque.")

    def afficher_livres(self):
        print("\n📚 Liste des livres :")
        for livre in self.livres:
            print("-", livre)