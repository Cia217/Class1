print("POWER CALCULATOR")

base= int(input("Enter your base number: "))
exponent=int(input("Enter the power (exponent): "))

result = 1
for i in range(1, exponent + 1):
    result= result * base
    print("Step",i,": reesult=", result)

    print(" \nAnswer:", base,"to the power", exponent, "=", result)