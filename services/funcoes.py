import os
def verifica_nome(nome)-> str:
    while True:
        if nome != "":
            return nome
        print("nome Invalido!!!!! - Digite outro")
        nome = input("Digite o Nome: ").strip()   
def verifica_peso(peso) -> float:
    while True:
        try:
            peso = float(peso.replace(",","."))

            if not 1<=peso<=600:
                print ("[Erro] peso invalido - Digite novamente")
                peso = input("Digite um Peso: ").strip()
            else:
                return peso
        except ValueError as e:
            print ("[Erro] peso invalido - Digite novamente") 
            peso = input("Digite um Peso: ").strip()
def verifica_altura(altura) -> float:
    while True:
        try:
            altura = float(altura.replace(",","."))
            if not 0.54 <altura<=2.52:
                print('[Erro] altura invalida - Digite a altura novamente')   
                altura = input("Digite  altura: ").strip()  
            else:
                return altura   
        except ValueError as e:
            print('[Erro] altura invalida - Digite a altura novamente')   
            altura = input("Digite  altura: ").strip()  
def limpa_terminal():
    os.system("cls")
def escolha_usuario(escolha):
    try: 
        escolha = int(escolha)
        if not 1<= escolha <= 3 :
            print(f"[Erro] Você digitou um numero ({escolha})porem fora das opções")
            input('Aperte ENTER Para tentar novamente...')
            return None
        return escolha
    except ValueError:
        print(f"[Erro] Você nao digitou um numero ")
        input('Aperte ENTER Para tentar novamente...')
        return None
def formatar_numero(number):
    try:
        number = int(number)
        if number <= 0:
            print("[Erro] Você digitou um id invalido")
            input("Pressione ENTER....")
            return None
        return number
    except ValueError:
        print("[Erro] Você nao digitou um numero....")
        input("Pressione ENTER....")
        return None