# for i in range (6):
#   print ("hello")

# n = int(input("Enter number:")) 

# sum= 0
# for i in range(1, n+1):
#   sum= sum + 1
#   print(sum)

word = input("Enter a word:")
reverse= ""
for i in word:
    reverse= i + reverse
print(reverse)