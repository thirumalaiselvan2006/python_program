x = 50  # Global variable

def show():
    x = 10  # Local variable
    print("Inside function, x =", x)

show()
print("Outside function, x =", x)
