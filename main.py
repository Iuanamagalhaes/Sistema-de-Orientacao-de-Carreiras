from service.ia_service import IAService
from interface.menu import Menu

def main():
    ia = IAService()
    menu = Menu(ia)
    menu.exibir()

if __name__ == "__main__":
    main()