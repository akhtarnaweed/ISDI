'''Question 3: Login System (Real-World Scenario)
Create a simple login system where:
User has 3 attempts to enter correct password
If correct → print "Access Granted"
If wrong after 3 attempts → print "Account Locked"
 Extra Challenge (optional):
Show remaining attempts to the user'''
# Code starts here

password='1947'

for i in range(1,4):
    pas=input('Enter your password: ')
    if pas==password:
        print('Access Granted')
        break
    if i<3:
        print(f'You have {3-i} more attempts')  
    else:
        print('Account Locked')  