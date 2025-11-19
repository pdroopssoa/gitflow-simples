class Usuario:
    def __init__(self, nome, email):
        self.nome = nome.title()
        self.email = email
        self.ativo = True
    def __str__(self):
        return f"{self.nome} ({self.email})"
