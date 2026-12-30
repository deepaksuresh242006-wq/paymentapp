class paymentapp:
    def __init__(self):
          self.balance=0
    def addmoney(self,amount):
         self.balance += amount
         print(f"add money {amount} total balance {self.balance}")
    def makepayment(self, amount):
        if amount >= self.balance:
            print("insufficent balance")
        else:
             self.balance -= amount
             print(f"make payment amount is {amount} total amount is {self.balance}")
    def viewbalance(self):
        print(f"total balance is {self.balance}")
def main():
     app=paymentapp()

     while True:
          print('''
            1.add money
            2.makepayment
            3.viewbalance
            4.exite
          
          ''')
          choice=int(input("enter your choice:"))
          if choice==1:
               amount=float(input("enter your deposite amount "))
               app.addmoney(amount)
          elif choice==2:
               amount=float(input("enter your makepayment amount"))
               app.makepayment(amount)
          elif choice==3:
               app.viewbalance()
          elif choice == 4:
               print("exiting app bye")
          else:
               break
               
if __name__ == "__main__":
    
    main()

          
          
             