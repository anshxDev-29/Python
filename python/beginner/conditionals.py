'''
language = input("Enter a programming language: ")
if language == "Python":
    print("Language is Python")
else:
    print("Language is not Python") 
    
    
user = 'Admin'
logged_in = True
if user == 'Admin' and logged_in:
    print("Welcome Admin")
else:
    print("Access Denied")
'''    
#Loops

nums = [1, 2, 3, 4, 5]
for num in nums:
    if num % 2 == 0:
        print(f"{num} is even")
        break
    else:
        print(f"{num} is odd")
letters = ['a', 'b', 'c', 'd']
for num in nums:
    for letter in letters:
        print(num, letter)
        
for i in range(10):
    if i%2==0:
        print(f"{i} is even")
    else:
        print(f"{i} is odd")
        
x = 0
while x<10:
    print(x)
    x+=1