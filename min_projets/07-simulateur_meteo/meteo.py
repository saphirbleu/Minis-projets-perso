import random
from datetime import datetime

class Journee:
    def __init__(self, date, temperature, humidite, condition):
        self.date = date
        self.temperature = temperature
        self.humidite = humidite
        self.condition = condition

    def __str__(self):
        return f"{self.date} | 🌡️ {self.temperature}°C | 💧 {self.humidite}% | ☁️ {self.condition}"


class Meteo:
    CONDITIONS = ["Ensoleillé", "Nuageux", "Pluvieux", "Orageux", "Neigeux", "Brumeux"]

    def __init__(self):
        self.historique = []

    def generer_journee(self):
        date = datetime.now().strftime("%Y-%m-%d %H:%M")
        temperature = round(random.uniform(-5, 40), 1)
        humidite = random.randint(20, 100)
        condition = random.choice(self.CONDITIONS)
        journee = Journee(date, temperature, humidite, condition)
        self.historique.append(journee)
        return journee

    def sauvegarder(self, fichier="historique_meteo.txt"):
        with open(fichier, "a", encoding="utf-8") as f:
            for j in self.historique:
                f.write(str(j) + "\n")
        self.historique.clear()