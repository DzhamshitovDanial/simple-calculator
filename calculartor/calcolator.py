print('This is the Simple calculator')
print('what operation do you want to do? + or - or / or *')
userinput=input()
print('now enter 2 numbers that you want to operate')
n1=int(input())
n2=int(input())
if userinput=='+':
    print(n1+n2)
elif userinput=='-':
    print(n1-n2)
elif userinput=='*':
    print(n1*n2)
elif userinput=='/':
    print(n1/n2)

