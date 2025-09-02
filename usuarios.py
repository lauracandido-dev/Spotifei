def carregar_usuarios():
    usuarios = []
    senhas = []
    arquivo = open("C:/Users/candi/OneDrive/Documentos/FEI/spotifei/usuarios.txt", "r")
    for linha in arquivo:
        nome, senha = linha.strip().split(',')
        usuarios.append(nome)
        senhas.append(senha)
    arquivo.close()
    return usuarios, senhas

def salvar_usuario(nome, senha):
    with open("usuarios.txt", "a") as f:
        f.write(f"{nome},{senha}\n")

def cadastrar_usuario(usuarios, senhas):
    nome = input("Digite o nome de usuário: ")
    if nome in usuarios:
        print("Usuário já existe.")
        return usuarios, senhas
    senha = input("Digite a senha: ")
    usuarios.append(nome)
    senhas.append(senha)
    print("Usuário cadastrado com sucesso!")
    salvar_usuario(nome, senha)
    return usuarios, senhas

def fazer_login(usuarios, senhas):
    nome = input("Digite o nome de usuário: ")
    senha = input("Digite a senha: ")
    if nome in usuarios:
        indice = usuarios.index(nome)
        if senhas[indice] == senha:
            print("Login realizado com sucesso!")
            return nome
    print("Usuário ou senha incorretos.")
    return None
