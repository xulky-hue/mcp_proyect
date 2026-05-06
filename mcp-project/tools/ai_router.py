import re
import time
import uuid
from tools.filesystem import write_file


# ─────────────────────────────────────────────
# CONFIGURACIÓN DE CATEGORÍAS
# ─────────────────────────────────────────────

CATEGORY_MAP = {
    "memoria/legal": [
        "expediente", "demanda", "auditoria", "auditoría",
        "contrato", "factura", "municipio", "legal", "obra"
    ],
    "memoria/escritura": [
        "ensayo", "narrativa", "cuento", "texto",
        "poema", "escritura", "capitulo", "capítulo",
        "novela", "manuscrito"
    ],
    "memoria/ideas": [
        "idea", "ideas", "startup", "negocio",
        "empresa", "modelo", "vision", "visión", "producto"
    ],
    "memoria/proyectos": [
        "proyecto", "tarea", "deadline", "entrega",
        "roadmap", "plan", "objetivo", "implementacion", "implementación"
    ],
    "memoria/notas": [
        "aprendi", "aprendí", "nota", "notas",
        "resumen", "estudio", "aprendizaje", "concepto"
    ]
}


# ─────────────────────────────────────────────
# UTILIDADES
# ─────────────────────────────────────────────

def keyword_match(text: str, keywords: list[str]) -> int:
    """
    Cuenta cuántas keywords aparecen en el texto
    """
    return sum(1 for word in keywords if re.search(rf"\b{re.escape(word)}\b", text))


# ─────────────────────────────────────────────
# CLASIFICACIÓN
# ─────────────────────────────────────────────

def classify_advanced(text: str) -> str:
    """
    Devuelve SIEMPRE una ruta válida tipo:
    memoria/ideas
    """
    text_lower = text.lower()
    scores = {}

    for category, keywords in CATEGORY_MAP.items():
        scores[category] = keyword_match(text_lower, keywords)

    best_category = max(scores, key=scores.get)

    # fallback limpio
    if scores[best_category] == 0:
        return "memoria/notas"

    return best_category


# ─────────────────────────────────────────────
# SMART SAVE
# ─────────────────────────────────────────────

def smart_save(text: str) -> str:
    """
    Clasifica + genera archivo + guarda en vault
    """
    category = classify_advanced(text)

    filename = f"{int(time.time())}_{uuid.uuid4().hex[:8]}.md"

    relative_path = f"{category}/{filename}"

    # 🔹 Título inteligente
    title = text.strip().split("\n")[0][:60]

    # 🔹 Evitar duplicación del título en el cuerpo
    body = text.strip()
    if body.lower().startswith(title.lower()):
        body = body[len(title):].strip()

    content = f"""# {title}

{body}

---

tags: [{category}, MCP]
source: MCP Hub
created: {time.ctime()}
"""

    return write_file(relative_path, content)