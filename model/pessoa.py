class Pessoa:
    # inicializa a pessoa com nome e idade
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    # retorna representação simples da pessoa
    def __str__(self):
        return f"{self.nome}, {self.idade} anos"