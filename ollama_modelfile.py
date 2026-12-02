"""Render an Ollama Modelfile."""
from __future__ import annotations

def render(base: str, system: str, temperature: float) -> str:
    if not base.strip() or not system.strip():
        raise ValueError("base model and system prompt required")
    if not 0 <= temperature <= 1:
        raise ValueError("temperature must be from 0 to 1")
    if "\n" in system:
        raise ValueError("system prompt must be one line")
    return f'FROM {base.strip()}\nSYSTEM """{system.strip()}"""\nPARAMETER temperature {temperature}\n'

def main() -> None:
    print(render("llama3.2", "Be brief.", 0.2))

if __name__ == "__main__":
    main()
