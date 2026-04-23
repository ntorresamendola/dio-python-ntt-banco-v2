menu = """
[cc] Criar conta
[us] Criar usuario
[d] Depositar
[s] Sacar
[ec] Extrato por conta
[eu] Extrato por usuário
[sd] Saldo de conta
[ic] Informações da conta
[iu] Informações de usuário
[q] Sair

Lembre-se que o demarcador decimal é o ponto (.)

=> """


# cada usuario é um dicionario do tipo: {"nome":str, data_nascimento: str, cpf: str, endereço: str}
# o endereço é uma string da forma: "logradouro - nro - bairro - cidade/siga do estado"
usuarios = []

# cada conta é armazenada em um dicionário da forma
# {"agencia": "0001", numero_conta: int, usuario: dict, "saldo": float, "limite": float, "limite_saques": int, numero_saques: int}
# usuario conforme definido acima
# cada usuario pode ter mais de uma conta
# uma conta pertence a um só usuário
contas = []

def buscar_usuario(usuarios:list, cpf: str) -> dict:
    """
        busca usuário na lista usários que possua o cpf dado pela variável cpf
        se achar, retorna-o como dicionário
        se não achar, retorna um dicionário vazio

    """
    # acha todos os usuários com o cpf. 
    # Lembrando que eles não se repetem, logo len(usuario) <= 1
    usuario = [usuario for usuario in usuarios if usuario["cpf"] == cpf ]
    if len(usuario) == 0:
        return {}
    else:
        return usuario[0]


def cadastrar_usuario(usuarios: list, nome: str, data_nascimento: str, cpf: str, endereco: str) -> bool:
    """
    cria um usuário com os dados informados e apende ele na lista usuarios
    não podemos cadastrar dois usuários com o mesmo cpf
    se o cadastro for efetuado com sucesso, retorna True
    caso contrário(cpf já existir), retorna False
    Estrutura do usário:
                {
                "nome":str,
                "data_nascimento": str,
                "cpf": str,
                "endereco": str
            }

    """

    # verifica se existe usuário com o cpf dada
    if len(buscar_usuario(usuarios, cpf)) == 0:
        # se não existir, cadastra ele
        usuarios.append(
            {
                "nome":nome,
                "data_nascimento": data_nascimento,
                "cpf": cpf,
                "endereco": endereco
            }
        )
        print("Usuário cadastrado com sucesso")
        return True
    else:
        # caso o cpf já estiver cadastrado
        print("Já existe um usuário com esse CPF")
        return False

def cadastrar_conta_bancaria(contas: list, usuario: dict, saldo: float=0, limite: float=500, limite_saques:int = 3, agencia: str="0001") -> bool:
    """
        Cria conta bancária e apende ela ao final da lista contas.
        O número da conta é autoincremental, começando por 1 e aumentando em um para cada conta cadastrada.
        O número de saques sempre começa como 0, para todas as contas.
        Estrutura de uma conta:
        {
            "agencia": 0001, 
            "numero_conta": int, 
            "usuario": str, 
            "saldo": float, 
            "limite": float, 
            "limite_saques": int, 
            "numero_saques": int, 
            "extrato":str
            }

    """
    
    contas.append({"agencia": agencia, "numero_conta": len(contas) + 1, "usuario": usuario, "saldo": saldo, "limite": limite, "limite_saques": limite_saques, "numero_saques": 0, "extrato":""})  
    return True

def sacar(conta: dict,  valor: float) -> bool:
    """
        retorna True se o saque foi efetuado com sucesso e False caso contrário.
        altera os valores de saldo, quantidade de saques e extrato para a conta, se o saque for efetuado com sucesso
    """
    if (valor <= 0):
        print("Valor de saque precisa ser positivo")
        return False
    elif conta["limite_saques"] == conta ["numero_saques"]:
        print("Limite de saques excedido para a conta")
        return False
    elif conta["saldo"] < valor:
        print("Saldo insuficiente")        
        return False
    else:
        conta["saldo"] -= valor
        conta["extrato"] += f"Operação: saque. Valor: R$ {valor:.2f}\n"
        conta["numero_saques"] += 1
        return True
    
