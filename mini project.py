class bankaccoount:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance
#getter
    def get_balance(self):
        return self.__balance
#deposit method
    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print("amount deposited:",amount)
        else:
            print("ivalid ammount")
#withdraw method
    def withdraw(self,amount):
        if amount<=self.__balance:
            self.__balance-=amount
            print("amount withdrawn:",amount)
        else:
            print("insufficient balance")
#inheritance
class ATM(bankaccoount):
    def show_details(self):
        print("\n---Account Details---")
        print("name:",self.name)
        print("balance:",self.get_balance())
acc=ATM("joyce meyer M",2000)
acc.show_details()
acc.deposit(500)
acc.withdraw(300)
acc.show_details()