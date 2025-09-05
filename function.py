
def greet(name):
    print("Hello, World!")
    print('Hi',name)
    

greet('raj')
greet('ram')
greet('ravi')

def add(a,b):
    return a + b

print(add(2,3))


def get_full_name(first_name, last_name):
    return first_name + " " + last_name

name=(get_full_name("Raj","Kumar"))
print(name)

# avoid global variables



    
    #lambda functions 
    
square = lambda x: x * x
print(square(5))


