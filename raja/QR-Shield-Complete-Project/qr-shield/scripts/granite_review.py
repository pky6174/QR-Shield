"""Optional local code-review helper using IBM Granite served by Ollama.

This script sends selected source text to the local Ollama endpoint. Review the
files before running it; do not include secrets, personal data, or private keys.
"""
import argparse
import os
from pathlib import Path
import requests

DEFAULT_MODEL = os.environ.get("OLLAMA_MODEL", "granite4:latest")
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434/api/generate")

def review_file(path, model=DEFAULT_MODEL):
    source = Path(path).read_text(encoding="utf-8")
    prompt = (
        "Act as a defensive application security code reviewer. Review the code "
        "for correctness, input validation, privacy, secrets handling, and safe "
        "error handling. Do not invent vulnerabilities. Give findings with "
        "severity, evidence, and a practical fix. If no issue is visible, say so.\\n\\n"
        f"File: {Path(path).name}\\n```\\n{source[:18000]}\\n```"
    )
    response = requests.post(OLLAMA_URL, json={
        "model": model, "prompt": prompt, "stream": False
    }, timeout=180)
    response.raise_for_status()
    return response.json().get("response", "")

def main():
    parser = argparse.ArgumentParser(description="Review a source file with local IBM Granite via Ollama.")
    parser.add_argument("file", help="Path to source file to review")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    args = parser.parse_args()
    try:
        print(review_file(args.file, args.model))
    except requests.RequestException as exc:
        raise SystemExit(f"Could not reach Ollama. Check that it is running and the model is available. Details: {exc}")

if __name__ == "__main__":
    main()
