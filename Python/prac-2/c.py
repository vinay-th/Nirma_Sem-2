
while(1):
    print()
    print("------Calculator-------")
    num1 = int(input("Enter number 1: "))
    num2 = int(input("Enter number 2: "))
    print("1. Add")
    print("2. Sub")
    print("3. Mul")
    print("4. Div")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if(choice == 1):
            print(f"Addition of {num1} + {num2} = {num1 + num2}")
    elif(choice == 2):
            print(f"Subtraction of {num1} - {num2} = {num1 - num2}")
    elif(choice == 3):
            print(f"Multiplication of {num1} * {num2} = {num1 * num2}")
    elif(choice == 4):
            if num2 != 0:
                print(f"Division of {num1} / {num2} = {num1 / num2}")
            else:
                print("Cannot divide by zero")
    elif(choice == 5):
            print("Exiting...")
            break
    else:
        print("Enter valid number")
