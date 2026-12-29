def get_positive_number(message):
    while True:
        try:
            num = float(input(message))
            if num > 0:
                return num
            else:
                print("กรุณาใส่เลขมากกว่า 0")
        except ValueError:
                print("กรุณาใส่แค่เฉพาะตัวเลขเท่านั้น")

def calculate_bmi(weight, height):
    height_m = height/100
    return weight/height_m**2

def get_category(bmi):
    if bmi<18.5:
        return "คุณผอม"
    elif bmi<25:
        return "คุณสมส่วน"
    elif bmi<30:
        return "คุณท้วม"
    else:
        return "คุณอ้วน"

height = get_positive_number("กรุณาใส่ส่วนสูงของคุณ : ")
weight = get_positive_number("กรุณาใส่น้ำหนักของคุณ : ")
bmi = calculate_bmi(weight,height)
category = get_category(bmi)
print(f"BMI: {bmi:.2f}")
print(category)