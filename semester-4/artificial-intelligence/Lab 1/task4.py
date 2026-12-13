# Algorithm to find the volume of a cylinder (Hint: 𝑉 =𝜋𝑟2ℎ). 
def cylinder_volume(radius, height):
    return 3.142 * radius * radius * height
radius = float(input("Enter the radius of the cylinder: "))
height = float(input("Enter the height of the cylinder: "))
result = cylinder_volume(radius, height)
print("The volume of the cylinder is", result)