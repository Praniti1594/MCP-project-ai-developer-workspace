import os
from pathlib import Path

from dotenv import load_dotenv


load_dotenv()


BASE_DIR = Path(__file__).parent


WORKSPACE_DIR = Path(
    os.getenv(
        "WORKSPACE_DIR",
        BASE_DIR / "sample_workspace"
    )
).resolve()

GROQ_API_KEY = os.getenv(
    "GROQ_API_KEY"
)

GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
)