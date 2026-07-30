# name = "Manisha"
# roll = 101
# marks = 85

# print("Name", name, sep=" : ")
# print("Roll No", roll, sep=" : ")
# print("Marks", marks, sep=" : ")

# a = 10
# b = 20

# print("A", a, sep=" = ", end="   ")
# print("B", b, sep=" = ")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Sum", a+b, sep=" = ", end="  ")
print("Product", a*b, sep=" = ")
print(a*3)

for i in range(1, 6):
    print("*" * i)