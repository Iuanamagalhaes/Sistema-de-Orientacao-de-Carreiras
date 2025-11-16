class Competencia:
    # inicializa a competência com nome e tipo
    def __init__(self, nome, tipo):
        self.nome = nome
        self.tipo = tipo

    # retorna representação formatada da competência
    def __repr__(self):
        return f"{self.nome.capitalize()} ({self.tipo})"