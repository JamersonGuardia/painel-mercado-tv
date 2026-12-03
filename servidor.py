"""Painel de mercado para a TV do setor.

Serve o index.html (painel) e a rota /noticias (Google Notícias em português,
guardado por 20 minutos). Só lê da internet, não grava nada.

    python servidor.py           -> só neste PC:  http://localhost:8770
    python servidor.py --rede    -> outros aparelhos da rede (a TV) abrem http://<nome-deste-PC>:8770
"""
import json
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PORTA = 8770
PASTA = Path(__file__).resolve().parent
CACHE_SEG = 20 * 60

BUSCAS = [
    'lubrificantes OR "óleo lubrificante" OR "óleo básico" OR "rerrefino" when:14d',
    '"petróleo" (Brent OR Petrobras OR OPEP) when:3d',
    '"base oil" OR "óleo básico grupo" OR polialfaolefina OR "óleo naftênico" OR "lubrificante sintético" when:30d',
    '"lubrificante industrial" OR "lubrificantes industriais" OR "lubrificante automotivo" OR "troca de óleo" when:30d',
]

_cache = {"quando": 0.0, "itens": []}

# só entra notícia cujo título fala do nosso mercado
PALAVRAS = ("petróleo", "petroleo", "óleo", "oleo", "lubrific", "base oil", "sintétic", "naftênic", "troca de óleo", "petrobras",
            "brent", "opep", "opec", "rerrefin", "refinar", " anp", "gás natural")


def _busca(q):
    url = ("https://news.google.com/rss/search?q=" + urllib.parse.quote(q)
           + "&hl=pt-BR&gl=BR&ceid=BR:pt-419")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    xml = urllib.request.urlopen(req, timeout=15).read()
    itens = []
    for i in ET.fromstring(xml).iter("item"):
        titulo = (i.findtext("title") or "").strip()
        fonte = (i.findtext("source") or "").strip()
        if fonte and titulo.endswith(" - " + fonte):
            titulo = titulo[: -len(fonte) - 3]
        try:
            ts = parsedate_to_datetime(i.findtext("pubDate")).timestamp()
        except Exception:
            ts = 0
        itens.append({"titulo": titulo, "fonte": fonte, "ts": ts})
    return itens


def noticias():
    if time.time() - _cache["quando"] < CACHE_SEG and _cache["itens"]:
        return _cache["itens"]
    todas, vistos = [], set()
    for q in BUSCAS:
        try:
            for n in _busca(q):
                chave = n["titulo"].lower()
                if chave not in vistos and any(p in chave for p in PALAVRAS):
                    vistos.add(chave)
                    todas.append(n)
        except Exception as e:
            print("Notícias: não deu para buscar:", e)
    todas.sort(key=lambda n: n["ts"], reverse=True)
    if todas:
        _cache.update(quando=time.time(), itens=todas[:25])
    return _cache["itens"]


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/noticias"):
            corpo = json.dumps(noticias(), ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(corpo)
            return
        partes = urllib.parse.urlsplit(self.path)
        if partes.path in ("/", ""):
            self.path = "/index.html" + ("?" + partes.query if partes.query else "")
        elif not partes.path.endswith((".html", ".js", ".png", ".json")) or partes.path.endswith("servidor.py"):
            self.send_error(404)
            return
        super().do_GET()

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    host = "0.0.0.0" if "--rede" in sys.argv else "127.0.0.1"
    srv = ThreadingHTTPServer((host, PORTA), partial(Handler, directory=str(PASTA)))
    print(f"Painel no ar: http://localhost:{PORTA}" + ("  (aberto para a rede)" if host == "0.0.0.0" else ""))
    srv.serve_forever()
