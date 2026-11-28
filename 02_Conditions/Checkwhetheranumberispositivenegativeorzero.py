num = input("Enter a number: ")
if int(num) > 0:
    print(num, "is a positive number.")
elif int(num) < 0:
    print(num, "is a negative number.")
else:
    print(num, "is zero.")