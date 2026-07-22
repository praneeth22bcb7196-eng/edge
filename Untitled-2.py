weight = float(input("Enter the weight in Kg:"))
height = float(input("Enter height in feet:"))
bmi = weight/height**2
if bmi < 12:
    print(f"Your BMI is {bmi}. You are  underweight")
elif bmi < 20:
    print(f"Your BMI is {bmi}. You are weight is normal")
elif bmi < 25:
    print(f"Your BMI is {bmi}. you are overweight")
elif bmi < 30:
    print(f"Your BMI is {bmi}. you are obessed")
else:
    print("Your are clinically obessed")
