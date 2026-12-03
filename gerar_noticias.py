"""Gera noticias.json e manchetes.json (usados pelo painel publicado). Roda de hora em hora no GitHub Actions."""
import json
import os
import subprocess
from pathlib import Path

from servidor import manchetes, noticias

for nome, busca in (("noticias.json", noticias), ("manchetes.json", manchetes)):
    itens = busca()
    if itens:
        Path(__file__).with_name(nome).write_text(json.dumps(itens, ensure_ascii=False, indent=1), encoding="utf-8")
        print(nome, len(itens), "itens")
    else:
        print(nome, "vazio; arquivo mantido como estava")

# No GitHub Actions o workflow só faz "git add noticias.json"; o manchetes.json entra no mesmo commit por aqui
# (mudar o workflow exige outra permissão no GitHub).
if os.environ.get("GITHUB_ACTIONS") and Path(__file__).with_name("manchetes.json").exists():
    subprocess.run(["git", "add", "manchetes.json"], cwd=Path(__file__).parent, check=False)
