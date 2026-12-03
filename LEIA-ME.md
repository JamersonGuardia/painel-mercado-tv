# Painel de mercado na TV do setor

**Publicado em:** https://jamersonguardia.github.io/painel-mercado-tv/ (GitHub Pages, repositório público
JamersonGuardia/painel-mercado-tv). Na TV, basta abrir esse endereço no navegador; não precisa de PC.
As notícias são geradas de hora em hora pelo GitHub Actions (`gerar_noticias.py` → `noticias.json`).
Para mudar o painel: editar aqui em `repos/painel-mercado-tv`, `git commit` e `git push`; o Pages atualiza em 1 a 2 minutos.

Três telas que trocam sozinhas a cada 45 s: **Petróleo e derivados**, **Câmbio e economia** e **Empresas do setor**.
Cotações do TradingView (alguns minutos de atraso) e notícias em português do Google Notícias.

## Instalar no PC ligado à TV

1. Copie esta pasta inteira para o PC da TV (por exemplo `C:\PainelTV`).
2. Instale o Python (python.org, marcar "Add python.exe to PATH"). Sem Python o painel abre do mesmo jeito, mas as notícias vêm do TradingView, que estão desatualizadas.
3. Dois cliques em **Abrir painel.bat**: abre em tela cheia. Para sair: **Alt+F4**.
4. Dois cliques em **Abrir ao ligar o PC.bat**: daí em diante o painel abre sozinho quando o PC liga.
5. No Windows desse PC: Configurações › Sistema › Energia › **Tela e suspensão = Nunca**, senão a TV apaga.

O painel se recarrega sozinho a cada 4 horas e as notícias a cada 20 minutos. Só funciona do próprio PC (`localhost`), nada fica aberto para a rede.

## Ajustes

- Tempo por tela: no fim do endereço, `?tempo=60` (segundos).
- Parar numa tela só: `?pagina=2`.
- Símbolos e empresas: no `index.html` (lista `EMPRESAS` e os `data-simbolo`).
- Assuntos das notícias: `BUSCAS` e `PALAVRAS` no `servidor.py`.

Os futuros da NYMEX (diesel, gasolina, gás) são bloqueados fora do site do TradingView; por isso o painel usa as cotações `CAPITALCOM:*`.
Preço oficial de óleo básico (ICIS/Argus) é por assinatura e não entra.

## Tela "Mercado brasileiro" (ANP)

Ranking de quem vende lubrificante acabado, total do mercado e vendas por mês, copiados do
Painel Dinâmico do Mercado Brasileiro de Lubrificantes da ANP (dados do SIMP, sai mais ou menos um mês depois).
Os números ficam em `dados-anp.js`. Para atualizar: no painel da ANP › Mercado, filtrar o ano e tirar
todos os "Óleos básicos" do filtro de Produto; clicar com o botão direito no gráfico Market Share ›
"Mostrar como uma tabela" e copiar os volumes. Ou pedir ao Claude: "atualiza os dados da ANP do painel da TV".
Link: https://www.gov.br/anp/pt-br/assuntos/distribuicao-e-revenda/lubrificantes/dados-de-mercado
