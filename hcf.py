a= int(input("enter number:"))
b= int(input("enter number:"))
while a!=b:
    if a>b:
        a=a-b
    else:
        b=b-a
print(f"hcf is {a}")