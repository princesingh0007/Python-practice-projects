# print("hello baby")
# # print("the life is said without her")
# first_name="ram"
# print(f "my name is {first_name}")

# #integers
# pi=43

# print(f"my age is {pi}")


#float

# pi=33.5
# print(f"the num is {pi}")

#bollean

# name= True

# print(f"the work is {name}")

# marks= str(42.5)
# print(type(marks))

# name=''

# name=bool(name)

# print(name)


# name=input("enter your name" )

# print(f"hello{name}")

# pi=3.14
# radius=int(input("enter radiusS:"))
# area=pi*radius**2
# print(f"the area is {area}" )


# import math
# radius=float(input("enter a radius"))

# circum=math.pi*pow(radius,2)

# print(f"the circumference is{circum}")


# import math

# a=float(input("enter the perpendicular"))
# b=float(input("enter the base"))

# c=math.sqrt(pow(a,2)+pow(b,2))

# print(f"the c is :{round(c,2)}")


# online=False

# if online:
#     print("so ja boss dk")

# else:
#     print("soota hai bc")



# year=int(input("enter year"))

# if year%4==0 and year%100!=0 :
#     print(f"the {year} is  a leap year")

# elif year%400==0 :
#     print(f"the year is leap year")

# else :
#     print("not a leap year")


#calculator

# operator=input("enter operator(+ - * /)")

# num1=int(input("enter a num "))
# num2=int(input("enter a 2nd num"))

# if operator== "+" :
#   result=num1+num2
#   print(f"{result}")
# elif operator== "-" :
#   result=num1-num2
#   print(f"{result}")
# elif operator== "/" :
#   result=num1/num2
#   print(f"{result}")
# elif operator== "*" :
#   result=num1*num2
#   print(f"{result}")

# python weight convertor


# unit = input("is this temperature in C/F :")

# temp = float(input("Enter the temperature :"))

# if unit == "C" :
#     temp = round((9* temp) / 5 + 32 , 1)
#     print(f"the temp is {temp} ")

# elif unit =="F" :
#     temp = round((temp - 32)*5 / 9, 1)
#     print(f"the temp is {temp}")

# else :
#     print("the temp unit is invalid")



# age= 20

# status= "adult" if age>18 else "minor"

# print(status)

# temp=23

# status= "hot" if temp>24 else "thand ne gand phad rakhi hai"

# print (status)

# user_name= input("enter useer name")

# if len(user_name)>12 :
#     print("the user name should be less then 12 char")
# elif not user_name.find(" ")==-1:
#     print("user name can't contain spaces")
# elif not user_name.isalpha():
#     print("your user name can't contain numbers")


# else :
#     print(f"hello {user_name}")


# email= input("enter your email name")



# username=email[:email.index("@")]
# domain=email[email.index("@")+1:]

# print(f"your username and domain is {username} and {domain}")


# p=0
# r=0
# t=0

# while  p<=0:
#     p=float(input("enter p amount:"))
#     if p<=0:
#         print(" amount not valid")
  
# while  r<=0:
#     r=float(input("enter r amount:"))
#     if r<=0:
#         print(" amount not valid")

# while  t<=0:
#     t=float(input("enter t amount:"))
#     if t<=0:
#         print(" amount not valid")

# a=p*pow(1+r/100,t)

# print(f"the amount {a:.2f}")


# name= "prince"

# for char in name :
#     print (char)




#nested loops

# row=int(input("enter the no of rows"))
# columns=int(input("enter the no of columns"))

# symbol=input("enter a symbol to use")

# for X in range(row):
#     for y in range(columns):
#         print(symbol,end=" ")
#     print()

# #count down counter


# import time

# my_time=int(input("entern time i seconds"))

# for i in range(my_time,0,-1):
#     second=int(i%60)
#     minutes=int(i/60)%60
#     hour=int(i/3600)%60
#     print(f"{hour:02}:{minutes:02}:{second:02}")
#     time.sleep(1)

# print("party time")



#shoping 

# foods=[]
# prices=[]
# total=0

# while True:
#     food=input("enter food to buy (q to quit): ")
    
#     if food.lower() == "q":
#         break

#     else:
#         price = float(input(f"enter the price of a {food}: $"))
#         foods.append(food)
#         prices.append(price)

# print("-----your cart-----")

# for food in foods:
#     print(food)

# for price in prices:
#     total = total + price

# print(f"the total amount is {total}")



#num-pad 

# num_pad= ((1, 2, 3),
#           (4, 5, 6),
#           (7, 8, 9),
#           ("*", 0, "#"))

# for row in num_pad:
#     for num in row:
#         print(num,end=" ")
#     print()



  # Python quiz game


# questions= ("how many elements are in periodic table?: " ,
#             "which lays largest eggs?:",
#             "which is the most abudant gas in the earth's atmosphere?:")

# options= (("A. 116","B. 117","C. 118","D. 119"),
#           ("A. Whale","B. Crocodile","C. Elephant","D. OStrich"),
#           ("A. Nitogen","B. oxygen","C. CO^2","D. Hydrogen"))

