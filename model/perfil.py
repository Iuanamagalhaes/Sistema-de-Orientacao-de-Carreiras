from model.pessoa import Pessoa

class Perfil(Pessoa):
    # inicializa perfil herdando nome e idade da classe Pessoa
    def __init__(self, nome, idade):
        super().__init__(nome, idade)
        self.competencias = {}

    # adiciona ou atualiza uma competência no perfil
    def adicionar_competencia(self, nome, nivel):
        self.competencias[nome.lower()] = nivel

    # exibe todas as competências cadastradas
    def listar_competencias(self):
        print("\nCompetências:")
        for nome, nivel in self.competencias.items():
            print(f" - {nome.capitalize()}: {nivel}/10")

    # retorna o perfil em formato de dicionário
    def to_dict(self):
        return {
            "nome": self.nome,
            "idade": self.idade,
            "competencias": self.competencias
        }