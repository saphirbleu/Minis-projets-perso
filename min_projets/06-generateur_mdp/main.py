from generateur import Generateur
from colorama import Fore, Style

print(Fore.CYAN + "🔐 Générateur de mot de passe sécurisé 🔐\n" + Style.RESET_ALL)

try:
    longueur = int(input("➡️  Longueur du mot de passe : "))
except ValueError:
    longueur = 8
    print("⚠️ Entrée invalide. Longueur par défaut : 8")

majuscules = input("Inclure des MAJUSCULES ? (o/n) : ").lower() == "o"
chiffres = input("Inclure des CHIFFRES ? (o/n) : ").lower() == "o"
symboles = input("Inclure des SYMBOLES ? (o/n) : ").lower() == "o"

# Création du générateur
gen = Generateur(longueur, majuscules, chiffres, symboles)

# Génération du mot de passe
mdp = gen.generer()
print(f"\n✅ Mot de passe généré : {mdp}")