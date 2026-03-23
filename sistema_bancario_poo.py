from abc import ABC, abstractmethod
from datetime import datetime

class Historico:
    def __init__(self):
        self.transacoes = []  # Lista de transações realizadas

    def adicionar_transacao(self, transacao):
        self.transacoes.append(transacao)  # Adiciona a transação ao histórico

    def exibir_historico(self):
        if not self.transacoes:
            print("Nenhuma transação registrada.")
        else:
            for transacao in self.transacoes:
                print(f"- {transacao}")


class Transacao:
    @abstractmethod
    def registrar(self):
        pass


class Conta:
    def __init__(self, numero, agencia, cliente):
        self.numero = numero
        self.agencia = agencia
        self.__saldo = 0.0  # Atributo privado para o saldo
        self.cliente = cliente
        self.historico = Historico()  # Relacionamento com a classe Historico
        self.saques_diarios = 0  # Contador de saques diários
        self.data_ultimo_saque = datetime.now().date()  # Data do último saque

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            self.historico.adicionar_transacao(f"Depósito de R${valor}")
            print(f"Depósito de R${valor} realizado com sucesso!")
        else:
            print("Valor de depósito inválido.")

    def sacar(self, valor):
        hoje = datetime.now().date()
        if hoje != self.data_ultimo_saque:  # Se for um novo dia, resetamos os saques
            self.saques_diarios = 0
            self.data_ultimo_saque = hoje

        if self.saques_diarios < 3 and valor > 0 and valor <= self.__saldo:
            self.__saldo -= valor
            self.historico.adicionar_transacao(f"Saque de R${valor}")
            self.saques_diarios += 1
            print(f"Saque de R${valor} realizado com sucesso!")
        elif self.saques_diarios >= 3:
            print("Limite de saques diários atingido.")
        else:
            print("Saldo insuficiente ou valor inválido.")

    def mostrar_saldo(self):
        return self.__saldo

    def transferir(self, valor, conta_destino):
        if valor <= self.__saldo:
            self.sacar(valor)
            conta_destino.depositar(valor)
            print(f"Transferência de R${valor} realizada com sucesso!")
        else:
            print("Saldo insuficiente para transferência.")


class ContaCorrente(Conta):
    def __init__(self, numero, agencia, cliente):
        super().__init__(numero, agencia, cliente)
        self.limite = 1000.0
        self.limite_saques = 3
        self.saques_realizados = 0

    def sacar(self, valor):
        # Acessar o saldo utilizando o método mostrar_saldo()
        if self.saques_realizados < self.limite_saques and valor <= (self.mostrar_saldo() + self.limite):
            super().sacar(valor)  # Usa o método sacar da classe base (Conta)
            self.saques_realizados += 1
        else:
            print("Limite de saques atingido ou saldo insuficiente.")


class Cliente:
    def __init__(self, nome, endereco):
        self.nome = nome
        self.endereco = endereco
        self.contas = []  # Lista de contas do cliente

    def adicionar_conta(self, conta):
        self.contas.append(conta)  # Adiciona uma conta ao cliente

    def realizar_transacao(self, conta, transacao):
        transacao.registrar(conta)  # Realiza a transação na conta do cliente

    def exibir_relatorio(self):
        print(f"Relatório de Transações de {self.nome}:")
        for conta in self.contas:
            print(f"\nConta {conta.numero}:")
            conta.historico.exibir_historico()


class PessoaFisica(Cliente):
    def __init__(self, nome, endereco, cpf, data_nascimento):
        super().__init__(nome, endereco)
        self.cpf = cpf
        self.data_nascimento = data_nascimento


# Exemplo de uso do sistema bancário

cliente = PessoaFisica("João Silva", "Rua das Flores, 123", "123.456.789-00", "01/01/1990")

# Criando contas
conta1 = ContaCorrente("12345-6", "001", cliente)
conta_corrente = ContaCorrente("54321-0", "001", cliente)

# Adicionando contas ao cliente
cliente.adicionar_conta(conta1)
cliente.adicionar_conta(conta_corrente)

# Realizando transações
conta1.depositar(500)
conta1.sacar(200)
conta_corrente.depositar(1000)
conta_corrente.sacar(300)

# Realizando transferências
conta1.transferir(100, conta_corrente)

# Exibindo saldos
print(f"Saldo da conta {conta1.numero}: R${conta1.mostrar_saldo():.2f}")
print(f"Saldo da conta {conta_corrente.numero}: R${conta_corrente.mostrar_saldo():.2f}")

# Exibindo históricos de transações
print("\nHistórico da conta 1:")
conta1.historico.exibir_historico()

print("\nHistórico da conta corrente:")
conta_corrente.historico.exibir_historico()