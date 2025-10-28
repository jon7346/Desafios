# --- ARQUIVO: logica_banco.py ---
# (Exatamente o mesmo de antes)

class ContaBancaria:
    """
    Versão 2.0 da Classe
    - Métodos agora RETORNAM mensagens em vez de usar print()
    - Adicionado getSaldo() e getNomeTitular() para a GUI
    """
    def __init__(self, numeroConta, nomeTitular, saldo_inicial=0.0):
        self.__numeroConta = numeroConta
        self.__nomeTitular = nomeTitular
        self.__saldo = saldo_inicial
        print(f"Lógica da conta {self.__numeroConta} inicializada.")

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            return f"Sucesso: Depósito de R${valor:.2f} realizado."
        else:
            return "Erro: O valor do depósito deve ser positivo."

    def sacar(self, valor):
        if valor <= 0:
            return "Erro: O valor do saque deve ser positivo."
        elif self.__saldo >= valor:
            self.__saldo -= valor
            return f"Sucesso: Saque de R${valor:.2f} realizado."
        else:
            return "Erro: Saldo insuficiente."
            
    def getSaldo(self):
        return self.__saldo

    def getNomeTitular(self):
        return self.__nomeTitular
    
    def getNumeroConta(self):
        return self.__numeroConta