# answers = ("C", "D", "A")
# guesses = []
# score = 0
# question_num = 0


# for question in questions:
#     print("--------------------------------")
#     print(question)

#     for option in options[question_num]:
#         print(option)

#     guess = input("Enter (A, B, C, D):").upper()
#     guesses.append(guess)
#     if guess == answers[question_num]:
#         score += 1
#         print("correct")
#     else:
#         print("Incorrect")
#         print(f"{answers[question_num]} is the correct answer")


#     question_num += 1


# print("------------------------------------")
# print("               Result               ")
# print("------------------------------------")


# print("answers: ", end="")
# for answer in answers:
#     print(answer, end=" ")
# print()


# print("your answers:", end="")
# for guess in guesses:
#     print(guess, end=" ")

# print()



# score = int(score / len(questions)*100)
# print(f"your score {score}%")



# import random


# options=("rock","paper","scissors")

# playing = True

# score=0
# lose=0

# while playing:
#     player=None
#     computer = random.choice(options)


#     while player not in options:
#         player = input("enter a choice b/w (rock ,papper, scissors): ")


#         print(f"Player:{player}")
#         print(f"computer:{computer}")

#     for player in options:
        
#         if player == computer :
#             print("it was an tie")
#         elif player == "paper" and computer == "rock" :
#            print("you are the winner")
#            score+=1
#         elif player == "scissors" and computer == "paper" :
#             print("you are the winner")
#             score+=1
#         elif player == "rock" and computer == "scissors" :
#             print("you are the winner")
#             score+=1
#         else :
#             print("you lose!")
#             lose+=1
            
#     print(f"your score {score} and your {lose}")
        







# class work 
#8a

# numbers=input("enter comma-seprated numbers:")
# numbers_list=numbers.split(",")
# numbers_tuple=tuple(numbers_list)
# print("List",numbers_list)
# print("tuple:",numbers_tuple)


#8B
# def add(a,b):
#     return a+b

# def square(x):
#     return x*x

# def area_of_circle(radius):
#     pi = 3.14159
#     return pi * radius**2


# def clculate_bmi(weight, height):
#     bmi = weight / (height**2)
#     if bmi < 18.5:
#         return f"BMI: {bmi:.2f}-underweight"
#     elif 18.5<=bmi<25:
#         return f"BMI: {bmi:.2f}-normal weight"
#     elif 25<= bmi < 30:   
#         return f"BMI: {bmi:.2f}-overweight"
#     else:  
#         return f"BMI: {bmi:.2f}-obese"
    

# def max_of_these(a,b,c):
#     return max(a,b,c)



# print("addition",add(10,5))
# print("square:",square(6))
# print("area of circle",area_of_circle())
# print("clculate bmi",clculate_bmi())

#back to work


# import random
# import string

# chars= " " + string.punctuation + string.digits + string.ascii_letters
# chars = list(chars)
# key = chars.copy()

# random.shuffle(key)

# print(chars)
# print(key)


#Encrypt

# plain_text = input("enter your text you want to encrypt")
# cipher_text = ""

# for letter in plain_text:
#     index = chars.index(letter)
#     cipher_text +=key[index]

# print(f"original message:{plain_text}")
# print(f"cipher message:{cipher_text}")

# cipher_text = input("enter the encoded message")
# plain_text = ""
# for letter in cipher_text:
#     index = key.index(letter)
#     plain_text +=chars[index]

# print(f"cipher message:{cipher_text }")
# print(f"original message:{plain_text}")



# grades=[30,40,50,80,70]
# highest_grades=[grade for grade in grades if grade>70]
# print(highest_grades)


#credit card validator

# sum_even=0
# sum_odd=0
# total=0


# credit_card=input("enter credit card no")

# credit_card=credit_card.replace("-", "")
# credit_card=credit_card.replace(" ", "")
# credit_card=credit_card[::-1]

# for num in credit_card[::1]:
#     if int(num)%2==1:
#         sum_odd+=int(num)



# for num in credit_card[1::2]:
#     num=int(num)*2
#     if num >10:
#         sum_even+=(1+num%10)
#     else:
#         sum_even+=num

# total=sum_odd + sum_even

# if total%10==0:
#     print("valid")

# else :
#     print("not valid")
    

# bankig system 


# def show_balance (balance) :
#     print("********Balance********")
#     print(f"your balance is ${balance:.2f}") 
#     print("***********************")
    

# def withdraw (balance):
    
#     print("********withrow********")

#     amount = float(input("enter amount to be withraw", end=" "))
    
#     print("****************")

#     if amount>balance:
#         print("don't have sufficent amount")
#         return 0
    
#     else:
#         return amount
    


# def deposite ():
     
#     print("********Deposite********")
     
#     amount = float(input(f"enter amount to be deposite ", end=" "))

#     print("************************")

         
     
#     if amount<0:
#         print("enter a postive amount", end="")
#         return 0
#     else:
#         return amount


