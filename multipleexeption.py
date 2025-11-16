try:
    numb1, numb2 = eval(input("enter two numbers seperated by a comma"))
    result = numb1 / numb2
    print("result is", result)
except ZeroDivisionError:
    print("division by 0 is ERROR")
except SyntaxError:
    print("comma is mising")
except:
    print("wrong input")
else:
    print("no exceptions")
finally:
    print("this text willl print no matter what")