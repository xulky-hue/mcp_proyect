import os
from pathlib import Path


# Directorio raíz de memoria dentro del vault de Obsidian
from tools.filesystem import VAULT_PATH

BASE_MEMORY_DIR = VAULT_PATH / "memoria"

def safe_memory_root() -> Path:
    """
    Garantiza que exista el directorio base.
    """
    BASE_MEMORY_DIR.mkdir(parents=True, exist_ok=True)
    return BASE_MEMORY_DIR


def is_markdown_file(file_path: Path) -> bool:
    """
    Solo indexa archivos .md para compatibilidad total con Obsidian.
    """
    return file_path.is_file() and file_path.suffix.lower() == ".md"


def clean_preview(content: str, length: int = 160) -> str:
    """
    Genera preview legible para resultados.
    """
    return content.replace("\n", " ").replace("\r", " ")[:length].strip()


def search_memory(keyword: str, max_results: int = 10) -> str:
    """
    Busca palabras clave en toda la memoria markdown de Obsidian.
    
    Reglas:
    - Solo busca en /memoria
    - Solo indexa .md
    - Case insensitive
    - Devuelve previews útiles
    """
    if not keyword or not keyword.strip():
        return "Keyword vacía"

    keyword_lower = keyword.lower()
    results = []

    base_dir = safe_memory_root()

    for root, _, files in os.walk(base_dir):
        for file in files:
            file_path = Path(root) / file

            # Solo markdown
            if not is_markdown_file(file_path):
                continue

            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()

                if keyword_lower in content.lower():
                    preview = clean_preview(content)

                    # Ruta relativa más limpia para Obsidian
                    relative_path = file_path.relative_to(base_dir.parent)

                    results.append(
                        f"{relative_path} → {preview}"
                    )

            except Exception:
                continue

    if not results:
        return f"No se encontraron resultados para: {keyword}"

    header = f"Resultados para '{keyword}' ({min(len(results), max_results)} de {len(results)}):\n"

    return header + "\n".join(results[:max_results])