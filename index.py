# Program to swap three numbers

# Taking input from the user
a = input("Enter the first number (a): ")
b = input("Enter the second number (b): ")
c = input("Enter the third number (c): ")

print("\nBefore swapping:")
print("a =", a, "b =", b, "c =", c)

# Swapping numbers (cyclic swap)
temp = a
a = b
b = c
c = temp

print("\nAfter swapping:")
print("a =", a, "b =", b, "c =", c)
