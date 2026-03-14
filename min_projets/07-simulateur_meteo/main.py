from meteo import Meteo
from colorama import Fore, Style

print(Fore.CYAN + "🌤️  Simulateur de Météo Simple" + Style.RESET_ALL)
print("Génère des conditions météo aléatoires !\n")

meteo = Meteo()

while True:
    choix = input("➡️  Générer une nouvelle journée ? (o/n) : ").lower()
    if choix == "o":
        journee = meteo.generer_journee()
        print(Fore.YELLOW + f"\n{journee}\n" + Style.RESET_ALL)
    else:
        print("\n💾 Sauvegarde de l'historique...")
        meteo.sauvegarder()
        print(Fore.GREEN + "✅ Données sauvegardées dans 'historique_meteo.txt'." + Style.RESET_ALL)
        break