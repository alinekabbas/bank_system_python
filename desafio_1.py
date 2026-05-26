from abc import ABC, abstractmethod

class Cliente:
    def __init__(self, endereco, contas):
        self.endereco = endereco
        self.contas = contas

        def realizar_transacao(self, conta, transacao):
            print(f'Transação {transacao} realizada para a conta {conta}')

        def adicionar_conta(self, conta):
            print(f'Conta: {conta} adicionada')

            

class PessoaFisica(Cliente):
    def __init__(self, endereco, contas, cpf, nome, data_nascimento):
        super().__init__(endereco, contas)

        self.cpf = cpf
        self.nome = nome
        self.data_nascimento = data_nascimento


class Conta:
    def __init__(self, saldo, numero, agencia, cliente, historico):
        self.saldo= saldo
        self.numero= numero
        self.agencia = agencia
        self.cliente= cliente
        self.historico = historico

    @classmethod
    def nova_conta(cls, cliente, numero):
        return cls(numero, cliente)

    @property
    def saldo(self):
        return self._saldo

    @property
    def numero(self):
        return self._numero

    @property
    def agencia(self):
        return self._agencia

    @property
    def cliente(self):
        return self._cliente

    @property
    def historico(self):
        return self._historico



class ContaCorrente(Conta):
    def __init__(self, saldo, numero, agencia, cliente, historico, limite, limite_saques):
        super().__init__(saldo, numero, agencia, cliente, historico)

        self.limite = limite
        self.limite_saques = limite_saques


class Historico:
    def __init__(self):
        self._transacoes = []

    @property
    def transacoes(self):
        return self._transacoes
    

class Transacao(ABC):
    @property
    @abstractmethod
    def valor(self):
        pass

    @classmethod  
    @abstractmethod
    def registrar(self, conta):
        pass


class Saque(Transacao):
    def __init__(self, valor):
        self._valor = valor

    @property
    def valor(self):
        return self._valor
    

class Deposito(Transacao):
    def __init__(self, valor):
        self._valor = valor

    @property
    def valor(self):
        return self._valor