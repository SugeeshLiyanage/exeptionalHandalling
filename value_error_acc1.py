try:
    number = int(input("enter your number"))
    print("number entered by use is:", number)
except ValueError as ex:
    print("exception", ex)