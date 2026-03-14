from carnet import Carnet

def menu():
    carnet = Carnet()

    while True:
        print("\n📒 --- CARNET DE CONTACTS --- 📒")
        print("1️⃣  Ajouter un contact")
        print("2️⃣  Supprimer un contact")
        print("3️⃣  Rechercher un contact")
        print("4️⃣  Afficher tous les contacts")
        print("5️⃣  Quitter")

        choix = input("👉 Choisissez une option : ")

        if choix == "1":
            nom = input("Nom : ")
            tel = input("Téléphone : ")
            mail = input("Email : ")
            carnet.ajouter_contact(nom, tel, mail)
            print("✅ Contact ajouté avec succès !")

        elif choix == "2":
            nom = input("Nom du contact à supprimer : ")
            carnet.supprimer_contact(nom)
            print("🗑️ Contact supprimé !")

        elif choix == "3":
            nom = input("Nom à rechercher : ")
            resultats = carnet.rechercher_contact(nom)
            if resultats:
                for c in resultats:
                    print(c)
            else:
                print("❌ Aucun contact trouvé.")

        elif choix == "4":
            carnet.afficher_contacts()

        elif choix == "5":
            print("👋 Au revoir !")
            break

        else:
            print("⚠️ Choix invalide, réessayez.")

if __name__ == "__main__":
    menu()