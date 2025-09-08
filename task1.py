class RegForm:
    amount_expected_to_pay =50_000
    def __init__(self, firstname,lastname,address,amount):
        self.firstname =firstname
        self.lastname = lastname
        self.address = address
        self.amount_by_student =50_000
    
    
    def balance(self):
        return   self.amount_expected_to_pay - self.amount_by_student
    def BalanceMessage(self):
        if self.balance()==0:
            return " fees paid complete"
        else:
            return f"the remaining balance is{joseph.balance()}"
    def Welcome(self):
        return f"welcome to blockfuselab :{joseph.firstname} S"        
    def details(self):
        return f"firstname:{self.firstname}\n lastname:{self.lastname}\n address:{self.address}\n amount:{amount_by_student}"
joseph =RegForm("joseph","samuel","jos",30_00)
Dorcas=RegForm("Dorcas", "john","Kaduna",50_000)

print(joseph.firstname,joseph.lastname,joseph.address,joseph.amount_by_student)
print(Dorcas.firstname,Dorcas.lastname,Dorcas.address,Dorcas.amount_by_student)
print(joseph.balance())
print(Dorcas.Welcome())
print(joseph.BalanceMessage())
