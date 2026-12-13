# PROJETO 2 — Sistema de Gestão de Campeonato (Curso completo)
# Conteúdos: variáveis, operadores, condicionais, funções e laços de repetição.
# Projeto didático: os dados ficam apenas durante a execução do programa.

participantes = []


def exibir_titulo():
    print("\n" + "=" * 48)
    print("       SISTEMA DE GESTÃO DE CAMPEONATO")
    print("=" * 48)


def cadastrar_participante():
    nome = input("Nome do participante: ").strip()
    if not nome:
        print("O nome não pode ficar vazio.")
        return

    try:
        idade = int(input("Idade: "))
        pontos = float(input("Pontuação inicial: "))
    except ValueError:
        print("Digite números válidos para idade e pontuação.")
        return

    if idade < 0 or pontos < 0:
        print("Idade e pontuação não podem ser negativas.")
        return

    participantes.append({
        "nome": nome,
        "idade": idade,
        "pontos": pontos
    })
    print(f"{nome} foi cadastrado(a)!")


def listar_participantes():
    if not participantes:
        print("Ainda não há participantes cadastrados.")
        return

    print("\n--- PARTICIPANTES ---")
    for numero, pessoa in enumerate(participantes, start=1):
        print(
            f"{numero}. {pessoa['nome']} | "
            f"{pessoa['idade']} anos | "
            f"{pessoa['pontos']:.1f} pontos"
        )


def adicionar_rodadas():
    if not participantes:
        print("Cadastre alguém antes de adicionar pontos.")
        return

    listar_participantes()
    try:
        indice = int(input("Número do participante: ")) - 1
        if indice < 0 or indice >= len(participantes):
            print("Participante não encontrado.")
            return
        quantidade = int(input("Quantas rodadas deseja registrar? "))
        if quantidade < 1:
            print("Informe pelo menos uma rodada.")
            return

        soma = 0
        for rodada in range(1, quantidade + 1):
            pontos = float(input(f"Pontos da rodada {rodada}: "))
            if pontos < 0:
                print("A pontuação não pode ser negativa.")
                return
            soma += pontos

        participantes[indice]["pontos"] += soma
        print("Pontuação atualizada!")
    except ValueError:
        print("Entrada inválida. Use números.")


def mostrar_relatorio():
    if not participantes:
        print("Não há dados para gerar relatório.")
        return

    total = 0
    melhor = participantes[0]

    print("\n--- RELATÓRIO DO CAMPEONATO ---")
    for pessoa in participantes:
        total += pessoa["pontos"]
        if pessoa["pontos"] > melhor["pontos"]:
            melhor = pessoa

        if pessoa["pontos"] >= 100:
            situacao = "Destaque"
        elif pessoa["pontos"] >= 50:
            situacao = "Participação"
        else:
            situacao = "Em desenvolvimento"

        categoria = "Juvenil/Adulto" if pessoa["idade"] >= 16 else "Infantil"
        print(
            f"{pessoa['nome']}: {pessoa['pontos']:.1f} pontos | "
            f"{categoria} | {situacao}"
        )

    media = total / len(participantes)
    print(f"\nTotal de pontos: {total:.1f}")
    print(f"Média por participante: {media:.1f}")
    print(f"Maior pontuação: {melhor['nome']} ({melhor['pontos']:.1f})")


def distribuir_premios():
    if not participantes:
        print("Cadastre participantes antes de distribuir prêmios.")
        return

    try:
        premios = int(input("Quantidade de prêmios disponíveis: "))
        if premios < 0:
            print("A quantidade não pode ser negativa.")
            return

        quantidade = len(participantes)
        por_pessoa = premios // quantidade
        sobra = premios % quantidade
        print(f"Participantes: {quantidade}")
        print(f"Prêmios por participante: {por_pessoa}")
        print(f"Prêmios restantes: {sobra}")
    except ValueError:
        print("Digite um número inteiro válido.")


def demonstrar_login():
    # Exemplo educativo de condicionais; não é um sistema de segurança real.
    usuario_correto = "aluno"
    senha_correta = "python123"
    usuario = input("Usuário de demonstração: ")
    senha = input("Senha de demonstração: ")

    if usuario == usuario_correto and senha == senha_correta:
        print("Acesso de demonstração autorizado.")
    else:
        print("Usuário ou senha incorretos.")


def menu():
    while True:
        exibir_titulo()
        print("1 - Cadastrar participante")
        print("2 - Listar participantes")
        print("3 - Adicionar pontos de rodadas")
        print("4 - Mostrar relatório")
        print("5 - Calcular distribuição de prêmios")
        print("6 - Testar exemplo de login")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_participante()
        elif opcao == "2":
            listar_participantes()
        elif opcao == "3":
            adicionar_rodadas()
        elif opcao == "4":
            mostrar_relatorio()
        elif opcao == "5":
            distribuir_premios()
        elif opcao == "6":
            demonstrar_login()
        elif opcao == "0":
            print("Até mais! Campeonato encerrado.")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
