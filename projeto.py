from usuarios import carregar_usuarios, salvar_usuario, cadastrar_usuario, fazer_login
from musicas import carregar_musicas, salvar_musica, buscar_musica, listar_musicas
from curtidasehistorico import curtir_musica, descurtir_musica, ver_musicas_curtidas, ver_musicas_descurtidas
from playlist import carregar_playlists, criar_playlist, adicionar_musica, ver_playlists, remover_musica, excluir_playlist, editar_nome_playlist

usuarios, senhas = carregar_usuarios()
musicas = carregar_musicas()
usuario_logado = None

while not usuario_logado:
    print("\n[1] Cadastrar")
    print("[2] Login")
    opcao = input("Escolha: ")
    if opcao == '1':
        usuarios, senhas = cadastrar_usuario(usuarios, senhas)
    elif opcao == '2':
        usuario_logado = fazer_login(usuarios, senhas)

playlists = carregar_playlists()

while True:
    print(f"\nBem-vindo(a), {usuario_logado}")
    print("[1] Curtir Música")
    print("[2] Descurtir Música")
    print("[3] Ver Curtidas")
    print("[4] Ver Descurtidas")
    print("[5] Salvar Música")
    print("[6] Buscar Música")
    print("[7] Listar Músicas")
    print("[8] Criar Playlist")
    print("[9] Adicionar Música à Playlist")
    print("[10] Remover Música da Playlist")
    print("[11] Excluir Playlist")
    print("[12] Editar Nome da Playlist")
    print("[13] Ver Playlists")
    print("[0] Sair")
    opcao = input("Escolha: ")

    if opcao == '1':
        curtir_musica()
    elif opcao == '2':
        descurtir_musica()
    elif opcao == '3':
        ver_musicas_curtidas()
    elif opcao == '4':
        ver_musicas_descurtidas()
    elif opcao == '5':
        nome = input("Digite o nome da música que deseja salvar: ")
        artista = input("Digite o nome do artista: ")
        genero = input("Digite qual o gênero da música: ")
        salvar_musica(nome, artista, genero)
        musicas.append([nome, artista, genero])
    elif opcao == '6':
        nome_busca = input("Digite o nome da música para buscar: ")
        buscar_musica(nome_busca, musicas)
    elif opcao == '7':
        listar_musicas(musicas)
    elif opcao == '8':
        criar_playlist(playlists)
    elif opcao == '9':
        adicionar_musica(playlists)
    elif opcao == '10':
        remover_musica(playlists)
    elif opcao == '11':
        excluir_playlist(playlists)
    elif opcao == '12':
        editar_nome_playlist(playlists)
    elif opcao == '13':
        ver_playlists(playlists)
    elif opcao == '0':
        print("Saindo...")
        break
    else:
        print("Opção inválida, tente novamente.")
