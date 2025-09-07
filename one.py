a=int(input("enter a :"))
operator= input("enter operator(+,-,*,/) :")
b=int(input("enter b :"))

if (operator=='+'):
    print(a+b)
elif(operator=='-'):
    print(a-b)
elif(operator=='*'):
    print(a*b)
elif(operator=='/'):
    print(a/b)
else:
    print("INVALID INPUT")

