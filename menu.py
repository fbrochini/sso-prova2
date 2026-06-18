from auth import cadastrar, login

while True:

    print("\n==== SECURECHAIN ====")
    print("1 - Cadastrar")
    print("2 - Login")
    print("3 - Sair")

    op = input("Escolha: ")

    if op == "1":

        usuario = input("Usuário: ")
        senha = input("Senha: ")
        perfil = input("Perfil: ")

        cadastrar(usuario, senha, perfil)

    elif op == "2":

        usuario = input("Usuário: ")
        senha = input("Senha: ")

        resultado = login(usuario, senha)

        if resultado:

            print()

            print("Login realizado!")

            print("Perfil:", resultado["perfil"])

        else:

            print("Usuário ou senha inválidos.")

    elif op == "3":
        break
