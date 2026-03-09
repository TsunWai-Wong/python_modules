def ft_vault_security() -> None:
    """"""
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")
    try:
        print("Initiating secure vault access...")
        print("Vault connection established with failsafe protocols\n")
        filename = "classified_data.txt"
        with open(filename) as file:
            print("SECURE EXTRACTION:")
            for line in file:
                print(line, end="")
        with open(filename, "a") as file:
            print("\n\nSECURE PRESERVATION:")
            file.write("\n[CLASSIFIED] New security protocols archived")
        last_line = ""
        with open(filename, "r") as file:
            for line in file:
                last_line = line
        print(last_line)
        print("Vault automatically sealed upon completion\n"
              "\nAll vault operations completed with maximum security.")
    
    except Exception as e:
        print(e)

if __name__ == "__main__":
    ft_vault_security()