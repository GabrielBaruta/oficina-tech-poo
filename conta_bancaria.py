class ContaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.saldo = saldo_inicial

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            print(f"Depósito de R${valor:.2f} realizado com sucesso.")
        else:
            print("Valor de depósito inválido.")

    def sacar(self, valor):
        # 🐛 BUG INTENCIONAL: O sistema permite sacar mesmo sem saldo!
        # Excelente oportunidade para os alunos usarem a IA no modo tutor
        # para aprenderem a implementar validações e levantar exceções (Exceptions).
        if valor > 0:
            self.saldo -= valor
            print(f"Saque de R${valor:.2f} realizado. Novo saldo: R${self.saldo:.2f}")
        else:
            print("Valor de saque inválido.")

    def exibir_extrato(self):
        print(f"--- Extrato de {self.titular} ---")
        print(f"Saldo atual: R${self.saldo:.2f}")
        print("-------------------------")

# Área de testes
if __name__ == "__main__":
    minha_conta = ContaBancaria("Gabriel Kocsis", 100)
    minha_conta.depositar(50)
    
    # Testando a falha: sacando mais do que tem na conta
    minha_conta.sacar(500) 
    
    minha_conta.exibir_extrato()