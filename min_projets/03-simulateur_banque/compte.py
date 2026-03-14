class Compte:
    def __init__(self, numero, solde=0.0):
        self.numero = numero
        self.solde = solde

    def deposer(self, montant):
        if montant > 0:
            self.solde += montant
            print(f"✅ Dépôt de {montant} effectué. Nouveau solde : {self.solde} €")
        else:
            print("❌ Le montant doit être positif.")

    def retirer(self, montant):
        if 0 < montant <= self.solde:
            self.solde -= montant
            print(f"💸 Retrait de {montant} effectué. Nouveau solde : {self.solde} €")
        else:
            print("❌ Fonds insuffisants ou montant invalide.")

    def afficher_solde(self):
        print(f"💰 Solde du compte {self.numero} : {self.solde} €")