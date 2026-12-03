"""Painel de mercado para a TV do setor.

Serve o index.html (painel) e a rota /noticias (Google Notícias em português,
guardado por 20 minutos). Só lê da internet, não grava nada.

    python servidor.py           -> só neste PC:  http://localhost:8770
    python servidor.py --rede    -> outros aparelhos da rede (a TV) abrem http://<nome-deste-PC>:8770
"""
import json
import sys
import time
import urllib.error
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


LOCAL = "hl=pt-BR&gl=BR&ceid=BR:pt-419"
# manchetes gerais da faixa do rodapé (seções do Google Notícias)
SECOES = [("Brasil", "NATION"), ("Mundo", "WORLD")]
_cache_m = {"quando": 0.0, "itens": []}


def _busca(q=None, url=None):
    url = url or ("https://news.google.com/rss/search?q=" + urllib.parse.quote(q) + "&" + LOCAL)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    for tentativa in range(3):   # o Google Notícias às vezes responde 429 (muitos pedidos): espera e tenta de novo
        try:
            xml = urllib.request.urlopen(req, timeout=15).read()
            break
        except urllib.error.HTTPError as e:
            if e.code != 429 or tentativa == 2:
                raise
            time.sleep(15 * (tentativa + 1))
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


_cache_o = {"quando": 0.0, "itens": []}
# só o que mexe com o petróleo (fora curiosidades da Ilha de Ormuz)
ORMUZ_SIM = ("petról", "petroleiro", "navio", "estreito", "bloque", "brent", "ataque", "combate", "drone", "marinha",
             "militar", "tráfego", "transporte", "golfo", "opep", "gás")
ORMUZ_NAO = ("praia", "ilha de ormuz", "vermelh", "turis")


def _ormuz_relevante(t):
    return ("ormuz" in t or "hormuz" in t) and any(p in t for p in ORMUZ_SIM) and not any(p in t for p in ORMUZ_NAO)


def ormuz():
    """Notícias do Estreito de Ormuz (rota do petróleo do Golfo)."""
    if time.time() - _cache_o["quando"] < CACHE_SEG and _cache_o["itens"]:
        return _cache_o["itens"]
    todas, vistos = [], set()
    for q in ('"Estreito de Ormuz" OR Ormuz when:7d', 'Hormuz (petróleo OR navios OR Irã) when:7d'):
        time.sleep(2)
        try:
            for n in _busca(q):
                chave = n["titulo"].lower()
                if chave not in vistos and _ormuz_relevante(chave):
                    vistos.add(chave)
                    todas.append(n)
        except Exception as e:
            print("Ormuz: não deu para buscar:", e)
    todas.sort(key=lambda n: n["ts"], reverse=True)
    if todas:
        _cache_o.update(quando=time.time(), itens=todas[:15])
    return _cache_o["itens"]


def manchetes():
    """Principais manchetes do Brasil e do mundo, intercaladas (8 de cada)."""
    if time.time() - _cache_m["quando"] < CACHE_SEG and _cache_m["itens"]:
        return _cache_m["itens"]
    listas = []
    for rotulo, topico in SECOES:
        time.sleep(3)
        try:
            itens = _busca(url=f"https://news.google.com/rss/headlines/section/topic/{topico}?{LOCAL}")[:8]
            listas.append([dict(n, secao=rotulo) for n in itens])
        except Exception as e:
            print("Manchetes: não deu para buscar", rotulo, e)
    todas = [n for par in zip(*listas) for n in par] if len(listas) == 2 else sum(listas, [])
    if todas:
        _cache_m.update(quando=time.time(), itens=todas)
    return _cache_m["itens"]


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        rotas = {"/noticias": noticias, "/manchetes": manchetes, "/ormuz": ormuz}
        rota = urllib.parse.urlsplit(self.path).path
        if rota in rotas:
            dados = rotas[rota]()
            corpo = json.dumps(dados, ensure_ascii=False).encode("utf-8")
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