# def main():

#     balance = 0
#     is_running=True
    
    
#     while is_running:
#         print("************************")
#         print ("for Balance enter - 1")
#         print ("for withdraw enter - 2")
#         print ("for deposite enter - 3")
#         print ("for Exit enter - 4")
#         print("************************")
    
    
    
#         user=input("enter your choice ")
#         print("************************")
    
    
#         if user == "1" :
#             show_balance(balance)
#         elif user == "2" :
#             balance-=withdraw(balance)
#         elif user == "3" :
#             balance += deposite()
#         elif user == "4":
#             is_running = False
#         else :
#             print("enter a valid input")

# if __name__=='__main__':
#     main()
  



# full_name = lambda first, last: first + " " + last        
        
# print(full_name("Prince" , "Singh"))  
        

# is_even=lambda x: x%2==0

# print(is_even(4))


# fruits=("apple","banana","pineapple","mango")
# fruits=tuple(sorted(fruits,reverse=True))
# print(fruits)
        
# fruits = {"apple" : 32,
#           "banana": 56,
#           "coconut" : 99,
#           "govava" : 78,}

# #fruits = dict(sorted(fruits.items(),key=lambda items:items[0],reverse=True))
# fruits = dict(sorted(fruits.items(),key=lambda items:items[1]))

# print(fruits)

# class Fruit:
#     def __init__(self,name , calories):
#         self.name = name
#         self.calories = calories

#     def __repr__(self):
#         return f"{self.name}: {self.calories}"
    
# fruits= [ Fruit("banana",105),
#           Fruit("apple",304),
#           Fruit("mango",555),
#           Fruit("orange",565)]
 

# fruits=sorted(fruits,key=lambda fruit:fruit.name,reverse=True)
# print(fruits)


# import json

# student = {
#     "name":"Kalua ka launda",
#     "age": 16,
#     "job": "muth marna dusre ka "
# }
# file_path="C:/Users/Prince/OneDrive/Desktop/output.txt"

# try:
#     with open(file_path,"a") as file:
#        json.dump(student,file,indent=4)
#        print(f"json file'{file_path}' was created")

# except Exception:
#     print("loo bete hug diya na ")

# def read_file(file_path):
#     with open(file_path) as file:
#         for line in file:
#             yield line.strip()

# file_path = "C:\\Users\\Prince\\OneDrive\\Desktop\\file.txt"
# for line in read_file(file_path):
#     print(line)




# file_path = "C:\\Users\\Prince\\OneDrive\\Desktop\\file.txt"

# with open(file_path) as file:
#     lines = (line.strip for line in file )
#     for line in lines :
#         print(line)


# import requests

# base_url="https://pokeapi.co/api/v2/"

# def get_pokemon(name):
#     url=f"{base_url}/pokemon/{name}"
#     response = requests.get(url)

#     if response.status_code ==200:
#         pokemon_data=response.json()
#         return pokemon_data
    
#     else:
#         print(f"something went wrong {response.status_code}")


    

    


# pokemon_name="charizard"
# pokemon_data=get_pokemon(pokemon_name)

# if pokemon_data:
#     print(f"name: {pokemon_data["name"].capitalize()}")
#     print(f"height: {pokemon_data["height"]}")

# else:
#     print("Kuch too gadbad hai daya")

#Boiler plate code for graphical user interface

# import sys
# from PyQt5.QtWidgets import QApplication, QMainWindow
# from PyQt5.QtGui import QIcon


# class MainWindow(QMainWindow):
#         def __init__(self):
#                 super().__init__()
#                 self.setWindowTitle("Bhang bossda gui")
#                 self.setGeometry(700,300,500,500)
#                 self.setWindowIcon(QIcon("download.jpg"))
    
    

# def main():
#         app = QApplication(sys.argv)
#         window =MainWindow()
#         window.show()
#         sys.exit(app.exec_())


# if __name__ =="__main__":
#         main()



# the second program 

    
# import sys
# from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
# from PyQt5.QtGui import QFont,QIcon
# from PyQt5.QtCore import Qt


# class MainWindow(QMainWindow):
#         def __init__(self):
#                 super().__init__()
#                 self.setWindowTitle("Bhang bossda gui")
#                 self.setGeometry(700,300,500,500)
#                 self.setWindowIcon(QIcon("download.jpg"))


#                 label = QLabel("Hello",self)
#                 label.setFont(QFont("Times new roman",40))
#                 label.setGeometry(0,0,500,100)
#                 label.setStyleSheet("color:#292929;"
#                                     "background-color:#89CFF0;"
#                                     "font-weight: bold;" 
#                                     "font-style:italic;"
#                                     "text-decoration:Underline;")
                

#                 label.setAlignment(Qt.AlignCenter)
    
    

# def main():
#         app = QApplication(sys.argv)
#         window =MainWindow()
#         window.show()
#         sys.exit(app.exec_())


# if __name__ =="__main__":
#         main()
