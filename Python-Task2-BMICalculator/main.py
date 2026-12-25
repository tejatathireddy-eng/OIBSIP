print("Welcome to BMI Calculator")

try:
    weight = float(input("Enter your weight in kg: "))
    height = float(input("Enter your height in metres: "))

    if weight <= 0:
        print("Error: Weight must be greater than zero.")

    elif height <= 0:
        print("Error: Height must be greater than zero.")

    else:
        bmi = weight / (height ** 2)

        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        print("Your BMI is:", round(bmi, 2))
        print("Your Category is:", category)

except ValueError:
    print("Error: Please enter numeric values only.")
