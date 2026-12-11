def add(a,b):
    return a+b

def substract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b !=0:
     return a/b
    else:
        print("division by zero is not possible")


while True:
            
   print("\n Menu")
   print("1. Add")
   print("2. Substract")     
   print("3. Multiply")      
   print("4. Divide")     
   print("5. Exit")

   choice = int(input("Enter Operation."))

   if choice == 5:
     print("Exiting Calculator")
     break
 
   num1 = float(input("Enter first number"))
   num2 = float(input("Enter second number"))

   if choice == 1:
     print(add(num1,num2))
   elif choice == 2:
     print(substract(num1,num2))
   elif choice == 3:
     print(multiply(num1,num2))
   else:
     print(divide(num1,num2))            
     

     
     