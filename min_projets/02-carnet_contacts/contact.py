class Contact:
    def __init__(self, nom, telephone, email):
        self.nom = nom
        self.telephone = telephone
        self.email = email

    def __str__(self):
        return f"{self.nom} | 📞 {self.telephone} | ✉️ {self.email}"