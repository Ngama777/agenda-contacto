print("###################################################################################")
print("\t\t\t\t\t\t\t AGENDA DE CONTACTOS")
print("###################################################################################")

def adicionar_contacto(contactos, nome, telefone, email):
    contacto = { "nome_contacto" : nome, "telefone_contacto"  : telefone, "email_contacto" : email, "favorito" : False}
    contactos.append(contacto)
    print(f"NÚMERO DO {nome} FOI ADICIONADO COM SUCESSO")
    return

def editar_contacto(contactos, index_contacto, nome_contacto, telefone_contacto, email_contacto):
    novo_index_contacto = int(index_contacto) - 1

    if novo_index_contacto >= 0 and novo_index_contacto < len(contactos):
        contactos[novo_index_contacto]["nome_contacto"] = nome_contacto
        contactos[novo_index_contacto]["telefone_contacto"] = telefone_contacto
        contactos[novo_index_contacto]["email_contacto"] = email_contacto
    else:
        print("[ERROR]")
    return

def marcar_desmarcar_favorito(contactos, index_contacto, favoritos):
    novo_index_contacto = int(index_contacto) - 1
    print("1: MARCAR COMO FAVORITO")
    print("2: DESMARCAR COMO FAVORITO")
    print("3: LISTA DOS CONTACTOS FAVORITO")
    opcao = input("DESEJA MARCAR OU DESMARCAR UM CONTACTO CONO FAVORITO: ")

    match opcao:
        case "1":
            contactos[novo_index_contacto]["favorito"] = True
            print(contactos[novo_index_contacto]["nome_contacto"] + " : " + contactos[novo_index_contacto]["telefone_contacto"])
            print("CONTACTO MARCADO COMO FAVORITO\n")
        case "2":
            contactos[novo_index_contacto]["favorito"] = False
            print("CONTACTO DESMARCADO COMO FAVORITO\n")
        case "3":
            print("##############################################################\n")
            print("\t\t\t\t LISTA DE CONTACTOS FAVORITOS\n")
            print("##############################################################\n")
            contacto_favorito = False
            for index, contacto in enumerate(contactos, start = 1):
                if contacto.get("favorito"):
                    print(f"{index}. {contacto["nome_contacto"]} : {contacto["telefone_contacto"]}❤️")
                contacto_favorito = True
            if not contacto_favorito:
                print("NÃO HÁ CONTACTOS FAVORITOS\n")


def lista_contactos(contactos):
    for index, contacto in enumerate(contactos, start = 1):
        status = "❤️" if contacto["favorito"] else ""
        nome = contacto["nome_contacto"]
        telefone = contacto["telefone_contacto"]
        print(f"{index}.{nome} : {telefone} [{status}]\n")
    return
def remover_contacto(contactos, index_contacto):
    novo_index_contacto = int(index_contacto) - 1
    contactos.pop(novo_index_contacto)
    print("NÚMERO REMOVIDO COM SUCESSO\n")
    return
contactos = []
favoritos = []
while True:
    print("1. ADICIONAR UM CONTACTO")
    print("2. EDITAR UM CONTACTO")
    print("3. REMOVER UM CONTACTO")
    print("4. MARCAR/DESMARCAR/LISTA DOS FAVORITOS")
    print("5. MOSTRAR LISTA DOS CONTACTOS")
    print("6. SAIR")
    escolha = input("QUAL É A SUA ESCOLHA:  ")

    match escolha:
        case "1":
            print("ADICIONAR UM CONTACTO\n")
            nome = input("NOME DO CONTACTO: ")
            telefone = input("NÚMERO DO CONTACTO: ")
            email = input("EMAIL DO CONTACTO: ")
            adicionar_contacto(contactos, nome, telefone, email)
        case "2":
            print("EDITAR UM CONTACTO\n")
            lista_contactos(contactos)
            index_contacto = input("INDEX DO CONTACTO QUE DESEJA EDITAR: ")
            novo_nome = input("NOVO NOME DO CONTACTO: ")
            novo_numero = input("NOVO NÚMERO DO CONTACTO: ")
            novo_email = input("NOVO EMAIL DO CONTACTO: ")
            editar_contacto(contactos,  index_contacto, novo_nome, novo_numero, novo_email)
        case "3":
            print("REMOVER UM CONTACTO\n")
            lista_contactos(contactos)
            index = input("INDEX DO NÚMERO QUE DESEJA REMOVER: ")
            remover_contacto(contactos, index)
        case "4":
            print("MARCAR/DESMARCAR/LISTA DOS FAVORITOS\n")
            lista_contactos(contactos)
            index = input("INDEX DO CONTACTO: ")
            marcar_desmarcar_favorito(contactos, index, favoritos)
        case "5":
            print("LISTA DE CONTACTOS")
            lista_contactos(contactos)

        case "6":
            print("SAIR")
            break
        case _:
            print("[ERROR]")

