from bibliotheque import Bibliotheque
from livre import Livre
from utilisateur import Utilisateur

# Création d'une bibliothèque
biblio = Bibliotheque()

# Ajout de quelques livres
biblio.ajouter_livre(Livre("Les Misérables", "Victor Hugo"))
biblio.ajouter_livre(Livre("Le Petit Prince", "Antoine de Saint-Exupéry"))
biblio.ajouter_livre(Livre("L'Étranger", "Albert Camus"))

# Création d’un utilisateur
user = Utilisateur("Noélie")

# Affichage des livres
biblio.afficher_livres()

# Emprunt
user.emprunter(biblio.livres[0])
biblio.afficher_livres()

# Retour du livre
user.retourner(biblio.livres[0])
biblio.afficher_livres()