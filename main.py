# main.py
# Sistema de Reativacao de Clientes - Barbearia Mr. Magno

from clientes import clientes
from reativacao import analisar_clientes
from mensagens import gerar_lista_mensagens

def exibir_resumo(clientes_analisados):
    ativos = [c for c in clientes_analisados if c["status"] == "ativo"]
    em_risco = [c for c in clientes_analisados if c["status"] == "em risco"]
    inativos = [c for c in clientes_analisados if c["status"] == "inativo"]

    print("\n" + "=" * 50)
    print("  RESUMO DA ANALISE")
    print("=" * 50)
    print(f"  Total analisados:            {len(clientes_analisados)}")
    print(f"  Ativos (ate 30 dias):        {len(ativos)}")
    print(f"  Em risco (31 a 60 dias):     {len(em_risco)}")
    print(f"  Inativos (mais de 60 dias):  {len(inativos)}")

def exibir_mensagens(lista_mensagens):
    print("\n" + "=" * 50)
    print("  CLIENTES PARA REATIVAR")
    print("=" * 50)

    for i, cliente in enumerate(lista_mensagens, start=1):
        print(f"\n[{i}] {cliente['nome']}")
        print(f"    Telefone:        {cliente['telefone']}")
        print(f"    Status:          {cliente['status'].upper()}")
        print(f"    Dias sem visita: {cliente['dias_sem_visita']} dias")
        print(f"    Mensagem sugerida:")
        print(f"    {cliente['mensagem']}")
        print("-" * 50)

def exportar_txt(lista_mensagens):
    with open("clientes_para_reativar.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("BARBEARIA MR. MAGNO\n")
        arquivo.write("Sistema de Reativacao de Clientes\n")
        arquivo.write("=" * 50 + "\n\n")

        for i, cliente in enumerate(lista_mensagens, start=1):
            arquivo.write(f"[{i}] {cliente['nome']}\n")
            arquivo.write(f"Telefone: {cliente['telefone']}\n")
            arquivo.write(f"Status: {cliente['status'].upper()}\n")
            arquivo.write(f"Dias sem visita: {cliente['dias_sem_visita']} dias\n")
            arquivo.write(f"Mensagem:\n{cliente['mensagem']}\n")
            arquivo.write("-" * 50 + "\n\n")

    print("\n  Arquivo 'clientes_para_reativar.txt' gerado com sucesso!")

def menu():
    clientes_analisados = analisar_clientes(clientes)
    lista_mensagens = gerar_lista_mensagens(clientes_analisados)

    while True:
        print("\n" + "=" * 50)
        print("  BARBEARIA MR. MAGNO")
        print("  Sistema de Reativacao de Clientes")
        print("=" * 50)
        print("\n  O que deseja fazer?")
        print("  [1] Analisar clientes")
        print("  [2] Ver clientes para reativar")
        print("  [3] Exportar arquivo .txt")
        print("  [4] Sair")
        print()

        opcao = input("  Escolha uma opcao: ")

        if opcao == "1":
            exibir_resumo(clientes_analisados)
        elif opcao == "2":
            exibir_mensagens(lista_mensagens)
        elif opcao == "3":
            exportar_txt(lista_mensagens)
        elif opcao == "4":
            print("\n  Encerrando o sistema. Ate logo!")
            break
        else:
            print("\n  Opcao invalida. Digite 1, 2, 3 ou 4.")

# Inicia o programa
menu()