import database.conexion 
import services.funcoes
import models.pessoa
import os
fun = services.funcoes()
con = database.conexion.Conexion()
pessoa = models.pessoa('','','',con)
con.criar_banco()
while True:
    fun.limpa_terminal()
    print("/-------------------Menu-------------------")
    print("|1 - Cadastrar pessoas                    |")
    print("|2 - Ver cadastros                        |")
    print("|3 - Encerrar                             |")
    print("------------------------------------------/")

    escolha = input("Digite a opção que deseja: ").strip()
    escolha = fun.escolha_usuario(escolha)
    if escolha is None:
        continue
    elif escolha == 3:
        break
    elif escolha == 1:
        nome = input("Digite um nome: ").strip()
        nome = fun.verifica_nome(nome)
        peso = input("Digite o peso: ").strip()
        peso = fun.verifica_peso(peso)
        altura = input("Digite a altura: ").strip()
        altura = fun.verifica_altura(altura)
        con.cadastrar_pessoas(nome,peso,altura)
    elif escolha == 2:
        while True:
            fun.limpa_terminal()
            print("/------------------Cadastros------------------------")
            print("")
            print(f"| {'CODIGO':^8} | {'NOME':^13} | {'ALTURA':^8} | {'PESO':^8} |")
            con.ver_pessoas()
            print("")
            print("---------------------------------------------------/")
            print("1 - Editar cadastro")
            print("2 - Excluir cadastro")
            print("3 - voltar")
            print("----------------------------------------------------")
            acao = input("Digite uma opção: ").strip()
            acao = fun.escolha_usuario(acao)
            if acao == 1:
                print("")
                print("")
                print("==================Editar===================")
                print("Digite qual o codigo do cadastro:")
                atualiza = input().strip() 
                atualiza = fun.formatar_numero(atualiza)
                pessoa = con.ver_pessoa(atualiza)
                if not atualiza == None:
                    while True:
                        print(f"Nome antigo = {pessoa['cad_nome']}")
                        nome = input("Digite um nome: ").strip()
                        nome = fun.verifica_nome(nome)
                        print(f"Peso antigo = {pessoa['cad_peso']}")
                        peso = input("Digite o peso: ").strip()
                        peso = fun.verifica_peso(peso)
                        print(f"Altura antiga = {pessoa['cad_altura']}")
                        altura = input("Digite a altura: ").strip()
                        altura = fun.verifica_altura(altura)

                        print(f"Novo nome: {nome}")
                        print(f"Novo peso: {peso}")
                        print(f"Novo altura: {altura}")
                        choice = input("Serao esses dados para editar o cadastro:(s/n)").strip().lower()
                        escolhas = ['s','sim','si']
                        if choice in escolhas:
                            break
                    if(con.atualizar(atualiza,nome,altura,peso)):
                        print("Atualizado com sucesso")
                        input("Pressione ENTER....  ")
            elif acao == 2:
                print("")
                print("")
                print("==================Exlusão===================")
                print("Digite qual o codigo do cadastro:")
                delecao = input().strip()
                delecao = fun.formatar_numero(delecao)
                if not delecao == None:
                    if(con.exclusao(delecao)):
                        print("Exclusão realizada com sucesso")
                        input("Pressione ENTER...    ")
            elif acao == 3:
                break  
    else:
        pass