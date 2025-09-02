def carregar_playlists():
    playlists = []  
    arquivo = open("C:/Users/candi/OneDrive/Documentos/FEI/spotifei/playlist.txt", "r")
    for linha in arquivo:
        partes = linha.strip().split(":")
        nome = partes[0]
        if len(partes) > 1 and partes[1] != "":
            musicas = partes[1].split(",")
        else:
            musicas = []
        playlists.append([nome, musicas])
    arquivo.close()
    return playlists

def salvar_playlists(playlists):
    arquivo = open("playlist.txt", "w")
    for item in playlists:
        nome = item[0]
        musicas = item[1]
        linha = nome + ":" + ",".join(musicas) + "\n"
        arquivo.write(linha)
    arquivo.close()

def criar_playlist(playlists):
    nome = input("Nome da nova playlist: ")
    existe = False
    for item in playlists:
        if item[0] == nome:
            existe = True
    if existe:
        print("Já existe essa playlist.")
    else:
        playlists.append([nome, []])
        salvar_playlists(playlists)
        print("Playlist criada!")

def adicionar_musica(playlists):
    nome = input("Nome da playlist: ")
    achou = False
    for item in playlists:
        if item[0] == nome:
            musica = input("Música para adicionar: ")
            item[1].append(musica)
            achou = True
    if achou:
        salvar_playlists(playlists)
        print("Música adicionada!")
    else:
        print("Playlist não encontrada.")

def remover_musica(playlists):
    nome = input("Nome da playlist: ")
    achou = False
    for item in playlists:
        if item[0] == nome:
            if not item[1]:
                print("A playlist está vazia.")
                return
            print("Músicas na playlist:")
            for m in item[1]:
                print("-", m)
            musica_para_remover = input("Digite o nome da música que deseja remover: ")
            if musica_para_remover in item[1]:
                item[1].remove(musica_para_remover)
                salvar_playlists(playlists)
                print(f"Música '{musica_para_remover}' removida da playlist.")
            else:
                print("Música não encontrada na playlist.")
            achou = True
            break
    if not achou:
        print("Playlist não encontrada.")

def excluir_playlist(playlists):
    nome = input("Nome da playlist para excluir: ")
    achou = False
    for item in playlists:
        if item[0] == nome:
            achou = True
            confirm = input(f"Tem certeza que deseja excluir a playlist '{nome}'? (s/n): ").lower()
            if confirm == 's':
                playlists.remove(item)
                salvar_playlists(playlists)
                print("Playlist excluída.")
            else:
                print("Exclusão cancelada.")
            break
    if not achou:
        print("Playlist não encontrada.")

def editar_nome_playlist(playlists):
    nome = input("Nome da playlist que deseja editar: ")
    achou = False
    for item in playlists:
        if item[0] == nome:
            novo_nome = input("Digite o novo nome da playlist: ")
            existe = any(p[0] == novo_nome for p in playlists)
            if existe:
                print("Já existe uma playlist com esse nome.")
            else:
                item[0] = novo_nome
                salvar_playlists(playlists)
                print("Nome da playlist atualizado.")
            achou = True
            break
    if not achou:
        print("Playlist não encontrada.")

def ver_playlists(playlists):
    for item in playlists:
        nome = item[0]
        musicas = item[1]
        print("\nPlaylist:", nome)
        for m in musicas:
            print("-", m)
