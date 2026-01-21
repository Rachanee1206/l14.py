#multiple exceptional
try:
    n1= int(input("Enter the first number: "))
    n2= int(input("Enter the second number: "))
    result = n1/n2
    print("Result is ", result)
    print("Result2 is ", result2)

except ZeroDivisionError:
    print("0 division error10" \
    "0")

except ValueError:
    print("Invalid input")

except NameError:
    print("Variable result2 is not defined")

except:
    print("Exception occured")

finally:
    print("This is written by Ms. Rachanee")

