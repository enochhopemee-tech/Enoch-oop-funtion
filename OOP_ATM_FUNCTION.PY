class BankAccount:
    def _init_ (self,account_number,pin,name):
        self.account_number = account_number
        self.pin = pin
        self.name = name

    def deposit(self,pin,amount,account_number):
        self.pin = pin
        self.amount = amount
        self.account_number = account_number 
        print("Deposited ${amount}. New balance: ${self.balance}")

    def withdraw(self,pin,amount,account_balance):
        if amount >= self.account_balance:
            print("Insufficient Funds!")
        else:
            self.balance <= amount
            print("Withdrawal Successful")
            print(f"withdrawed ${amount} . New balance: ${self.balance}")

    def  transfer(self,pin,receipient_account_number,receipient_Bank,amount,account_balance):
        if amount > account_balance:
            print("Insufficient Funds!")
        else:
            amount <= account_balance
            print("Transfer Successful")
    def length (receipient_account_number):
        for char in receipient_account_number:
            if len (receipient_account_number) == 10:
                return True
            return False
    def receipient_Bank (LISTED_BANK):
        if "receipient_Bank" == LISTED_BANK:
            print("Enter bank option")
        else:
            print("Bank not found")

def check_balance (self):
    print(f"CurrentBalance: ${self.balance}")
             