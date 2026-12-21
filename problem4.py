import sys
class Bank:
    def __init__(self):
        self.accounts = {}
    
    def add_account(self,owner,account):
            if owner in self.accounts:
                raise BankError("account already exists")
            else:    
                self.accounts[owner] = account
                
    def open_account(self, account_type, owner, amount):
        
        if owner in self.accounts:
            raise BankError("account already exists")
        
        if amount <= 0:
            raise BankError("invalid amount")

        if account_type == "SAVINGS":
            
            if amount < 100:
                raise BankError("minimum opening balance is 100")
            
            account = SavingAccount(owner, amount)

        elif account_type == "CURRENT":
            account = CurrentAccount(owner, amount)
        
        self.add_account(owner, account)
    
    def deposit(self, owner, amount):
        if owner not in self.accounts:
            raise BankError("no such account")

        self.accounts[owner].deposit(amount)
    
    def withdraw(self, owner, amount):
        if owner not in self.accounts:
            raise BankError("no such account")

        self.accounts[owner].withdraw(amount)    
    
    def transfer(self, source , destination, amount):
        if source not in self.accounts :
            raise BankError("no such account")
        elif destination not in self.accounts:
            raise BankError("no such account")
        elif source == destination:
            raise BankError("Both source and destinations are same")
            
        else:
            if amount >0:   
                self.accounts[source].withdraw(amount)
                self.accounts[destination].deposit(amount)
            else:
                raise BankError("invalid amount")
                
    def month_end(self):
        for account in self.accounts.values():
            account.month_end()
    
    def statement(self, owner):
        if owner not in self.accounts:
            raise BankError("no such account")
        
        account = self.accounts[owner]
        
        if isinstance(account , SavingAccount):
            account_type = "SAVINGS"
        else:
            account_type = "CURRENT"
        
        return f"{owner} ({account_type}): {account.get_balance():.2f}"
            
            
class Account:
    def __init__(self,owner, balance ):
        self.owner = owner
        self.__balance = balance
        
    def get_balance(self):
        return self.__balance
    
    def set_balance(self,amount):
        self.__balance = round(amount, 2)
        
    def deposit(self , amount):

            if amount <= 0:
                raise BankError("invalid amount")
            else:
                # self.balance = self.balance + amount
                self.set_balance(self.get_balance() + amount)
                # print(self.balance)
    
    def month_end(self):
        pass
            
class SavingAccount(Account):
    def __init__(self,owner, balance ):
        # self.owner = owner
        # self.balance = balance
        super().__init__(owner,balance)
    
    def withdraw(self,amount):
                if amount >0:
                    if self.get_balance() - amount >=100 :
                        self.set_balance(self.get_balance() - amount)
                        # self.get_balance() = self.get_balance() - amount
                        # print(f"Amount of {amount} has been deducted from your account")
                        # print(f"Your New Balance is {self.get_balance()}")
                    else:
                        raise BankError("insufficient funds")
                        # print(f"Your Balance is {self.balance}")
                else:
                    raise BankError("invalid amount")                            
    
    def month_end(self):
        new_balance = self.get_balance() * 1.02
        self.set_balance(new_balance)          
        
class CurrentAccount(Account):
    def __init__(self,owner , balance):
        super().__init__(owner,balance)
    def withdraw(self,amount):
            if amount >0:    
                if self.get_balance() - amount >=-500 :
                    self.set_balance(self.get_balance() - amount)
                    # self.get_balance() = self.get_balance() - amount
                    # print(f"Amount of {amount} has been deducted from your account")
                    # if self.get_balance() == 0:
                    #     print("Low Balance")
                    # elif self.get_balance() < 0: 
                    #     print(f"Your Credit is {abs(self.get_balance())} clear it up")
                    # else:
                    #     print(f"Your New Balance is {self.get_balance()}")
                else:
                    # print("insufficient funds")
                    raise BankError("insufficient funds")
                    # print(f"Your Balance is {self.balance}")
            else:
                raise BankError("invalid amount")

    def month_end(self):
            if self.get_balance() < 0:
                new_balance = self.get_balance() - 10
                self.set_balance(new_balance)  
                
