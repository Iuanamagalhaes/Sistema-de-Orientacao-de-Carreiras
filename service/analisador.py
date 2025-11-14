class Analisador:
    def __init__(self, carreiras, ia_service=None):
        self.carreiras = carreiras
        self.ia_service = ia_service

    def gerar_recomendacoes_classicas(self, perfil):
        resultados = []
        for carreira in self.carreiras:
            score = carreira.calcular_compatibilidade(perfil)
            resultados.append((carreira, score))

        resultados.sort(key=lambda x: x[1], reverse=True)
        return resultados[:3]

    def gerar_recomendacoes_ia(self, perfil):
        if not self.ia_service:
            raise Exception("IAService não configurado.")
        return self.ia_service.gerar_recomendacoes(perfil)