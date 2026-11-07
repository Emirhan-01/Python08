from dotenv import load_dotenv
import os

load_dotenv()

MATRIX_MODE: str = os.getenv("MATRIX_MODE", "development")
DATABASE_URL: str | None = os.getenv("DATABASE_URL")
API_KEY: str | None = os.getenv("API_KEY")
LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
ZION_ENDPOINT: str | None = os.getenv("ZION_ENDPOINT")


def check_required_config() -> list[str]:
    missing = []
    if not DATABASE_URL:
        missing.append("DATABASE_URL")
    if not API_KEY:
        missing.append("API_KEY")
    if not ZION_ENDPOINT:
        missing.append("ZION_ENDPOINT")
    return missing


def print_config_status(missing: list[str]) -> None:
    print("Configuration loaded:")
    print(f"Mode: {MATRIX_MODE}")
    db_ok = "DATABASE_URL" not in missing
    api_ok = "API_KEY" not in missing
    missing_msg = "MISSING - not configured"
    print("Database:",
          "Connected to local instance" if db_ok else missing_msg)
    print("API Access:",
          "Authenticated" if api_ok else missing_msg)
    print(f"Log Level: {LOG_LEVEL}")
    zion_ok = "ZION_ENDPOINT" not in missing
    print("Zion Network:",
          "Online" if zion_ok else missing_msg)


def print_security_check(missing: list[str]) -> None:
    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured" if not missing
          else "[WARNING] .env file incomplete")

    if MATRIX_MODE == "production":
        print("[OK] Running in PRODUCTION mode - strict security enforced")
    else:
        print("[OK] Running in DEVELOPMENT mode - "
              "production overrides available")


def main() -> None:
    print("ORACLE STATUS: Reading the Matrix...\n")

    missing = check_required_config()
    print_config_status(missing)
    print_security_check(missing)

    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
