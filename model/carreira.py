class Carreira:
    def __init__(self, nome, tipo, competencias_requeridas, trilhas):
        self.nome = nome
        self.tipo = tipo  # tecnologica | criativa | analitica
        self.competencias_requeridas = competencias_requeridas
        self.trilhas = trilhas

    def calcular_compatibilidade(self, perfil):
        base = self._calcular_basico(perfil)

        if self.tipo == "tecnologica":
            bonus = perfil.competencias.get("lógica", 0) * 0.5

        elif self.tipo == "criativa":
            bonus = perfil.competencias.get("criatividade", 0) * 0.7

        elif self.tipo == "analitica":
            bonus = perfil.competencias.get("matemática", 0) * 0.8

        else:
            bonus = 0

        return min(base + bonus, 100)

    def _calcular_basico(self, perfil):
        total, soma = 0, 0
        for comp, nivel_req in self.competencias_requeridas.items():
            total += 1
            soma += min(perfil.competencias.get(comp, 0) / nivel_req, 1)
        return round((soma / total) * 100, 2)