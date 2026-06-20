saldo = 0.0
historico = []
rodando = True

print("Controle Financeiro")

while rodando:
    print()
    print("1. Adicionar Ganho")
    print("2. Adicionar Gasto")
    print("3. Ver Extrato")
    print("4. Sair")
    
    opcao = input("Escolha uma opcao: ")
    
    if opcao == "1":
        descricao = input("Origem do ganho: ")
        valor = float(input("Valor: R$ "))
        saldo = saldo + valor
        historico.append("Ganho: " + descricao + " - R$ " + str(valor))
        print("Registrado!")
        
    elif opcao == "2":
        descricao = input("Artigo comprado: ")
        valor = float(input("Valor: R$ "))
        saldo = saldo - valor
        historico.append("Gasto: " + descricao + " - R$ " + str(valor))
        print("Registrado!")
        
    elif opcao == "3":
        print("--- Extrato ---")
        if len(historico) == 0:
            print("Nenhum registro ainda.")
        else:
            for item in historico:
                print(item)
        print("Saldo atual: R$", saldo)
        
    elif opcao == "4":
        print("Saindo do programa.")
        rodando = False
        
    else:
        print("Opcao invalida.")