try:
    num1 = int(input("Enter number 1 = "))
    num2 = int(input("Enter number 2 = "))
    print(f"num1/num2 = {num1/num2}")
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Please, enter valid value")
# or both together
# except (ValueError, ZeroDivisionError):
#     print("Invalid input. Try again.")
except:
    print("Some error occured")