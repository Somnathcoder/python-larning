

class Account:

    def __init__(self, acc_No ,acc_Balance ):
        self.acc_No = acc_No
        self.acc_Balance = acc_Balance

    def amt_Credit(self , amt ):
        self.acc_Balance += amt
        print("Your Aacc_Balancemt is :",amt ,"credited successfully...!!!") 
        aa = self.acc_Balance  
        print("Your Aviable amt is :",aa )
        
    def amt_Debit(self , amt ):
        self.acc_Balance -= amt
        print("Your Amt is :",amt ," debited successfully...!!!") 
        aa = self.acc_Balance  
        print("Your Aviable amt is :",aa )
        
    def aviable_Bal(self):
        aa = self.acc_Balance  
        print("Your Aviable amt is :",aa )         


acc =Account(123456 , 1000)   

no = int(input("Enter the No 1 for Credit Amt ,Enter the No 2 for Debit Amt , Enter the any no for Aviable Amt "))

if no == 1:
    acc.amt_Credit(int(input("Enter credit amt :")))
elif no == 2:
    acc.amt_Debit(int(input("Enter Debit amt :")))
else:
    acc.aviable_Bal()        