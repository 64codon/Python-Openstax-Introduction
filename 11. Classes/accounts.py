class Account:    
    def __init__(self, name="", amount=0): 
        self.name = name
        self.amount = amount    

    def __str__(self):
        return f"{self.name}: ${self.amount}"

    def __add__(self, other):
        # Add code to allow adding int values too
        if isinstance(other, Account):
          return Account(self.name + ", " + other.name,
                        self.amount + other.amount)
        else:
            return Account(self.name, self.amount)

name_a = input() # Str
amt_a = int(input()) # Int
acct_a = Account(name_a,  amt_a) # Object (Returns as string)
name_b = input() # Str
amt_b = int(input()) # Int
acct_b = Account(name_b, amt_b) # Object (Returns as string)

acct_ab = acct_a + acct_b # Combine accounts
print(acct_ab) # Print the Now String Object

fund = int(input()) # Enter an integer
acct_ab = acct_ab + fund # Add an integer to the account's amount
print(acct_ab)