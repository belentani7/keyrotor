# token_gate.py — uso: python token_gate.py 16000 file1 file2 ...
import sys
from pathlib import Path
try:
    import tiktoken
    enc=tiktoken.get_encoding('cl100k_base')
    count=lambda s: len(enc.encode(s))
except Exception:
    count=lambda s: len(s)//4   # aproximación
BUDGET=int(sys.argv[1]) if len(sys.argv)>1 else 16000
total=0
for f in sys.argv[2:]:
    n=count(Path(f).read_text(encoding='utf-8',errors='ignore'))
    total+=n; print(f"{n:8d}  {f}")
print(f"TOTAL {total} / {BUDGET}  {'OK' if total<=BUDGET else 'EXCEDE — recorta'}")
sys.exit(0 if total<=BUDGET else 1)
