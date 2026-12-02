from usuario import criarUsuario, editarUsuario, deletarUsuario, listarUsuario, listarTodosUsuarios
from favoritos import criarFavorito, editarFavorito, deletarFavorito, listarFavorito, listarTodosFavoritos
from produto import criarProduto, editarProduto, deletarProduto, listarProduto, listarTodosProdutos
from vendedor import criarVendedor, editarVendedor, deletarVendedor, listarVendedor, listarTodosVendedores
from compra import criarCompra, editarCompra, deletarCompra, listarCompra, listarTodasCompras
from sessao import verificarSessao, verificarUsuarios, login, logout
from sincBDs import sinc_bds


print('-------- Redis -----------')

usuario_email = None

def menuAcoes():
    global usuario_email
    sessao_ativa = verificarSessao(usuario_email)

    if not sessao_ativa:
        print("Sessão encerrada. Faça login novamente")
        usuario_email = None
        inicio()
    
    print('\nEscolha uma opção: ')
    print('''
        1 - Criar
        2 - Atualizar
        3 - Deletar
        4 - Listar um em especifico
        5 - Listar  todos
        0 - Sair
    ''')
    escolha = int(input("Opção escolhida: "))
    return escolha
def main():
    while True:
        print('\nQual coleção deseja gerenciar?')
        print('''
            1 - Usuário
            2 - Vendedor
            3 - Produto
            4 - Compra
            5 - Favorito
            6 - Sincronizar Redis com o MongoDB
            0 - Sair
        ''')

        escolha = int(input("Opção escolhida: "))

        match escolha:
            case 1:
                acao = menuAcoes()
                match acao:
                    case 1:
                        criarUsuario()
                    case 2:
                        editarUsuario()
                    case 3:
                        deletarUsuario()
                    case 4:
                        listarUsuario()
                    case 5:
                        listarTodosUsuarios()
            case 2:
                acao = menuAcoes()
                match acao:
                    case 1:
                        criarVendedor()
                    case 2:
                        editarVendedor()
                    case 3:
                        deletarVendedor()
                    case 4:
                        listarVendedor()
                    case 5:
                        listarTodosVendedores()
            case 3:
                acao = menuAcoes()
                match acao:
                    case 1:
                        criarProduto()
                    case 2:
                        editarProduto()
                    case 3:
                        deletarProduto()
                    case 4:
                        listarProduto()
                    case 5:
                        listarTodosProdutos()
            case 4:
                acao = menuAcoes()
                match acao:
                    case 1:
                        criarCompra()
                    case 2:
                        editarCompra()
                    case 3:
                        deletarCompra()
                    case 4:
                        listarCompra()
                    case 5:
                        listarTodasCompras()
            case 5:
                acao = menuAcoes()
                match acao:
                    case 1:
                        criarFavorito()
                    case 2:
                        editarFavorito()
                    case 3:
                        deletarFavorito()
                    case 4:
                        listarFavorito()
                    case 5:
                        listarTodosFavoritos()
            case 6:
                sinc_bds()
            case 0:
                logout(usuario_email)
                break
            case _:
                print('Opção não invalida!')
                
def inicio():
    print('-------- Mercado Livre -----------')
    verificarUsuarios()
    
    global usuario_email
    
    execucao = True
    
    while execucao:
        print(''' O que deseja fazer?
    1 - Login
    2 - Cadastro
    0 - Encerrar aplicação 
        ''')
        
        escolha = int(input('Opção escolhida: '))

        match escolha:
            case 1:
                print("Faça seu login para entrar no sistema:")
                email = input(("Digite seu email: "))
                senha = input(("Digite sua senha: "))
                
                is_authenticated = login(email, senha)
                
                if is_authenticated:
                    print("Login realizado com sucesso!")
                    usuario_email = email
                    
                    execucao = False
                    
                    main()
            case 2:
                criarUsuario()
            case 0:
                print("Encerrando....")
                execucao = False
            case _:
                print('Opção não entendida!')

inicio()
            