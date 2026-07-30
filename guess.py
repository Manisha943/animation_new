import random 
cmpnum= random.randint(1,10)
print(cmpnum)
gscnt=1
while gscnt<=3:
    gsnum= int (input("enter your guess"))
    if gsnum==cmpnum:
        print("win 7 crore:")
        break
    gscnt= gscnt+1
if gscnt>3:
    print(f"you lost the game. computer number was{cmpnum}")
