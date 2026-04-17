import geometry_utils

shape_functions = {
    "circle_area": geometry_utils.circle_area,
    "circle_perimeter": geometry_utils.circle_perimeter,
    "rectangle_area": geometry_utils.rectangle_area,
    "rectangle_perimeter": geometry_utils.rectangle_perimeter,
    "triangle_area": geometry_utils.triangle_area,
}

print("Available shapes: circle, rectangle, triangle")
print("Available calculations: _area, _perimeter (e.g., circle_area)")

operation = input("Enter the operation you want to perform: ").strip()

if operation not in shape_functions:
    print("Input Error: Invalid operation.")
else:
    try:
        if "circle" in operation:
            radius = float(input("Enter radius: "))
            result = shape_functions[operation](radius)
        elif "rectangle" in operation:
            width = float(input("Enter width: "))
            height = float(input("Enter height: "))
            result = shape_functions[operation](width, height)
        elif "triangle" in operation:
            base = float(input("Enter base: "))
            height = float(input("Enter height: "))
            result = shape_functions[operation](base, height)

        print(f"\nResult: {result}")
    except ValueError as e:
        print(f"Input Error: {e}")