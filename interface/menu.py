from model.perfil import Perfil
from service.bade_de_dados import salvar_perfil, carregar_perfis

class Menu:
    def __init__(self, ia_service):
        self.ia_service = ia_service
        self.perfil = None

    def exibir(self):
        while True:
            print("\n==== FUTURE AT WORK ====")
            print("1. Criar Perfil")
            print("2. Gerar Análise Inteligente (IA)")
            print("3. Ver Perfil Salvo")
            print("4. Sair")
            opcao = input("Opção: ")

            if opcao == "1":
                self.criar_perfil()
            elif opcao == "2":
                self.analisar_ia()
            elif opcao == "3":
                self.exibir_perfil_salvo()
            elif opcao == "4":
                print("Encerrando...")
                break
            else:
                print("Opção inválida!")

    def criar_perfil(self):
        nome = input("\nNome: ")
        idade = input("Idade: ")

        self.perfil = Perfil(nome, idade)

        print("\nAvalie suas competências de 0 a 10:")
        competencias = [
            "lógica", "programação", "matemática", "estatística", "análise de dados",
            "pensamento crítico", "design", "cibersegurança", "machine learning",
            "computação em nuvem", "banco de dados", "automação",
            "criatividade", "comunicação", "empatia", "colaboração", "liderança",
            "adaptabilidade", "resolução de problemas", "organização",
            "tomada de decisão", "foco", "proatividade"
        ]

        for comp in competencias:
            try:
                nivel = int(input(f"{comp.capitalize()}: "))
            except:
                nivel = 0
            self.perfil.adicionar_competencia(comp, nivel)

        salvar_perfil(self.perfil.to_dict())

        print("\nPerfil criado e salvo com sucesso!")
        self.perfil.listar_competencias()

    def analisar_ia(self):
        if not self.perfil:
            print("\nCrie um perfil primeiro!")
            return

        print("\n=== Análise Inteligente (IA – Gemini) ===\n")
        resposta = self.ia_service.gerar_recomendacoes(self.perfil)
        print(resposta)

    def exibir_perfil_salvo(self):
        perfis = carregar_perfis()

        if not perfis:
            print("\nNenhum perfil salvo.")
            return

        perfil = perfis[0]

        print("\n=== PERFIL SALVO ===")
        print(f"Nome: {perfil['nome']}")
        print(f"Idade: {perfil['idade']}")
        print("Competências:")
        for c, n in perfil["competencias"].items():
            print(f" - {c.capitalize()}: {n}/10")