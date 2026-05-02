# Practical No. 7 - Exception Handling

# ============================================
# 1. ArithmeticError (ZeroDivisionError)
# ============================================
print("--- 1. ArithmeticError ---")
try:
    num = int(input("Enter any number: "))
    result = 100 / num
    print("Result:", result)
except ZeroDivisionError:
    print("Error: Cannot divide by zero! (ArithmeticError)")
finally:
    print("ArithmeticError block finished.\n")


# ============================================
# 2. NullPointerError equivalent (AttributeError)
# ============================================
print("--- 2. NullPointerError (AttributeError) ---")
try:
    obj = None
    print(obj.upper())  # Calling a method on None will raise an error
except AttributeError:
    print("Error: Object is None, it has no value! (NullPointerError equivalent)")
finally:
    print("AttributeError block finished.\n")


# ============================================
# 3. NumberFormatError equivalent (ValueError)
# ============================================
print("--- 3. NumberFormatError (ValueError) ---")
try:
    user_input = input("Enter a number (valid or invalid): ")
    number = int(user_input)  # If "abc" is entered, an error will occur
    print("Your number is:", number)
except ValueError:
    print("Error: Invalid number format! (NumberFormatError equivalent)")
finally:
    print("ValueError block finished.\n")


# ============================================
# 4. ArrayIndexOutOfBoundsError equivalent (IndexError)
# ============================================
print("--- 4. ArrayIndexOutOfBoundsError (IndexError) ---")
try:
    my_list = [10, 20, 30]
    index = int(input("Enter a list index (0, 1, or 2): "))
    print("Value:", my_list[index])  # If 5 is entered, an error will occur
except IndexError:
    print("Error: This index does not exist in the list! (ArrayIndexOutOfBoundsError equivalent)")
finally:
    print("IndexError block finished.\n")


print("Program completed successfully!")