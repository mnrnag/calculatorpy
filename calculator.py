def add(p,q):
    return p+q
def subtract(p,q):
    return p-q
def multiplication(p,q):
    return p*q
def division(p,q):
    return p/q


print("pleas select the operation")
print("a.ADD")
print("b.SUB")
print("ac.MUL")
print("d.DIV")

choice=input("pleas enter your choice(a/b/c/d):")
num_1=int(input("please enter the first number:"))
num_2=int(input("please enter your second number:"))

if choice=='a':
    print(num_1, "+" , num_2, "=" , add(num_1,num_2))

elif choice=='b':
    print(num_1, "-" , num_2, "=" , subtract(num_1,num_2))

elif choice=='c':
    print(num_1, "*" , num_2, "=" , multiplication(num_1,num_2))

elif choice=='d':
    print(num_1, "/" , num_2, "=" , division(num_1,num_2))

else:
    print("this is an invalid number")