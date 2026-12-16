# for number in range (1 , 6):
#     if number == 3: 
#         continue
#     print(number)

for number in range (1, 16):
    if number % 2 ==0:
        continue
    print (number)    

pin = ("1234")
balance= 80000
user_pin=input("Enter your PIN:")

if user_pin == pin:
    print("welcome back")
else:
    print("Incorrect password")


if balance <= 0:
    print("Invalid")        
elif balance > balance :
    print ("exceeded limit" )  
else:
    print("Balance:", balance)    