'''n = int(input("Enter the size:"))
for row in range(5):
    for col in range(10):
        print('*',end='')
    print()
o/p : 
**********
**********
**********
**********
**********'''

'''n = int(input("enter the number:"))
for i in range(5):
    for j in range(5):
        print((i + j) % 2, end="")
    print()
o/p:
enter the number:5
01010
10101
01010
10101
01010'''

'''n = int(input("enter the number:"))
for i in range(1,5):
    print("*"*i)'''


'''or'''
n =int(input())
for row in range(n):
    for col in range(row +1):
        print('*',end='')
    print()
    '''
 0123
0   *
1  **
2 ***
3****
'''
n = int(input("enter the size:"))
for row in range(n):
    for col in range(n-row):
        print('*',end='')
    print()


'''
 01234
0*****
1****
2***
3**
4*

  5-0-1 = 4
  5-1-2 = 3
  5-2-3 = 2
  5-3-2 = 1
'''
'''n = int(input("enter the size:"))
for row  in range(n):
     for spc in range(n-row-1):
              print('',end ='')
     for col in range(row+1):
              print('*',end='')
      print()'''

'''
0-1
1-1
2-1
3-1'''

'''n = int(input("enter the size:))
for row in range(n):
    for col in range(n):          
        if row ==0 or row==n-1 or col==0 or col==n-1:
              print('*',end='')
        else:
              print('',end='')
    print()'''
    '''
*****
*   *
*   *
*   *
*****
    '''
n = int(input("enter the number"))
for row in range(n):
    for col in range(n):
        if row ==0 or col==0 or:
            print('*',end='')
        else:
            print(' ',end=' ' )
     print()       
    
    
        
    

n = int(input("enter the number"))
for row in range(n):
    for col in range(n):
        if row ==0 or row==n-1 or row+col==n-1:
            print('*',end='')
        else:
            print(' ',end=' ' )
     print()       
'''    
*****
   *
  *
 *
*****
'''

'''n = int(input("enter the number: "))

for row in range(n):
    for col in range(n):
        if row == col or row + col == n - 1:
            print('*', end='')
        else:
            print(' ', end='')
    print()
'''
'''
*   *
 * *
  *
 * *
*   *
'''
