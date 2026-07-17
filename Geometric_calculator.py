pi = 22/7

def square_area(side):
    return side * side

def square_perimeter(side):
    return 4* side

def reactangle_area(length,breadth):
    return length*breadth

def rectangle_perimeter(length , breadth):
    return 2 *(length+breadth)

def triangle_area(base,height):
    return 0.5 * base * height

def circle_area(radius):
    return pi * radius ** 2

def circle_circumferences(radius):
    return 2 * pi * radius

def cylinder_suraface_area(radius ,height):
    return 2 * pi * radius *(radius +height)

def cylinder_volume(radius,height):
    return pi * radius **2 * height

def sphere_suraface_area(radius):
    return 4 * pi * radius**2

def sphere_volume(radius):
    return (4/3) * pi *radius**3

while True:
    print("select the opstion:")
    print("1.square")
    print("2.rectangle")
    print("3.triangle")
    print("4.circle")
    print("5.cylinder")
    print("6.sphere")
    print("7.Exit")

    choice=int(input("Enter our choice(1/2/3/4/5/6/7):"))

    if choice ==1:
        side = float(input("Enter the Side:"))
        print("Area of the square:",square_area(side))
        print("perimeter of a square:",square_perimeter(side))

    elif choice ==2:
        length= float(input("Enter the length:"))
        breadth= float(input("Enter the breadth:"))
        print("Area of ractangle:",reactangle_area(length,breadth))
        print("permiter of the ractangle:",rectangle_perimeter(length,breadth))

    elif choice==3:
        base = float(input("enter the base:"))
        height= float(input("Enter the Height:"))
        print("Area of the triangle:",triangle_area(base,height))

    elif choice ==4:
        radius= float("Enter the Radius:")
        print("Area of the circle:",circle_area(radius))
        print("circumferences of the circle:",circle_circumferences(radius))

    elif choice== 5:
        radius=float(input("enter the Radius:"))
        height=float(input("enter the height:"))
        print("surafce area of  cylinder:",cylinder_suraface_area(radius,height))
        print("volume of cylinder:",cylinder_volume(radius,height))

    elif choice==6:
        radius= float("Enter the Radius:")
        print("surface area of the sphere:",sphere_suraface_area(radius))
        print("volume of the sphere:",sphere_volume(radius))

    elif choice==7:
        print("we can exit the game:")

    else:
        print("Invalid Number")

        
        
  