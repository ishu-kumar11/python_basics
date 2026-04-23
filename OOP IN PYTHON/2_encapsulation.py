# # Lesson: 2 Encapsulation, getter and setter method

# class Student:
#     def __init__(self,name,age):
#         self.name = name
#         self.__age = age
        
#     def get_age(self):
#         return self.__age
    
#     def set_age(self, age):
#         if age>0:
#             self.__age = age
#         else:
#             print("Invalid age")


# s = Student("Ishu", 20)

# print(s.get_age())   # ✅ 20

# s.set_age(-5)        # ❌ Invalid age
# s.set_age(25)        # ✅ updated

# print(s.get_age())   # 25

# s.set_age(29)

# print(s.get_age())



class BankAccount:
    def __init__(self, balance):
        self.__balance = balance   # private variable

    # Getter (optional but useful)
    def get_balance(self):
        return self.__balance

    # Deposit method
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: {amount}")
        else:
            print("Invalid deposit amount")

    # Withdraw method
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            print(f"Withdrawn: {amount}")
            
            
# acc = BankAccount(1000)

# acc.deposit(500)      # ✅ 1500
# acc.withdraw(200)     # ✅ 1300
# acc.withdraw(2000)    # ❌ Insufficient
# acc.deposit(-50)      # ❌ Invalid

# print(acc.get_balance())  # Final balance


acc = BankAccount(4500)

acc.deposit(500)      
acc.withdraw(3000)     

acc.deposit(980)      

print(acc.get_balance())  # Final balance