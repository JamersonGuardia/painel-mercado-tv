"""Gera o noticias.json (usado pelo painel publicado). Roda de hora em hora no GitHub Actions."""
import json
from pathlib import Path

from servidor import noticias

itens = noticias()
if itens:
    Path(__file__).with_name("noticias.json").write_text(json.dumps(itens, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(itens), "notícias")
else:
    print("Nenhuma notícia; noticias.json mantido como estava")
