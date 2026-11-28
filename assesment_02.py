def greet() :
    full_name = input("Enter your full name: ")
    space_position = full_name.find(" ")
    first_name = full_name[0:space_position]
    last_name = full_name[space_position+1:]

    capital_first_name = first_name.capitalize()
    capital_last_name = last_name.capitalize()
    print(f"Hello {capital_first_name}, {capital_last_name}")


greet()
