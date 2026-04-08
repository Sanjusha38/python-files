import random '''random module means generating random values'''
random.seed(7)
print(random.random())'''any thing 0-1'''
print(random.randint(1,6))'''any thing from 1-6'''
print(random.uniform(1,6))''' random float values'''

l = ['java','python','c++','css','html']

print(random.choice(l))
print(random.choices(l,k=2))
