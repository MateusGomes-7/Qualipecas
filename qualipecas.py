# Mateus Gomes dos Santos
# 1º semestre de Inteligência Artificial e Automação Digital
# Disciplina: Algoritmos e Lógica de Programação

pecas = []
caixas = []
caixa = []


def avaliar(p):
    if p["peso"] < 95 or p["peso"] > 105:
        return "Reprovada", "Peso inválido"
    elif p["cor"] != "azul" and p["cor"] != "verde":
        return "Reprovada", "Cor inválida"
    elif p["comp"] < 10 or p["comp"] > 20:
        return "Reprovada", "Comprimento inválido"
    else:
        return "Aprovada", ""


def cadastrar():
    global caixa

    idp = input("ID: ")
    peso = float(input("Peso: "))
    cor = input("Cor: ").lower()
    comp = float(input("Comprimento: "))

    p = {
        "id": idp,
        "peso": peso,
        "cor": cor,
        "comp": comp
    }

    status, motivo = avaliar(p)

    p["status"] = status
    p["motivo"] = motivo

    pecas.append(p)

    if status == "Aprovada":
        caixa.append(p)

        if len(caixa) == 10:
            caixas.append(caixa)
            caixa = []
            print("Caixa cheia!")

    print("Resultado:", status)


def listar():
    if len(pecas) == 0:
        print("Nenhuma peça cadastrada")
    else:
        for p in pecas:
            print("ID:", p["id"])
            print("Status:", p["status"])
            if p["status"] == "Reprovada":
                print("Motivo:", p["motivo"])
            print("-----")


def remover():
    global caixa

    idp = input("ID para remover: ")
    achou = False

    for p in pecas:
        if p["id"] == idp:
            pecas.remove(p)
            achou = True
            break

    for p in caixa:
        if p["id"] == idp:
            caixa.remove(p)
            break

    if achou:
        print("Removido!")
    else:
        print("Não encontrado")


def ver_caixas():
    if len(caixas) == 0:
        print("Nenhuma caixa fechada")
    else:
        i = 1
        for c in caixas:
            print("Caixa", i)
            for p in c:
                print("-", p["id"])
            i = i + 1


def relatorio():
    global caixas, caixa

    if len(caixa) > 0 and caixa not in caixas:
        caixas.append(caixa)

    aprovadas = 0
    reprovadas = 0

    for p in pecas:
        if p["status"] == "Aprovada":
            aprovadas = aprovadas + 1
        else:
            reprovadas = reprovadas + 1

    print("\nRELATÓRIO FINAL")
    print("Aprovadas:", aprovadas)
    print("Reprovadas:", reprovadas)
    print("Caixas usadas:", len(caixas))

    print("\nPeças aprovadas:")
    for p in pecas:
        if p["status"] == "Aprovada":
            print(p["id"])

    print("\nReprovadas detalhadas:")
    for p in pecas:
        if p["status"] == "Reprovada":
            print(p["id"], "-", p["motivo"])


while True:
    print("\n==== MENU ====")
    print("1 - Cadastrar nova peça")
    print("2 - Listar peças aprovadas/reprovadas")
    print("3 - Remover peça cadastrada")
    print("4 - Listar caixas fechadas")
    print("5 - Gerar relatório final")
    print("0 - Sair")

    op = input("Opção: ")

    if op == "1":
        cadastrar()
    elif op == "2":
        listar()
    elif op == "3":
        remover()
    elif op == "4":
        ver_caixas()
    elif op == "5":
        relatorio()
    elif op == "0":
        print("Fim do programa")
        break
    else:
        print("Opção inválida")