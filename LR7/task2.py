import random  

def list_actions(x):
    print(x)
    
    a = x[:3]
    b = x[-1]
    c = x[1:6]
    d = sum(x[2:10])
    
    return a, b, c, d

x = [random.randint(0, 10) for _ in range(10)]  

print(list_actions(x))           