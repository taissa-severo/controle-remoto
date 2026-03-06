from televisor import Televisor
from controleRemoto import ControleRemoto

tv = Televisor("SONY", "SONY-123")
controle = ControleRemoto(tv)

while True:
    print("===== CONTROLE DA TV =====")
    print("1 - Ligar TV")
    print("2 - Desligar TV")
    print("3 - Aumentar volume")
    print("4 - Diminuir volume")
    print("5 - Mute")
    print("6 - Sintonizar canal")
    print("7 - Trocar canal")
    print("8 - Mostrar status")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        controle.ligar()

    elif opcao == "2":
        controle.desligar()

    elif opcao == "3":
        controle.aumentaVolume()

    elif opcao == "4":
        controle.diminuiVolume()

    elif opcao == "5":
        controle.mute()

    elif opcao == "6":
        canal = input("Digite o nome do canal: ")
        controle.sintonizaCanal(canal)

    elif opcao == "7":
        canal = input("Digite o canal: ")
        controle.trocaCanal(canal)

    elif opcao == "8":
        tv.mostrarStatus()

    elif opcao == "0":
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida")