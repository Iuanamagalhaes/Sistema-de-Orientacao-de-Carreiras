from model.pessoa import Pessoa

class Perfil(Pessoa):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)
        self.competencias = {}

    def adicionar_competencia(self, nome, nivel):
        self.competencias[nome.lower()] = nivel

    def listar_competencias(self):
        print("\nCompetências:")
        for nome, nivel in self.competencias.items():
            print(f" - {nome.capitalize()}: {nivel}/10")

    def to_dict(self):
        return {
            "nome": self.nome,
            "idade": self.idade,
            "competencias": self.competencias
        }