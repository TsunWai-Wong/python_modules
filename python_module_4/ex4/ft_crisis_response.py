

def read_file(filename: str) -> None:
    """"""
    try:
        with open(filename) as file:
            print(f"ROUTINE ACCESS: Attempting access to '{filename}'...")
            print(f"SUCCESS: Archive recovered - ``{file.read()}''")
            print("STATUS: Normal operations resumed\n")
        print("All crisis scenarios handled successfully. Archives secure.")

    except FileNotFoundError:
        print(f"CRISIS ALERT: Attempting access to '{filename}'...")
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable\n")

    except PermissionError:
        print(f"CRISIS ALERT: Attempting access to '{filename}'...")
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintained\n")
    except Exception as e:
        print(e)


def ft_crisis_response():
    """"""
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===")
    filenames = ["lost_archive.txt",
                 "classified_data.txt",
                 "standard_archive.txt"
                 ]
    for f in filenames:
        read_file(f)
   
    

if __name__ == "__main__":
    ft_crisis_response()