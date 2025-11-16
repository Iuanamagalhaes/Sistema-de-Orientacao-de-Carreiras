from model.perfil import Perfil
from service.base_de_dados import salvar_perfil, carregar_perfis

class Menu:
    def __init__(self, ia_service):
        # inicializa o menu com o serviço de ia e o perfil vazio
        self.ia_service = ia_service
        self.perfil = None

    def exibir(self):
        # loop principal para exibir o menu e capturar opções do usuário
        while True:
            print("\n+-----------------------------------+")
            print("|           FUTURE AT WORK          |")
            print("| 1. Criar Perfil                   |")
            print("| 2. Gerar Análise Inteligente (IA) |")
            print("| 3. Ver Perfil Salvo               |")
            print("| 4. Sair                           |")
            print("+-----------------------------------+")
            opcao = input("Opção: ")

            # direciona a execução conforme a opção escolhida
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
        # coleta nome e idade do usuário
        nome = input("\nNome: ")
        idade = input("Idade: ")

        # cria o objeto perfil com nome e idade
        self.perfil = Perfil(nome, idade)

        print("\nAvalie suas competências de 0 a 10:")
        competencias = [
            "lógica", "programação", "matemática", "análise de dados",
            "pensamento crítico", "cibersegurança", "machine learning",
            "computação em nuvem", "banco de dados", "automação",
            "criatividade", "comunicação", "colaboração",
            "adaptabilidade", "resolução de problemas", "organização",
            "tomada de decisão", "proatividade"
        ]

        # coleta e valida os níveis de cada competência
        for comp in competencias:
            valor = input(f"{comp.capitalize()}: ")

            # validação para caso o usuário não digite um valor numérico
            if not valor.isdigit():
                print(f"\nValor inválido para '{comp}'. Digite apenas números entre 0 e 10.")
                exit()
            nivel = int(valor)

            # validação para digitar apenas um número entre 0 e 10
            if nivel < 0 or nivel > 10:
                print(f"\nValor inválido para '{comp}'. O nível deve ser entre 0 e 10.")
                exit()

            # adiciona a competência validada no perfil
            self.perfil.adicionar_competencia(comp, nivel)
        salvar_perfil(self.perfil.to_dict())    

    def analisar_ia(self):
        # impede análise caso nenhum perfil tenha sido criado
        if not self.perfil:
            print("\nCrie um perfil primeiro!")
            return

        # solicita análise para a ia e exibe o resultado
        print("\nAnálise Inteligente\n")
        resposta = self.ia_service.gerar_recomendacoes(self.perfil)
        print(resposta)

    def exibir_perfil_salvo(self):
        # carrega perfis armazenados na base local
        perfis = carregar_perfis()

        if not perfis:
            print("\nNenhum perfil salvo.")
            return

        # exibe o primeiro perfil salvo
        perfil = perfis[0]
        
        print("\n+---------------------+")
        print("    Perfil Salvo     ")
        print(f"Nome: {perfil['nome']}")
        print(f"Idade: {perfil['idade']}")
        print("Competências:")
        for c, n in perfil["competencias"].items():
            print(f" - {c.capitalize()}: {n}/10")
        print("+---------------------+")