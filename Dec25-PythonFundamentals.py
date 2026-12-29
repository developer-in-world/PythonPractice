print("start")

try:
    number = 10/0
    print("mid")
except ZeroDivisionError:
    print("cannot divide the number by Zero")

print("end")