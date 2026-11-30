class BankAccount:
    def __init__(self, name, balance):
        self.name=name
        self.balance=balance
    def show_info(self):
        print(self.name)
        print(self.balance)
    def deposit(self,amount):
        if amount>0:
            self.balance=self.balance+amount
        else:print('Сумма должна быть положительной')
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance=self.balance-amount
        else: print('Недостаточно средств')
bankacc1=BankAccount('Alex', 156000)
bankacc2=BankAccount('Igor', 86000)
a=int(input('Сумма депозита: '))
b=int(input('Сумма снятия: '))
bankacc1.withdraw(b)
bankacc2.deposit(a)
bankacc1.show_info()
bankacc2.show_info()
