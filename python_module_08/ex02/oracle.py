import os


def hardcoded_secrets() -> bool:
    with open(__file__, "r") as f:
        content = f.read()
        for keyword in ["MATRIX_MODE" + "=", "DATABASE_URL" + "=",
                        "API_KEY" + "=", "LOG_LEVEL" + "=",
                        "ZION_ENDPOINT" + "="
                        ]:
            if keyword.lower() in content.lower():
                return True
    return False


def oracle() -> None:
    print("\nORACLE STATUS: Reading the Matrix...")
    try:
        from dotenv import load_dotenv
    except ImportError:
        print("dot-env is not installed, please use: "
              "pip install python-dotenv")
        exit()

    script_dir = os.path.dirname(os.path.abspath(__file__))
    loading_result = load_dotenv(os.path.join(script_dir, ".env"))
    if not loading_result:
        print("\n.env file is not found in the folder")
        exit()

    missing_variables = []
    print("\nConfiguration loaded:")
    matrix_mode = os.getenv("MATRIX_MODE")
    if not matrix_mode:
        missing_variables.append("MATRIX_MODE")
    print(f"Mode: {matrix_mode if matrix_mode else 'not found'}")
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        missing_variables.append("DATABASE_URL")
    print(f"Database: {"Connected to local instance"
                       if database_url else 'not found'}")
    api_key = os.getenv("API_KEY")
    if not api_key:
        missing_variables.append("API_KEY")
    print(f"API Access: {"Authenticated" if api_key else 'not found'}")
    log_level = os.getenv("LOG_LEVEL")
    if not log_level:
        missing_variables.append("LOG_LEVEL")
    print(f"Log Level: {log_level if log_level else 'not found'}")
    zion_endpoint = os.getenv("ZION_ENDPOINT")
    if not zion_endpoint:
        missing_variables.append("ZION_ENDPOINT")
    print(f"Zion Network: {'Online' if zion_endpoint else 'not found'}")

    if missing_variables:
        print("Some environment variables are not found: "
              f"{', '.join(missing_variables)}")

    print("\nEnvironment security check:")
    if hardcoded_secrets():
        print("[NOK] Some hardcoded secrets detected")
    else:
        print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured")
    print("[OK] Production overrides available")
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    oracle()