def depositar(conta: dict, valor: float) -> bool:
    """
        deposita o valor representado por valor e adiciona a transação ao extrato da conta
        não verifica se float é um valor monetário válido
        retorna False se valor é negativo ou 0
    """
    if valor <= 0:
        return False
    conta["saldo"] += valor
    conta["extrato"] += f"Operação: depósito. Valor: R$ {valor:.2f}\n"    
    return True

def visualizar_historico_conta(conta: dict) -> str:
    """
        Retorna o extrato da conta. Caso não haja transações retorna "Nenhuma movimentação" 
    """
    if conta["extrato"] == "":
        return "Nenhuma movimentação"
    else:
        return conta["extrato"]

def gerar_extrato_cliente(cliente: dict, contas: list) -> str:
    """
        Retorna o extrato de todas as contas associadas ao cliente como string única, se existir alguma. 
    """
    contas_usuario = [conta for conta in contas if cliente["cpf"] == conta["usuario"]["cpf"]]
    extrato = ""
    for conta in contas_usuario:
        extrato = extrato + f"\nConta número {conta['numero_conta']}, saldo: {conta['saldo']}\n"
        if conta["extrato"] == "":
            extrato += "Sem movimentações para a conta\n\n"
        else:
            extrato += f"extrato:\n{conta['extrato']}\n\n"
    if extrato == "":
        return "Sem transações para o cliente"
    else:
        return extrato 

def verificar_float_valido(valor: str) -> bool | float:
    """
        verificar se a string valor é:
            - representação de um número float válido
            - um valor monetário válido (até duas casas decimais significativas)
        Se ambas as condições forem verdadeiras, retorna valor convertido para float.
        Caso contrário, retorna False
    """
    # tenta converter a entrada para float 
    try:
        valor_convertido = float(valor)
    except:
        print("Digite um número válido")
        return False

    # verifica se o valor digitado tem no máximo duas casas decimais
    # caso tenha mais não é uma representação válida de dinheiro
    partes = str(valor).split('.')
    casas = len(partes[1]) if len(partes) > 1 else 0
    if casas > 2:
        print("Valores monetários devem ter até duas casas decimais. Tente novamente.")
        return  False

    return valor_convertido 

def validar_numero_da_conta(contas: list, numero: str) -> int | bool:
        """
            Valida o argumento numero para ver se representa um número de conta válido para a lista contas.
            Numero deve ser:
                - A representação de um inteiro.
                - Maior ou igual a 1.
                - Não maior do que len(contas)
            Se todas as condições acima forem verdadeiras, retorna numero convertido para inteiro.
            Caso contrário, retorna False
        """
        try:
            numero_conta = int(numero)
        except ValueError:
            print("Valor informado não é um inteiro, operação abortada")
            return False

        if(numero_conta > len(contas) or numero_conta < 1):
            print("Conta não existe, operação abortada.")
            return False

        return numero_conta

def exibir_info_usuario(usuario: dict, contas: list) -> bool:
    """
        exibe as informações do usuário, representado por um dicionário com a estrutura:
            {
                "nome":str,
                "data_nascimento": str,
                "cpf": str,
                "endereco": str
            }
        se esses campos não existirem, exibe no console mensagem de erro e retorna False.
        caso contrário retorna True

    """
    if usuario == {}:
        print("Usuário  inválido")
        return False
    
    try:
        print(
            f"Nome: {usuario["nome"]}, cpf: {usuario["cpf"]}, endereco: {usuario["endereco"]}, contas: {len([conta for conta in contas if usuario["cpf"] == conta["usuario"]["cpf"]])}"
              )
        return True
    except KeyError:
        print("Usuário  inválido")
        return False
    
