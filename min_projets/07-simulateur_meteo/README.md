# 🌦️ Simulateur de Météo Simple

Ce mini-projet génère des conditions météo aléatoires (température, humidité, état du ciel) et les enregistre dans un fichier texte.

## 🚀 Fonctionnalités
- Génération aléatoire de :
  - Température (-5 à 40°C)
  - Taux d’humidité (20 à 100%)
  - Condition météo (soleil, pluie, neige…)
- Sauvegarde automatique dans `historique_meteo.txt`

## 🧠 Concepts abordés
- Programmation orientée objet (`Meteo`, `Journee`)
- Génération aléatoire (`random`)
- Manipulation de fichiers (`open`, `write`)
- Gestion des dates (`datetime`)
- Couleurs en console (`colorama`)

## 🏃 Exécution

```bash
cd simulateur_meteo
python main.py