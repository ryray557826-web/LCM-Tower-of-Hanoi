def gcd(x, y):
    # Recursive function to find GCD
    if y == 0:
        return x
    else:
        return gcd(y, x % y)

def lcm(x, y):
    # LCM using GCD
    return (x * y) // gcd(x, y)

def get_positive_integer(prompt):
    while True:
        try:
            num = int(input(prompt))
            if num > 0:
                return num
            else:
                print("Please enter a positive integer greater than zero.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

# Main program
x = get_positive_integer("Enter a value for x: ")
y = get_positive_integer("Enter a value for y: ")

print(f"The LCM of {x} and {y} is = {lcm(x, y)}")
