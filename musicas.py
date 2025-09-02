def carregar_musicas():
    musicas = []
    arquivo = open("C:/Users/candi/OneDrive/Documentos/FEI/spotifei/musicas.txt", "r")
    for linha in arquivo:
        partes = linha.strip().split(",")
        musicas.append(partes)
    arquivo.close()
    return musicas

def salvar_musica(nome, artista, genero):
    arquivo = open("C:/Users/candi/OneDrive/Documentos/FEI/spotifei/musicas.txt", "a")
    arquivo.write(nome + "," + artista + "," + genero + "\n")
    arquivo.close()

def buscar_musica(nome_busca, musicas):
    encontrou = False
    print("\nMúsicas encontradas:")
    for musica in musicas:
        nome = musica[0]
        artista = musica[1]
        genero = musica[2]
        if nome_busca.lower() in nome.lower():
            print("Nome:", nome, "| Artista:", artista, "| Gênero:", genero)
            encontrou = True
    if not encontrou:
        print("Nenhuma música encontrada.")

def listar_musicas(musicas):
    print("\nLista de todas as músicas cadastradas:")
    if len(musicas) == 0:
        print("Nenhuma música cadastrada.")
    else:
        for musica in musicas:
            print("Nome:", musica[0], "| Artista:", musica[1], "| Gênero:", musica[2])
    