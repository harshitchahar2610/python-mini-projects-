import random

def win_game(user,computer):
    if user==computer:
        return None

    # Snake vs Water
    if user =="s" and computer=="w":
        return True
    if user =="w" and computer=="s":
        return False

    # Water vs Gun
    if user =="w" and computer=="g":
        return True
    if user =="g" and computer=="w":
        return False

    # Gun vs Snake
    if user =="g" and computer=="s":
        return True
    if user =="s" and computer=="g":
        return False

rand_no= random.randint(1,3)

print("\nComputer(s) turn: Snake(s) Water(w) Gun(g) \n") 
if (rand_no==1):
    computer="s"
elif( rand_no==2):
    computer="w"
else:
    computer="g"        

user=input("Your turn: Snake(s) Water(w) Gun(g)=   ").lower()

result=win_game(user,computer)
print(f"Computer chose {user}") 
print(f"Computer chose {computer}")

if(result==None):
    print("The game is a tie!")
elif(result):
    print("You Win!")
else:
    print("You Lose!")