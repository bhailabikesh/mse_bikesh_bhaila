# BMI Calculator App

# Ask for person's weight and height
weight = float(input("Enter body weight (in kg): "))
height = float(input("Enter length (in m): "))

# calculation of bmi
bmi = weight/(height*height)

# Conditional Statement 
if (bmi < 18.5): 
    print(f"Underweight with BMI {bmi}")
elif (bmi >= 18.5 and bmi <= 24.9):
    print(f"Normal weight with BMI {bmi}")
elif (bmi >= 25 and bmi <= 29.9) :
    print(f"Overweight with BMI {bmi}")
elif (bmi >= 30):
    print(f"Obese with BMI {bmi}")
else :
    print("Invalid Input")