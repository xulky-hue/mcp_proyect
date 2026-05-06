#!/usr/bin/env python3

import asyncio
import logging

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

from tools.filesystem import read_file, write_file
from tools.ai_router import smart_save
from tools.search import search_memory


# ─────────────────────────────────────────────
# LOGGING
# ─────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

log = logging.getLogger("mcp-memory-hub")


# ─────────────────────────────────────────────
# SERVER INIT
# ─────────────────────────────────────────────
server = Server("local-python")


# ─────────────────────────────────────────────
# SCHEMAS
# ─────────────────────────────────────────────
READ_SCHEMA = {
    "type": "object",
    "properties": {"path": {"type": "string"}},
    "required": ["path"]
}

WRITE_SCHEMA = {
    "type": "object",
    "properties": {
        "path": {"type": "string"},
        "content": {"type": "string"}
    },
    "required": ["path", "content"]
}

SMART_SAVE_SCHEMA = {
    "type": "object",
    "properties": {"text": {"type": "string"}},
    "required": ["text"]
}

SEARCH_SCHEMA = {
    "type": "object",
    "properties": {"keyword": {"type": "string"}},
    "required": ["keyword"]
}


# ─────────────────────────────────────────────
# LIST TOOLS
# ─────────────────────────────────────────────
@server.list_tools()
async def list_tools():
    return [
        Tool(
            name="read_file",
            description="Lee un archivo markdown del vault",
            inputSchema=READ_SCHEMA
        ),
        Tool(
            name="write_file",
            description="Escribe archivo markdown en el vault",
            inputSchema=WRITE_SCHEMA
        ),
        Tool(
            name="smart_save",
            description="Clasifica y guarda texto automáticamente",
            inputSchema=SMART_SAVE_SCHEMA
        ),
        Tool(
            name="search_memory",
            description="Busca en toda la memoria markdown",
            inputSchema=SEARCH_SCHEMA
        )
    ]


# ─────────────────────────────────────────────
# TOOL DISPATCHER
# ─────────────────────────────────────────────
@server.call_tool()
async def call_tool(name: str, arguments: dict):
    log.info(f"Tool llamada: {name}")

    try:
        if name == "read_file":
            path = arguments.get("path")
            if not path:
                raise ValueError("Falta 'path'")
            result = read_file(path)

        elif name == "write_file":
            path = arguments.get("path")
            content = arguments.get("content")
            if not path or not content:
                raise ValueError("Faltan 'path' o 'content'")
            result = write_file(path, content)

        elif name == "smart_save":
            text = arguments.get("text")
            if not text:
                raise ValueError("Falta 'text'")
            result = smart_save(text)

        elif name == "search_memory":
            keyword = arguments.get("keyword")
            if not keyword:
                raise ValueError("Falta 'keyword'")
            result = search_memory(keyword)

        else:
            raise ValueError(f"Tool no encontrada: {name}")

    except Exception as e:
        log.error(f"Error en {name}: {str(e)}")
        result = f"Error: {str(e)}"

    return [TextContent(type="text", text=str(result))]


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────
async def main():
    log.info("🚀 MCP Memory Hub iniciado")

    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())