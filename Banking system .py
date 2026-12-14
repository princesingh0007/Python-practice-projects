#credit card validator

sum_even=0
sum_odd=0
total=0


credit_card=input("enter credit card no")

credit_card=credit_card.replace("-", "")
credit_card=credit_card.replace(" ", "")
credit_card=credit_card[::-1]

for num in credit_card[::1]:
    if int(num)%2==1:
        sum_odd+=int(num)



for num in credit_card[1::2]:
    num=int(num)*2
    if num >10:
        sum_even+=(1+num%10)
    else:
        sum_even+=num

total=sum_odd + sum_even

if total%10==0:
    print("valid")

else :
    print("not valid")
    

#bankig system 


def show_balance (balance) :
    print("********Balance********")
    print(f"your balance is ${balance:.2f}") 
    print("***********************")
    

def withdraw (balance):
    
    print("********withrow********")

    amount = float(input("enter amount to be withraw", end=" "))
    
    print("****************")

    if amount>balance:
        print("don't have sufficent amount")
        return 0
    
    else:
        return amount
    


def deposite ():
     
    print("********Deposite********")
     
    amount = float(input(f"enter amount to be deposite ", end=" "))

    print("************************")

         
     
    if amount<0:
        print("enter a postive amount", end="")
        return 0
    else:
        return amount


def main():

    balance = 0
    is_running=True
    
    
    while is_running:
        print("************************")
        print ("for Balance enter - 1")
        print ("for withdraw enter - 2")
        print ("for deposite enter - 3")
        print ("for Exit enter - 4")
        print("************************")
    
    
    
        user=input("enter your choice ")
        print("************************")
    
    
        if user == "1" :
            show_balance(balance)
        elif user == "2" :
            balance-=withdraw(balance)
        elif user == "3" :
            balance += deposite()
        elif user == "4":
            is_running = False
        else :
            print("enter a valid input")

if __name__=='__main__':
    main()
  