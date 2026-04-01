''' My first program output should be
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5'''
# Code starts here
for i in range(1, 6):
    
    # inner loop prints numbers from 1 to i
    for j in range(1, i + 1):
        print(j, end=" ")
    
    # outer loop move to next line
    print()  