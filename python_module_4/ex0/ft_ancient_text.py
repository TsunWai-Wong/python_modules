def ft_ancient_text() -> None:
    """Open, read and close a file"""
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
    try:
        filename = "ancient_fragment.txt"
        with open(filename) as file:
            print(f"Accessing Storage Vault: {filename}")
            print("Connection established...\n")
            print("RECOVERED DATA:")
            i = 1
            for line in file:
                print(f"[FRAGMENT 00{i}] {line}", end="")
                i += 1
            file.close()
    except FileNotFoundError:
        print("Error: That file was not found.")
    except Exception as e:
        print(e)

if __name__ == "__main__":
    ft_ancient_text()