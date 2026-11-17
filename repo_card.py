#!/usr/bin/env python3
# repo_card.py — INDEX.md compacto (árbol depth 3 + firmas). Offline, stdlib.
import subprocess, re
from pathlib import Path

IGNORE_DIRS = {'.git','node_modules','dist','build','.next','out','coverage',
    '__pycache__','.venv','venv','.cache','vendor','.turbo','target',
    '.pytest_cache','.mypy_cache','.idea','.vscode','.vercel'}
IGNORE_FILES = {'package-lock.json','pnpm-lock.yaml','yarn.lock','poetry.lock',
    'Cargo.lock','composer.lock','uv.lock'}
BIN_EXT = {'.png','.jpg','.jpeg','.gif','.svg','.ico','.woff','.woff2','.ttf',
    '.mp3','.mp4','.wav','.pdf','.zip','.gz','.map','.pyc','.so','.dll','.exe',
    '.bin','.lock','.min.js','.min.css','.webp','.avif'}
SIG = {
 '.py':  r'^(?:async\s+)?def\s+\w+|^class\s+\w+',
 '.js':  r'^export\s+(?:default\s+)?(?:function|class|const)\s+\w+|^function\s+\w+',
 '.ts':  r'^export\s+(?:default\s+)?(?:function|class|const|interface|type|enum)\s+\w+',
 '.tsx': r'^export\s+(?:default\s+)?(?:function|class|const)\s+\w+',
}

def tracked():
    out = subprocess.run(['git','ls-files'],capture_output=True,text=True).stdout
    files=[]
    for f in out.splitlines():
        p=Path(f)
        if any(d in IGNORE_DIRS for d in p.parts): continue
        if p.name in IGNORE_FILES: continue
        if p.suffix in BIN_EXT: continue
        files.append(f)
    return files

def tree(files, max_depth=3):
    lines=[]; seen=set()
    for f in sorted(files):
        parts=Path(f).parts
        if len(parts)>max_depth:
            key='/'.join(parts[:max_depth])+'/…'
            if key not in seen:
                seen.add(key); lines.append('  '*(max_depth-1)+key)
            continue
        lines.append('  '*(len(parts)-1)+parts[-1])
    return '\n'.join(lines[:200])

def signatures(files, cap=40):
    out=[]
    for f in files:
        ext=Path(f).suffix
        if ext not in SIG: continue
        try: text=Path(f).read_text(encoding='utf-8',errors='ignore')
        except OSError: continue
        hits=re.findall(SIG[ext],text,re.M)[:cap]
        if hits:
            out.append(f"### {f}\n"+'\n'.join(h.strip() for h in hits))
    return '\n'.join(out)

files=tracked()
card=f"# REPO CARD\n\n## Tree (depth 3)\n```\n{tree(files)}\n```\n\n## Signatures\n{signatures(files)}\n"
Path('INDEX.md').write_text(card,encoding='utf-8')
print(f"INDEX.md  files={len(files)}  ~{len(card)//4} tokens")
