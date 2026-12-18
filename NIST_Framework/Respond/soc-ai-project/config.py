import os
from pathlib import Path
from dotenv import load_dotenv

# Path to the root directory of soc-ai-project
BASE_DIR = Path(__file__).resolve().parent

# Load variables from .env if present
load_dotenv(BASE_DIR / ".env")

class Config:
    """Central configuration manager for SOC AI Project (Wazuh & Elasticsearch)."""

    # SIEM Selection
    SIEM_TYPE: str = os.getenv("SIEM_TYPE", "wazuh").lower()

    # Wazuh / OpenSearch Settings
    WAZUH_HOST: str = os.getenv("WAZUH_HOST", "https://127.0.0.1:9200")
    WAZUH_USER: str = os.getenv("WAZUH_USER", "admin")
    WAZUH_PASS: str = os.getenv("WAZUH_PASS", "YOUR_WAZUH_PASSWORD")
    WAZUH_INDEX: str = os.getenv("WAZUH_INDEX", "wazuh-alerts-*")

    # Elasticsearch Fallback Settings
    ES_HOST: str = os.getenv("ES_HOST", "http://127.0.0.1:9200")
    ES_USER: str = os.getenv("ES_USER", "elastic")
    ES_PASS: str = os.getenv("ES_PASS", "YOUR_ES_PASSWORD")
    ES_INDEX: str = os.getenv("ES_INDEX", "security-logs")

    # SSL / Verification Flags (Wazuh uses self-signed HTTPS certs by default in labs)
    VERIFY_CERTS: bool = os.getenv("VERIFY_CERTS", "False").lower() in ("true", "1", "t")

    # Ollama Local LLM Settings
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "gemma:2b")
    LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")

    # Paths & Logging
    LOG_DIR: Path = BASE_DIR / os.getenv("INCIDENT_DIR", "logs")
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

    @property
    def active_host(self) -> str:
        """Returns the host URL based on the active SIEM type."""
        return self.WAZUH_HOST if self.SIEM_TYPE == "wazuh" else self.ES_HOST

    @property
    def active_auth(self) -> tuple[str, str]:
        """Returns basic authentication credentials based on the active SIEM type."""
        if self.SIEM_TYPE == "wazuh":
            return (self.WAZUH_USER, self.WAZUH_PASS)
        return (self.ES_USER, self.ES_PASS)

    @property
    def active_index(self) -> str:
        """Returns the log search index based on the active SIEM type."""
        return self.WAZUH_INDEX if self.SIEM_TYPE == "wazuh" else self.ES_INDEX

    def ensure_directories(self):
        """Creates runtime directories if they do not exist."""
        self.LOG_DIR.mkdir(parents=True, exist_ok=True)


# Instantiate single configuration object for direct import
config = Config()
config.ensure_directories()
