import sys

# split is not allowed

def ft_command_quest() -> None:
    print("=== Command Quest ===")
    program_name = sys.argv[0].split("/")[-1].split("\\")[-1]
    num_args = len(sys.argv)
    if num_args == 1:
        print("No arguments provided!")
    
    print(f"Program name: {program_name}")
    if num_args > 1:
        print(f"Arguments received: {num_args - 1}")
        i = 1
        while i < num_args:
            print(f"Argument {i}: {sys.argv[i]}")
            i += 1

    print(f"Total arguments: {num_args}")


if __name__ == "__init__":
    ft_command_quest()