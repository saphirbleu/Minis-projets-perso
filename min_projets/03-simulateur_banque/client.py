from compte import Compte

class Client:
    def __init__(self, nom, mot_de_passe, compte=None):
        self.nom = nom
        self.mot_de_passe = mot_de_passe
        self.compte = compte or Compte(numero=f"CPT-{nom[:3].upper()}", solde=0.0)

    def to_dict(self):
        return {
            "nom": self.nom,
            "mot_de_passe": self.mot_de_passe,
            "compte": {
                "numero": self.compte.numero,
                "solde": self.compte.solde
            }
        }

    @staticmethod
    def from_dict(data):
        compte = Compte(numero=data["compte"]["numero"], solde=data["compte"]["solde"])
        return Client(nom=data["nom"], mot_de_passe=data["mot_de_passe"], compte=compte)