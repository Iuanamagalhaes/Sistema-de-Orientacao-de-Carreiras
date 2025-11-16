# importa a ia e o menu
from service.ia_service import IAService
from interface.menu import Menu

# inicializa os serviços e executa o menu
def main():
    ia = IAService()
    menu = Menu(ia)
    menu.exibir()

# executa o programa principal
if __name__ == "__main__":
    main()