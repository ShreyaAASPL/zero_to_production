"""Load the app's settings from environment variables and a local .env file."""
import os
from pathlib import Path


def load_dotenv(path: Path = Path(".env")) -> None:
    """Read KEY=VALUE lines from .env into the environment (existing values win)."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip())


def get_settings() -> dict:
    load_dotenv()
    return {
        "app_name": os.environ.get("APP_NAME", "zero-to-prod-app"),
        "environment": os.environ.get("APP_ENV", "dev"),
        "database_url": os.environ.get("DATABASE_URL", ""),
    }


def mask(secret: str) -> str:
    """Show only the first 4 characters of a secret."""
    return secret[:4] + "..." if secret else "(not set)"


if __name__ == "__main__":
    s = get_settings()
    print(f"App: {s['app_name']} | Env: {s['environment']} | DB: {mask(s['database_url'])}")
