import random

class JeuDuPendu:
    def __init__(self, fichier_mots):
        with open(fichier_mots, 'r', encoding='utf-8') as f:
            self.mots = [mot.strip().upper() for mot in f.readlines()]
        self.mot_a_deviner = random.choice(self.mots)
        self.mot_trouve = ["_"] * len(self.mot_a_deviner)
        self.vies = 6
        self.lettres_essayees = []

    def afficher_etat(self):
        print("\nMot à deviner : ", " ".join(self.mot_trouve))
        print(f"Vies restantes : {self.vies}")
        print("Lettres déjà essayées :", ", ".join(self.lettres_essayees))

    def jouer(self):
        print("=== 🎮 Bienvenue dans le jeu du Pendu ! ===")

        while self.vies > 0 and "_" in self.mot_trouve:
            self.afficher_etat()
            lettre = input("Propose une lettre : ").upper()

            if not lettre.isalpha() or len(lettre) != 1:
                print("⚠️ Saisis une seule lettre.")
                continue

            if lettre in self.lettres_essayees:
                print("⚠️ Tu as déjà essayé cette lettre.")
                continue

            self.lettres_essayees.append(lettre)

            if lettre in self.mot_a_deviner:
                print("✅ Bien joué !")
                for i, l in enumerate(self.mot_a_deviner):
                    if l == lettre:
                        self.mot_trouve[i] = lettre
            else:
                print("❌ Mauvaise lettre.")
                self.vies -= 1

        if "_" not in self.mot_trouve:
            print(f"\n🎉 Bravo ! Le mot était {self.mot_a_deviner}.")
        else:
            print(f"\n💀 Perdu... Le mot était {self.mot_a_deviner}.")

if __name__ == "__main__":
    jeu = JeuDuPendu("mots.txt")
    jeu.jouer()