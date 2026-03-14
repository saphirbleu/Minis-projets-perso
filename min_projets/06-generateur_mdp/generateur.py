import random
import string

class Generateur:
    def __init__(self, longueur=8, majuscules=True, chiffres=True, symboles=True):
        self.longueur = longueur
        self.majuscules = majuscules
        self.chiffres = chiffres
        self.symboles = symboles

    def generer(self):
        # Définir les caractères possibles
        caracteres = list(string.ascii_lowercase)
        
        if self.majuscules:
            caracteres += list(string.ascii_uppercase)
        if self.chiffres:
            caracteres += list(string.digits)
        if self.symboles:
            caracteres += list("!@#$%^&*()-_=+[]{};:,.?/")

        # Génération du mot de passe
        mot_de_passe = ''.join(random.choice(caracteres) for _ in range(self.longueur))
        return mot_de_passe