#print("Hello world!")
#def add(n1,n2):
    #return n1 + n2
#def subtract(n1,n2):
    #return n1 - n2
#def divide(n1,n2):
  #  return n1 / n2
#def multiply(n1,n2):
#    return n1 * n2

#n1 = int(input("Enter first number:"))
#n2 = int(input("Enter second number:"))
#print("\nRESULTS")
#print(f"\nSum: {add(n1, n2)}")
#print(f"\n Product: {multiply(n1, n2)}")
#print(f"\n result: {divide(n1, n2)}")
#print(f"\n balance: {subtract(n1, n2)}")#
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y != 0:
        return x / y
    else:
        return "Division by zero error"

def calculator():
    print("Simple Calculator")
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    while True:
        choice = input("Enter choice (1/2/3/4): ")

        if choice in ['1', '2', '3', '4']:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input. Please enter numeric values.")
                continue

            if choice == '1':
                print("Result:", add(num1, num2))
            elif choice == '2':
                print("Result:", subtract(num1, num2))
            elif choice == '3':
                print("Result:", multiply(num1, num2))
            elif choice == '4':
                print("Result:", divide(num1, num2))
        else:
            print("Invalid choice. Please select a valid operation.")

        next_calculation = input("Do you want to perform another calculation? (yes/no): ")
        if next_calculation.lower() != 'yes':
            break

    print("Thank you for using the calculator!")
