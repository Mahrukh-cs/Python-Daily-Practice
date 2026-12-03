try:
    num1 = int(input("Enter num 1 = "))
    num2 = int(input("Enter num 2 = "))
    print(f"num1/num2 = {num1/num2}")
except Exception as e:
    print(type(e).__name__)
    print(e)
