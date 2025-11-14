class Competencia:
    def __init__(self, nome, tipo):
        self.nome = nome
        self.tipo = tipo

    def __repr__(self):
        return f"{self.nome.capitalize()} ({self.tipo})"