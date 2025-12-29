
x=int(input("enter a num 1:"))
y=int(input("enter a num 2:"))
def add(x,y):
       return x+y
def sub(x,y):
       return x-y
def mul(x,y):
       return x*y
def div(x,y):
       return x/y
def power(x,y):
       return x**y
print("1.addition")
print("2.subtraction")
print("3.multiplication")
print("4.division")
print("5.power")
try:
    choice=int(input("enter your choice:"))
    if choice==1:
       print("addition is:",add(x,y))
    elif choice==2:
       print("subtraction is:",sub(x,y))
    elif choice==3:
       print("multiplication is:",mul(x,y))
    elif choice==4:
       print("division is:",div(x,y))
    elif choice==5:
       print("power is:",power(x,y))
    else:
       print("invalid choice")
except ZeroDivisionError:
    print("denominator cannot be zero")
except ValueError:
    print("input must be an integer")