class BankError(Exception):
    pass

        
bank = Bank()
# account1 = SavingAccount("Arham", 500)
# ali = CurrentAccount("Ali", 600)
# bank.add_account("Ali",ali)
# print(bank.accounts["Ali"].balance)
# bank.accounts["Sara"] = CurrentAccount("Sara", 300)
# print(bank.accounts["Sara"].balance)
# account2 = CurrentAccount("Ali", 600)
# print(account1.owner)
# print(account1.balance)
# print(bank.accounts["Ali"].owner)
# print(bank.accounts["Ali"].balance)
# print(account2.balance)

# account1.deposit()
# account2.deposit()



# bank.open_account("SAVINGS", "Ahmed", 500)
# bank.open_account("CURRENT", "Sara", 300)

# bank.accounts["Ahmed"].deposit(500)
# bank.accounts["Ahmed"].withdraw(500)

# print(bank.accounts["Ahmed"].get_balance())
# print(bank.accounts["Sara"].get_balance())
# bank.withdraw("Sara", 700)
# bank.withdraw("Ahmed", 100)
# print(bank.accounts["Ahmed"].get_balance())

# bank.deposit("Ahmed", 200)
# print(bank.accounts["Ahmed"].get_balance())

# bank.month_end()

# print("Ahmed:", bank.accounts["Ahmed"].get_balance())
# print("Sara:", bank.accounts["Sara"].get_balance())


# print(bank.statement("Ahmed"))
# print(bank.statement("Sara"))


# taking input lines through cmd and processing it line by line  
for line in sys.stdin:
    # print(line)
    parts = line.split()
    # print (parts)
    
    if not parts:
        continue 
    
    command  = parts[0].upper()
    
    try:
        if command == "OPEN":
                # Open account
                if len(parts) != 4:
                    print("Invalid command format")
                    continue
        
                account_type = parts[1].upper()
                owner = parts[2]
                amount = float(parts[3])
                
                if account_type not in ["SAVINGS", "CURRENT"]:
                    print("Invalid account type")
                    continue
                
                bank.open_account(account_type, owner, amount)
        
                print(f"Opened {account_type} account for {owner} with {amount:.2f}")   
        
        elif command == "DEPOSIT":
            # Deposit money
            if len(parts) != 3:
                print("Invalid command format")
                continue
            
            owner = parts[1]
            amount = float(parts[2])
            
            bank.deposit(owner,amount)
            print(f"{owner} balance: {bank.accounts[owner].get_balance():.2f}")
            
        elif command == "WITHDRAW":
            # Withdraw money
            if len(parts) != 3:
                print("Invalid command format")
                continue
                        
            owner = parts[1]
            amount = float(parts[2])
            
            bank.withdraw(owner,amount)
            print(f"{owner} balance: {bank.accounts[owner].get_balance():.2f}")
            
            
    
        elif command == "TRANSFER":
            # Transfer money
            if len(parts) != 4:
                print("Invalid command format")
                continue
            source = parts[1]
            destination = parts[2]
            amount = float(parts[3])
            
            bank.transfer(source,destination,amount)
            print(f"Transferred {amount:.2f} from {source} to {destination}")
            
    
        elif command == "MONTH_END":
            # Process month end
            if len(parts) != 1:
                print("Invalid command format")
                continue

            bank.month_end()
            print("Month end processed")
    
        elif command == "STATEMENT":
            # Display statement
            if len(parts) != 2:
                print("Invalid command format")
                continue
            
            owner = parts[1]
            # bank.statement(owner)
            print(bank.statement(owner))
    
        else:
            # Unknown command
            print("Invalid command format")
    
    except BankError as e:
        print(f"ERROR: {e}")
    
    
    
    
