def carregar_musicas():
    musicas = []
    arquivo = open("C:/Users/candi/OneDrive/Documentos/FEI/spotifei/musicas.txt", "r")
    for linha in arquivo:
        partes = linha.strip().split(",")
        musicas.append(partes[0]) 
    arquivo.close()
    return musicas

def carregar_lista(nome_arquivo):
    lista = []
    arquivo = open(nome_arquivo, "r")
    for linha in arquivo:
        lista.append(linha.strip())
    arquivo.close()
    return lista

def salvar_lista(nome_arquivo, lista):
    arquivo = open(nome_arquivo, "w")
    for item in lista:
        arquivo.write(item + "\n")
    arquivo.close()

def curtir_musica():
    musicas = carregar_musicas()
    curtidas = carregar_lista("C:/Users/candi/OneDrive/Documentos/FEI/spotifei/curtidas.txt")
    nome = input("Digite o nome da música que deseja curtir: ")

    if nome in musicas and nome not in curtidas:
        curtidas.append(nome)
        salvar_lista("C:/Users/candi/OneDrive/Documentos/FEI/spotifei/curtidas.txt", curtidas)
        print("Você curtiu:", nome)
    elif nome in curtidas:
        print("Essa música já foi curtida.")
    else:
        print("Música não encontrada.")

def descurtir_musica():
    descurtidas = carregar_lista("C:/Users/candi/OneDrive/Documentos/FEI/spotifei/descurtidas.txt")
    nome = input("Digite o nome da música que deseja descurtir: ")

    if nome not in descurtidas:
        descurtidas.append(nome)
        salvar_lista("C:/Users/candi/OneDrive/Documentos/FEI/spotifei/descurtidas.txt", descurtidas)
        print("Você descurtiu:", nome)
    else:
        print("Essa música já foi descurtida.")

def ver_musicas_curtidas():
    curtidas = carregar_lista("C:/Users/candi/OneDrive/Documentos/FEI/spotifei/curtidas.txt")
    print("\n=== Músicas Curtidas ===")
    if len(curtidas) == 0:
        print("Nenhuma música curtida.")
    else:
        for nome in curtidas:
            print("-", nome)

def ver_musicas_descurtidas():
    descurtidas = carregar_lista("C:/Users/candi/OneDrive/Documentos/FEI/spotifei/descurtidas.txt")
    print("\n=== Músicas Descurtidas ===")
    if len(descurtidas) == 0:
        print("Nenhuma música descurtida.")
    else:
        for nome in descurtidas:
            print("-", nome)
