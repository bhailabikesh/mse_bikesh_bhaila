# Temperature converter

#Ask for user to enter degree
degree_input = input("What's the temperature? ")

if degree_input.startswith('F'):
    fahrenheit = float(degree_input[1:])
    celsius = (fahrenheit - 32) * 5/9
    print(f"{fahrenheit} degrees Fahrenheit is converted to {celsius:.2f} degrees Celsius")

elif degree_input.startswith('C'):
    celsius = float(degree_input[1:])
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius} degrees Celsius is converted to {fahrenheit:.2f} degrees Fahrenheit")

else:
    print("Invalid input. Please enter the temperature with the correct 'C' or 'F'.")