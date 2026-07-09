class ContaBancaria:
    """
    Cria uma conta bancária e permite fazer saques e depósitos.
    """

    def __init__(self, id, nome, saldo=0):
        self.id = id
        self.titular = nome
        self.saldo = saldo

    def __str__(self):
        return f"\033[31mA conta {self.id} de {self.titular} tem R${self.saldo:,.2f} de saldo.\033[m"
    
    def depositar(self, valor):
        self.saldo += valor
        print(f"Depósidto de R${valor:,.2f} autorizado para conta {self.id}!\n")

    def sacar(self,valor):
        if valor > self.saldo:
            print(f"Saldo insuficiente! A conta tem R${self.saldo:,.2f}")
        else:
            self.saldo -= valor;
            print(f"Saque de R${valor:,.2f} autorizado para conta {self.id}!\n")

c1 = ContaBancaria(112,'Guilherme',1180.00)
print(c1)
c1.depositar(1150.00)
print(c1)
c1.sacar(500.00)
print(c1)
c1.sacar(2000000.00)
