# Define a function to find a cube
# and define another function which let execute the cube function if the number is divisible by 3
def cube(base):
    return base**3

def cubechecker(base):
    if base%3 == 0:
        print(cube(base))
base = int(input("Enter the base of your cube exponent."))
cubechecker(base)