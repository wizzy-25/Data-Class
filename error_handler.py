try:
# retirement age calculator
    worker_age = input('enter workers_age here: ').strip()
    if not worker_age.isdigit():
        raise ValueError ("Enter age in figure")
    age = int(worker_age)
    if not 18 <= age <= 25:
     raise ValueError ("worker's age must be between 18 and 25")
except ValueError as e:
    print(f"Enter correct information: {e}")
else:
    retirement_age = age + 35
    print(f"You will retire at age {retirement_age} years old.")


# try:
#    value = int(input ("Enter a number: "))
#    result = 100 / value
#    print(result)
# except ZeroDivisionError:
#     print("You cannot divide by zero.")
# except ValueError:
#     print("You must enter number in words")
#     print("Enter number in figures")
# finally:
#     print("😂")
