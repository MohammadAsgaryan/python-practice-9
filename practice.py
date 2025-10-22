import random

def gusses_numder():
    
    secret = random.randint(1, 100)
    
    while True :
        guess = int(input())
        
        if guess < secret :
            print("عدد بزرگتره")
        elif guess > secret :
            print("عدد کوچیکتره")
        else:
            print("عدد درسته")
            break
        
gusses_numder()