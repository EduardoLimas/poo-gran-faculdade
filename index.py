from itertools import product

from classes.Produto import Produto

def menu():
    print()
    print('1 - Listar Produtos')
    print('2 - Cadastrar Produto')
    print('3 - Alterar Produtos')
    print('4 - Remover Produto')
    print('0 - Sair')
    print()

opcao = 1

while opcao !=0:
    menu()
    opcao = int(input('Escolha uma opção: '))
    match opcao:
        case 1:
            print('*'*90)
            Produto.listarTodos()
            print('*' * 90)
        case 2:
            codigo = input('Digite o código do produto: ')
            nome = input('Didige o nome do produto: ')
            quantidade = input('Digite a quantidade: ')
            preco = input('Digite o preço do produto: R$ ')
            produto = Produto(codigo, nome, quantidade, preco)
            produto.inserir()

        case 3:
            Produto.listarTodos()
            selecionado = int(input('Qual item deseja alterar? '))
            item = Produto.consultar(selecionado)
            quantidade = int(input('Qual a nova quantidade? '))
            valor = int(input('Qual o novo valor? '))
            produto = Produto(item["codigo"], item["nome"], quantidade, valor)
            produto.alterar(selecionado)

        case 4:
            Produto.listarTodos()
            selecionado = int(input('Qual item deseja excluir? '))
            Produto.excluir(selecionado)


