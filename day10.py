#Encapsulation
# -> Protecting onject attributes by controlling the access using private and protected modifiers

# class BankAccount:
#     def __init__(self,owner,balance):
#         self.owner = owner #Public
#         self.__balance = balance #Private

#     def get_balance(self):
#         return self.__balance
    
#     def deposit (self,amount):
#         if amount > 0:
#             self.__balance += amount
#             return True
#         return False
# account = BankAccount("Alice", 1000)
# print("Initial balance:", account.get_balance())
# if account.deposit(500):
#     print("Deposit succesfull")
# else:
#     print("Depoit failed")
# print("Updated balance:", account.get_balance())


# #Data abstraction
# #-> Hiding implementation details while showing only the essential feautures

from abc import ABC, abstractmethod
class Account(ABC):
    @abstractmethod
    def account_type(self):
        pass
 
class SavingsAccount(Account):
    def account_type(self):
        return "Savings"
 
class CheckingAccount(Account):
    def account_type(self):
        return "Checking"
 
savings = SavingsAccount()
checking = CheckingAccount()
 
print("Savings Account type:",savings.account_type())
print("Checking Account type:",checking.account_type())
 
