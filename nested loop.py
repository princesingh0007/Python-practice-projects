#nested loops

row=int(input("enter the no of rows"))
columns=int(input("enter the no of columns"))

symbol=input("enter a symbol to use")

for X in range(row):
    for y in range(columns):
        print(symbol,end=" ")
    print()
