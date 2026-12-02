try:
    age = int(input("Enter your age: "))
    if age >0 and age <= 18:
        print("Not Adult")
    elif age < 0:
        print("Age cannot be negative")
    elif age == 0:
        print("Age cannot be zero")
    else:
        print("Adult")
except ValueError:
    print("Please, Enter valid age")

print("Work Done!")