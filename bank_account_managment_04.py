# 1. Create a class called BankAccount.
# 2. Store account holder name.
# 3. Store account number.
# 4. Store account balance.
# 5. Create a method to deposit money.
# 6. Create a method to withdraw money.
# 7. Create a method to display account details.

class BankAccount:
    def __init__(self,account_holder,account_number,account_balance):
        self.name = account_holder
        self.number = account_number
        self.balance = account_balance

    def deposite_money(self):
        money = int(input("Enterr the money you wants to deposite :"))
        if money>=0:
            self.balance +=money
            print(money," money deposite to your account")
            print("current_balance :",self.balance)
        else:
            print("Enter the positive value")

    def withdraw_money(self):
        if self.balance > 0 :
            moneyy = int(input("Enter the money you wants to withdraw :"))
            if moneyy<=self.balance:
                self.balance-=moneyy
                print(f"your account Balance : {self.balance}")
            else:
                print("INsufficient balance ")
        else :
            print("INsufficient balance ")

    def details(self):
        print("------------------------")
        print("____BANKS______DETAILS_")
        print("Holders name :",self.name)
        print("holders_number :",self.number)
        print("holders_balance :",self.balance)

acc1 = BankAccount("divyanshu",24523134134,100000)

acc1.deposite_money()
acc1.withdraw_money()
acc1.details()
