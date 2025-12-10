class BankAccount:
    def __init__(self, owner_name, account_number, balance=0):
        self.owner_name = owner_name
        self.account_number = account_number
        self.balance = balance



class Bank:
    def deposit(self, account, amount):
        if amount > 0:
            account.balance += amount
            print(f'Поповнено на {amount}Баланс:{account.balance}')
        else:
            print('Сума має бути більшою за 0')

    def withdraw(self, account, amount):
        if amount <= account.balance:
            print(f'Знято{amount} коштів. Баланс:{account.balance}')
        else:
            print('Недостатньо коштів')

    def transfer(self, sender_account , to_account, amount):
        if amount <= sender_account.balance:
            sender_account.balance -= amount
            to_account.balance += amount
            print(f'Переказано {amount} з {sender_account.owner_name} до {to_account.owner_name}')


acc1 = BankAccount("Іван", "123456", 1000)
acc2 = BankAccount("Марія", "654321", 500)

bank = Bank()

bank.deposit(acc1 , 200)
bank.withdraw(acc1, 150)
bank.transfer(acc1, acc2, 300)


print("\nФінальні баланси:")
print(acc1.owner_name, ":", acc1.balance)
print(acc2.owner_name, ":", acc2.balance)
