def ft_archive_creation():
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    try:
        filename = "new_discovery.txt"
        with open(filename, "w") as file:
            print(f"Initializing new storage unit: {filename}")
            print("Storage unit created successfully...\n")
            print("Inscribing preservation data...")
            lines = [
                "New quantum algorithm discovered",
                "Efficiency increased by 347%",
                "Achived by Data Archivist trainee"
            ]
            i = 1
            for l in lines:
                file.write(f"{l}\n")
                print(f"[ENTRY 00{i}] {l}")
                i += 1
            print("\nData inscription complete. Storage unit sealed.")
            print(f"Archive '{filename}' ready for long-term preservation.")
    except Exception:
        print("Error: There was an unexpected anomaly.")

if __name__ == "__main__":
    ft_archive_creation()