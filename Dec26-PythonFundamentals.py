try:
    number = int("100tt")
except ValueError:
    print("Invalid input")
else:
    print("Conversion successfull :", number)
finally:
    print("End of the program")