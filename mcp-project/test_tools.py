from tools.filesystem import write_file, read_file
from tools.ai_router import smart_save

print("=" * 50)

print("\n[TEST] write_file")
print(write_file("memoria/notas/test.md", "hola mundo"))

print("\n[TEST] read_file")
print(read_file("memoria/notas/test.md"))

print("\n[TEST] smart_save")
print(smart_save("idea: sistema de inteligencia colectiva"))

print("\nFIN TEST")