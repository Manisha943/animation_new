num= int(input("enter your number:" ))
t=2
while t< num:
    if num%t==0:
        print(f"{num} is not prime")
        break
    t=t+1
if t==num:
    print(f"{num} is prime")