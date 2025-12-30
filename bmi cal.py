print("BMI Calculator")
height = int(input("What's your height in cm? "))
weight = int(input("What's your weight in kg?"))
bmi = weight / (height ** 2)
if bmi < 18.5:
    print("Underweight !")
elif bmi < 25:
    print("Normal weight !")
else:
    print("Overweight !")