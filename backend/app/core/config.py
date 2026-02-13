"""
Application configuration.
Extractor mode: openai (default), ollama, or regex.
"""
import os

# Extraction mode: "openai" | "ollama" | "regex"
# - openai: Uses OpenAI API (requires OPENAI_API_KEY)
# - ollama: Uses local Ollama (run: ollama run llama3)
# - regex: Pattern-based extraction (no API needed, works offline)
EXTRACTOR_MODE = os.getenv("EXTRACTOR_MODE", "regex").lower()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")  # Cost-effective, fast

# Ollama runs locally at this URL
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")