if __name__ == "__main__":
    while True:

        opcao = input(menu)

        if opcao.lower() == "d":
            #depósito

            valor = input("Informe o valor do depósito: \n")
            valor = verificar_float_valido(valor)

            if valor is False or valor <= 0:
                print("Valor de depósito deve ser número positivo")
                continue

            numero = input("Informe o numero da conta(inteiro)\n")

            numero = validar_numero_da_conta(contas, numero)

            if numero is False:
                print("Valor não é número válido")
                continue
            else: 
                if depositar(contas[numero-1], valor):
                    print("depósito efetuado com sucesso")
                else:
                    print("depósito não efetuado")



        elif opcao.lower() == "s":
            # saque

            numero = input("Informe o numero da conta(inteiro)\n")

            numero = validar_numero_da_conta(contas, numero)

            if numero is False:
                continue

            valor = input("Informe o valor do saque: \n")

            # valida a entrada como valor mometário válido
            valor = verificar_float_valido(valor)

            if valor is False or valor <= 0:
                print("Valor de saque deve ser positivo")
                continue

            
            if( sacar(contas[numero-1], valor) is False):
                print("Saque não efetuado")
            else:
                print("Saque efetuado com sucesso")

        elif opcao.lower() == "ec":
            # extrato por conta

            numero = input("Informe o valor do numero da conta(inteiro)\n")
            numero = validar_numero_da_conta(contas, numero)

            if numero is False:
                continue

            extrato = contas[numero-1]["extrato"]
            if extrato == "":
                print("Não foram realizadas movimentações.")
            else:
                print(extrato)

        elif opcao.lower() == "sd":
            #saldo de conta

            numero = input("Informe o valor do numero da conta(inteiro)\n")
            numero = validar_numero_da_conta(contas, numero)

            if numero is False:
                continue
            print(f"Saldo da conta {numero}: {contas[numero-1]["saldo"]:.2f}")

        elif opcao.lower() == "us":
        # cadastrar usuário

            nome = input("Qual o nome do usuário?\n")
            data_nascimento = input("Qual a data de nascimento do usuário?\n")
            cpf = input("Qual o CPF do usuário(apenas números)\n")
            endereco = input("Qual o endereço do usuário?\n")
            cadastrar_usuario(usuarios, nome, data_nascimento, cpf, endereco)
        
        elif opcao.lower() == "cc":
        # cadastrar conta corrente

            cpf = input("Qual o CPF do dono da conta?\n")
            usuario = buscar_usuario(usuarios, cpf)

            if usuario == {}:
                print("Usuário ainda não cadastrado")
                continue

            limite = input("Entre com o limite inicial.\n")
            limite = verificar_float_valido(limite)

            if limite is False:
                print("Operação abortada")
                continue

            if (limite < 0):
                print("Limite não pode ser negativo")
                continue



            limite_saques = input("Entre com o número máximo de saques para a conta\n")

            try:
                limite_saques = int(limite_saques)
            except ValueError:
                print("Valor informado não é inteiro. Operação abortada.")
                continue

            if limite_saques < 1:
                print("Número de saques precisa ser pelo menos um")
                continue

            cadastrar_conta_bancaria(contas, usuario, limite=limite, limite_saques=limite_saques)
            print("Conta cadastrada com sucesso")



        elif opcao.lower() == "eu":
            #extrato por usuário

            cpf = input("Entre com o CPF do usuário(somente números)\n")
            cliente = buscar_usuario(usuarios, cpf)

            if cliente == {}:
                print("CPF não cadastrado.")
                continue

            print(gerar_extrato_cliente(cliente, contas))

        elif opcao.lower() == "ic":
            # informações sobre conta

            numero_conta = input("Entre com o número da conta\n")
            numero_conta = validar_numero_da_conta(contas, numero_conta)

            if numero_conta is False:
                continue

            conta = contas[numero_conta-1]
            print(f"""
    Numero: {conta["numero_conta"]}, 
    cpf do dono: {conta["usuario"]["cpf"]}, 
    saldo: {conta["saldo"]:.2f}, 
    número de saques: {conta["numero_saques"]}, 
    agência: {conta["agencia"]}
    """)

        elif opcao.lower() == "iu":
            cpf = input("digite o número do CPF do usuário\n")
            usuario = buscar_usuario(usuarios, cpf)

            if usuario == {}:
                print("Usuário não encontrado")
                continue
            else:
                exibir_info_usuario(usuario, contas)

        elif opcao.lower() == "q":
            print("Encerrando...")
            break

        else:
            print("Operação inválida, por favor selecione novamente a operação desejada.")