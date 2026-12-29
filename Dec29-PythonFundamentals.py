# def calculate():
#     try:
#         return 10/0
#     except ValueError:
#         print("Invalid Value")
#     finally:
#         print("Finally executed")


# try:
#     result = calculate()
#     print(result)
# except ZeroDivisionError:
#     print("Zero division error caught outside")

# print("Program End")

# def withdraw(balance: int, amount: int) -> int:
#     if amount < 0:
#         raise ValueError("The amount is negative") # self defined exception for our solution
#     if amount > balance:
#         raise ValueError("The amount is insufficient in your account")
#     return amount - balance

# try:
#     result = withdraw(1000, -1500)
#     print(result)
# except ValueError as error:
#     print(f"Error : {error}") # this creates exception on our own

def process_data():
    try:
        number = int("hello")
    except ValueError as error:
        print("Data is invalided not an integer")
        raise
    finally:
        print("Finally block is printed")

try:
    process_data()
except ValueError:
    print("Outside exception is printed")
print("Whole program ended")