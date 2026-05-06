import os
from pathlib import Path

# Ruta raíz del vault
VAULT_PATH = Path("vault").resolve()


def safe_obsidian_path(relative_path: str) -> Path:
    """
    Garantiza que todo archivo quede dentro del vault
    y siempre termine en .md
    """
    if not relative_path.endswith(".md"):
        relative_path += ".md"

    full_path = (VAULT_PATH / relative_path).resolve()

    if not str(full_path).startswith(str(VAULT_PATH)):
        raise ValueError("Ruta fuera del vault permitido")

    return full_path


def write_file(path: str, content: str):
    """
    Escribe archivo markdown en el vault
    """
    try:
        file_path = safe_obsidian_path(path)
        file_path.parent.mkdir(parents=True, exist_ok=True)

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)

        return f"Archivo markdown guardado en Obsidian: {file_path}"

    except Exception as e:
        return f"Error escribiendo archivo: {str(e)}"


def read_file(path: str):
    """
    Lee archivo markdown del vault
    """
    try:
        file_path = safe_obsidian_path(path)

        if not file_path.exists():
            return "Archivo no encontrado"

        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    except Exception as e:
        return f"Error leyendo archivo: {str(e)}"