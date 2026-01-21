#value error

try:
    n=int(input("Enter a number:"))
    print(n)

except ValueError as e:
    print("Exception is ",e)