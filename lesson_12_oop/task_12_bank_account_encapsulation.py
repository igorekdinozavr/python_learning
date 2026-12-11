class BankAccount:
    def __init__(self,owner,balance):
        self.owner=owner
        if balance>=0:
            self.__balance=balance
        else:
            print('Некорректное значение')
            self.__balance=0
    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def balance(self, new_balance):
        if new_balance>=0:
            self.__balance=new_balance
        else:
            print('Некорректное значение')
Alex=BankAccount('Alex', 1000)
print(Alex.balance)
Alex.balance=1500
print(Alex.balance)
Alex.balance=-500
print(Alex.balance)
