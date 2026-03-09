import math
import sys


def parse(num_str: str) -> tuple:
    try:
        print(f"Parsing coordinates: \"{num_str}\"")
        num_array = [int(i) for i in num_str.split(",")]
        if (len(num_array) != 3):
            print("Error: The coordinate must have 3 numeric values.")
            return
        res = tuple(num_array[0], num_array[1], num_array[2])
        print(f"Parsed position: {res}")
        return res
    except ValueError as e:
        print(e)


def distance(pos_1: tuple, pos_2: tuple) -> int:
    try:
        x = (pos_2[0] - pos_1[0]) ** 2
        y = (pos_2[1] - pos_1[1]) ** 2
        z = (pos_2[2] - pos_1[2]) ** 2
        res = math.sqrt(x + y + z)
        print(f"Distance between {pos_1} and {pos_2}: "
              f"{res}")
        return res

    except ValueError as e:
        print(e)


def ft_coordinate_system():
    print("=== Game Coordinate System ===")
    num_arg =  len(sys.argv)

    if num_arg == 1:
        print("Error: No values provided. Please add X, Y and Z values.")
    
    if num_arg != 2 and num_arg != 4:
        print("Error: Please only include X, Y and Z values.")



    print("Unpacking demonstration:")
    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinates: X={x}, Y={y}, Z={z}")



if __name__ == "__init__":
    ft_coordinate_system()