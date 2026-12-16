def factorial(n):
    if n<=1:
       return 1

    return n*factorial(n-1)   

def printFact():
    num = int(input("Enter a number to calculate its factorial"))
    result = factorial(num)
    print(result)
    
printFact()