try:
    number = int(input("Enter a number: "))
    print(number)
except ValueError as ex:
    print("Invalid input. Please enter a valid integer.",ex)