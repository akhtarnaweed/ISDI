'''Question 2: Factorial Calculator (Logic Building)
Write a program that takes a number from the user and calculates its factorial using a loop.'''

numb=input('Enter an integer to get its factorial: ')
# Check entered number is a natural number
try :
    numb=int(numb)
except:
    print('You have not entered a valid number')
    exit()
# Calculate Factorial using for loop
fact=1
for i in range(2,numb+1):
    fact *=i

print(f'Factorial of {numb} is {fact}')