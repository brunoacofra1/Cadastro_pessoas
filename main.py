from database.conexion  import Conexion
from services import funcoes
from models.pessoa import Pessoa
fun = funcoes
con = Conexion()
pessoa = Pessoa('','','',con)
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
        nova_pessoa = Pessoa(nome,peso,altura,con)
        nova_pessoa.cadastrar_pessoas()
    elif escolha == 2:
        while True:
            fun.limpa_terminal()
            print("/------------------Cadastros------------------------")
            print("")
            print(f"| {'CODIGO':^8} | {'NOME':^13} | {'ALTURA':^8} | {'PESO':^8} |")
            pessoa.ver_pessoas()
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
                pessoas = pessoa.ver_pessoa(atualiza)
                if not atualiza == None:
                    while True:
                        print(f"Nome antigo = {pessoas['cad_nome']}")
                        nome = input("Digite um nome: ").strip()
                        nome = fun.verifica_nome(nome)
                        print(f"Peso antigo = {pessoas['cad_peso']}")
                        peso = input("Digite o peso: ").strip()
                        peso = fun.verifica_peso(peso)
                        print(f"Altura antiga = {pessoas['cad_altura']}")
                        altura = input("Digite a altura: ").strip()
                        altura = fun.verifica_altura(altura)

                        print(f"Novo nome: {nome}")
                        print(f"Novo peso: {peso}")
                        print(f"Novo altura: {altura}")
                        choice = input("Serao esses dados para editar o cadastro:(s/n)").strip().lower()
                        escolhas = ['s','sim','si']
                        if choice in escolhas:
                            break
                    if(pessoa.atualizar(atualiza,nome,altura,peso)):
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
                    if(pessoa.exclusao(delecao)):
                        print("Exclusão realizada com sucesso")
                        input("Pressione ENTER...    ")
            elif acao == 3:
                break  
    else:
        pass