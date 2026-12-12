from operacoesbd import *

nomeUsuario = input("Digite seu nome: ").title()
print("\nOlá,", nomeUsuario + "!", "Seja bem-vindo ao Sistema de Ouvidoria Unifacisa!")

conexao = criarConexao('localhost', 'root', 'Admin!', 'ouvidoria_guilherme')

def listarReclamacoes(conexao):
    comandoListar = "select * from reclamacoes"
    reclamacoes = listarBancoDados(conexao, comandoListar)

    if len(reclamacoes) > 0:
        print("\n========== RECLAMAÇÕES REGISTRADAS ==========")
        for reclamacao in reclamacoes:
            print("\nCódigo:", reclamacao[0], "\nUsuário:", reclamacao[1], "\nReclamação:", reclamacao[2])

    else:
        print("\nNão existem reclamações registradas. Digite 2 para adicionar uma reclamação ou 7 para sair.")

def adicionarReclamacao(conexao):
    novaReclamacao = input("\nEscreva sua reclamação (máx 200 caracteres): ")

    comandoAdicionar = "insert into reclamacoes (nome_usuario, descricao) values (%s, %s)"
    dados = (nomeUsuario, novaReclamacao)
    resultado = insertNoBancoDados(conexao, comandoAdicionar, dados)

    print("\nReclamação registrada com sucesso!\nCódigo da reclamação:", resultado)

def pesquisarReclamacao(conexao):
    codigoReclamacao = int(input("\nDigite o código da reclamação que deseja pesquisar: "))

    comandoPesquisar = "select * from reclamacoes where codigo = %s"
    dados = (codigoReclamacao,)
    reclamacoes = listarBancoDados(conexao, comandoPesquisar, dados)

    if len(reclamacoes) > 0:
        for reclamacao in reclamacoes:
            print("\nReclamação localizada:", reclamacao[2], "\nCódigo:", reclamacao[0], "\nUsuário:", reclamacao[1])
    else:
        print("\nNenhuma reclamação registrada com esse código. Verifique o código ou digite 1 para listar as reclamações registradas.")

def removerReclamacao(conexao):
    codigoReclamacao = int(input("\nDigite o código da reclamação que deseja remover: "))

    comandoRemover = "delete from reclamacoes where codigo = %s"
    dados = (codigoReclamacao,)
    resultado = excluirBancoDados(conexao, comandoRemover, dados)

    if resultado > 0:
        print("\nReclamação removida com sucesso!")
    else:
        print("\nNão existe reclamação registrada com esse código. Verifique o código ou digite 1 para listar as reclamações registradas.")

def quantidadeReclamacoes(conexao):
    comandoQuantidade = "select * from reclamacoes"
    reclamacoes = listarBancoDados(conexao, comandoQuantidade)

    if len(reclamacoes) > 0:
        print("\nQuantidade de reclamações registradas:", len(reclamacoes))
    else:
        print("\nNão existem reclamações registradas. Digite 2 para adicionar uma reclamação ou 7 para sair.")

def alterarReclamacao(conexao):
    codigoReclamacao = int(input("\nDigite o código da reclamação que deseja alterar: "))

    comandoPesquisar = "select * from reclamacoes where codigo = %s"
    dados = (codigoReclamacao,)
    reclamacoes = listarBancoDados(conexao, comandoPesquisar, dados)

    if len(reclamacoes) > 0:
        novaReclamacao = input("\nDigite a nova reclamação: ")

        comandoAlterar = "update reclamacoes set descricao = %s where codigo = %s"
        dados = (novaReclamacao, codigoReclamacao)
        resultado = atualizarBancoDados(conexao, comandoAlterar, dados)

        if resultado > 0:
            print("\nReclamação alterada com sucesso!")

    else:
        print("\nNão existe reclamação registrada com esse código. Verifique o código ou digite 1 para listar as reclamações registradas.")

opcao = -1

while opcao != 7:

    print("\n1) Listar Reclamações\n2) Adicionar Reclamação\n3) Pesquisar Reclamação\n4) Remover Reclamação\n5) Quantidade de Reclamações\n6) Substituir Reclamação\n7) Sair")

    opcao = int(input("\nDigite uma opção: "))

    if opcao == 1:
        listarReclamacoes(conexao)

    elif opcao == 2:
        adicionarReclamacao(conexao)

    elif opcao == 3:
        pesquisarReclamacao(conexao)

    elif opcao == 4:
        removerReclamacao(conexao)

    elif opcao == 5:
        quantidadeReclamacoes(conexao)

    elif opcao == 6:
        alterarReclamacao(conexao)

    elif opcao == 7:
        print("\nObrigado por utilizar o Sistema de Ouvidoria Unifacisa!")
        encerrarConexao(conexao)

    else:
        print("\nVocê digitou uma opção inválida! Digite uma opção de 1 a 7.")