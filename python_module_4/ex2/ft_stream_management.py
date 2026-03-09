import sys

def ft_stream_management() -> None:
    """Demonstrate stdin, stdout and stderr streams."""
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===")
    try:
        std_output = sys.stdout
        std_error = sys.stderr
        # std_input.read()
        user_id = input("Input Stream active. Enter archivist ID: ")
        sys_msg = input("Input Stream active. Enter status report: ")

        std_output.write(f"\n[STANDARD] Archive status from {user_id}: {sys_msg}")
        std_error.write("\n[ALERT] System diagnostic: Communication channels verified")
        std_output.write("\n[STANDARD] Data transmission complete\n")
        std_output.write("\nThree-channel communication test successful.\n")
    except Exception as e:
        print(e)



if __name__ == "__main__":
    ft_stream_management()