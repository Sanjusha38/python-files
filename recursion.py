'''def fun ():
    if base_con:
        return
    fun()'''

'''recurssion :function calling itself'''

'''def display(n):
    if n>10:
        return
    print(n)
    display(n+1)
display(1)    
'''

'''def display(n):
    if n>10:
        return
    print("before:",n)
    display(n+1)
    print("after:",n)
'''
'''
display("python programming")

'''
'''
def display(s,i):
  if i ==len(s):
       return
  display(s,i+1)
  print(s[i])

display("python programming", 0)'''

def display(s,i):
    if i==len(s):
          return
    display(s,i+1)
    print(s[:i+1])
display("python programming", 0)     
