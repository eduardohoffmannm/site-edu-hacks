# -*- coding: utf-8 -*-
"""Peças compartilhadas das páginas do site Edu Hacks."""

DOMINIO = "https://edupacotes.com.br"   # <<< domínio principal (canonical)
# Link de atendimento por jogo. Todo botão de uma página de um jogo usa o link
# desse jogo; páginas que não são de um jogo só (hub, início) usam o padrão.
WPP_JOGOS = {
    "township":     "https://eduhacks.s.gy/RtPGKl",
    "homescapes":   "https://eduhacks.s.gy/f3UKUn",
    "gardenscapes": "https://eduhacks.s.gy/evzJ7t",
    "royal-match":  "https://eduhacks.s.gy/5xDViB",
}
WPP_FALLBACK = WPP_JOGOS["township"]   # padrão fora de página de jogo
YT = "https://www.youtube.com/@eduhackspt"
FB = "https://www.facebook.com/tonwshiphack/"

SVG_WPP = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.75-.86-2.02-.96'
           '-.27-.1-.47-.15-.67.15-.2.3-.77.96-.94 1.16-.17.2-.35.22-.64.07-.3-.15-1.26-.46-2.4-1.48'
           '-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.61.14-.14.3-.35.45-.52.15-.17.2-.3.3-.5'
           '.1-.2.05-.37-.02-.52-.07-.15-.67-1.6-.92-2.19-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07'
           '-.79.37-.27.3-1.04 1.01-1.04 2.47s1.06 2.86 1.21 3.06c.15.2 2.08 3.18 5.04 4.46.7.3 1.25.48'
           '1.68.62.71.22 1.35.19 1.86.12.57-.09 1.75-.71 2-1.4.24-.69.24-1.28.17-1.4-.07-.12-.27-.2'
           '-.57-.35zM12.04 21.5h-.01a9.4 9.4 0 0 1-4.78-1.3l-.34-.2-3.55.93.95-3.46-.22-.36a9.36 9.36 0 0'
           '1-1.44-5.01c0-5.17 4.22-9.38 9.4-9.38 2.51 0 4.87.98 6.64 2.75a9.3 9.3 0 0 1 2.75 6.64c0 5.17'
           '-4.22 9.39-9.4 9.39zM20.52 3.49A11.78 11.78 0 0 0 12.04 0C5.46 0 .1 5.35.1 11.93c0 2.1.55 4.15'
           '1.6 5.96L0 24l6.26-1.64a11.9 11.9 0 0 0 5.78 1.47h.01c6.58 0 11.94-5.35 11.94-11.93 0-3.19'
           '-1.24-6.19-3.47-8.41z"/></svg>')


SPRITE = ('<svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true">'
          '<symbol id="i-wpp" viewBox="0 0 24 24">' + SVG_WPP[SVG_WPP.index('>')+1:-6] + '</symbol>'
          '</svg>')

USE_WPP = '<svg aria-hidden="true"><use href="#i-wpp"></use></svg>'

SVG_YT = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23.5 6.2a3 3 0 0 0-2.12-2.13C19.5 3.56 12 3.56'
          ' 12 3.56s-7.5 0-9.38.51A3 3 0 0 0 .5 6.2C0 8.08 0 12 0 12s0 3.92.5 5.8a3 3 0 0 0 2.12 2.13c1.88.51'
          ' 9.38.51 9.38.51s7.5 0 9.38-.51a3 3 0 0 0 2.12-2.13C24 15.92 24 12 24 12s0-3.92-.5-5.8zM9.55 15.57'
          'V8.43L15.82 12l-6.27 3.57z"/></svg>')

SVG_FB = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07'
          'C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.05V9.41c0-3.02 1.79-4.69 4.53-4.69 1.31 0 2.68.24'
          ' 2.68.24v2.97h-1.5c-1.5 0-1.96.93-1.96 1.89v2.25h3.33l-.53 3.49h-2.8V24C19.61 23.1 24 18.1 24 12.07z"/></svg>')


def link_wpp(jogo=None):
    """URL de atendimento do jogo (ou o padrão, se a página não é de um jogo só)."""
    return WPP_JOGOS.get(jogo, WPP_FALLBACK)


def wpp(msg="", jogo=None):
    """Gera um <a> de WhatsApp: href do jogo + mensagem pronta no data-msg."""
    return link_wpp(jogo), msg


def head(titulo, descricao, slug, extra_jsonld="", og_tipo="website"):
    url = DOMINIO + "/" + slug if slug else DOMINIO + "/"
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{descricao}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="author" content="Edu Hacks">
<meta name="theme-color" content="#0A0A0A">

<meta property="og:type" content="{og_tipo}">
<meta property="og:site_name" content="Edu Hacks">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{descricao}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMINIO}/img/capa-edu-hacks.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{titulo}">
<meta name="twitter:description" content="{descricao}">
<meta name="twitter:image" content="{DOMINIO}/img/capa-edu-hacks.jpg">

<link rel="icon" href="img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Oswald:wght@400;500;600&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/estilo.css">
{extra_jsonld}
</head>
<body>
''' + SPRITE + '\n'


def topbar(ativo="", jogo=None):
    def a(href, texto, chave):
        cur = ' aria-current="page"' if chave == ativo else ''
        return f'<a href="{href}"{cur}>{texto}</a>'
    href, msg = wpp("Olá! Vim pelo site e quero saber dos pacotes.", jogo)
    return f'''<header class="topbar">
  <div class="wrap topbar-in">
    <a class="logo" href="index.html">EDU <b>HACKS</b></a>
    <button class="burger" type="button" aria-label="Abrir menu" aria-expanded="false" aria-controls="menu-principal">☰</button>
    <nav class="nav" id="menu-principal" aria-label="Menu principal">
      {a("index.html","Início","home")}
      {a("township-hack.html","Township","township")}
      {a("royal-match.html","Royal Match","royal")}
      {a("gardenscapes.html","Gardenscapes","garden")}
      {a("homescapes.html","Homescapes","home-s")}
      {a("noticias.html","Notícias","noticias")}
      <a class="btn btn-wpp" href="{href}" data-msg="{msg}" target="_blank" rel="noopener">{SVG_WPP} WhatsApp</a>
    </nav>
  </div>
</header>
'''


def provas():
    return '''<section class="provas" aria-label="Números do Edu Hacks">
  <div class="wrap provas-in">
    <div><div class="n">13 anos</div><div class="r">Vendendo online desde 2013</div></div>
    <div><div class="n">+50 mil</div><div class="r">Clientes atendidos</div></div>
    <div><div class="n">Mesmo dia</div><div class="r">Entrega na sua conta</div></div>
    <div><div class="n">R$ 40</div><div class="r">Pacote mais barato</div></div>
  </div>
</section>
'''


def passos(jogo="Township", recurso="notas"):
    return f'''<section class="sec sec-alt" id="como-funciona">
  <div class="wrap">
    <div class="center" style="margin-bottom:38px">
      <span class="olho">Simples assim</span>
      <h2>Como funciona</h2>
      <p class="lead">Três passos. Em geral tudo se resolve em poucos minutos de conversa.</p>
    </div>
    <div class="passos rev">
      <div class="passo">
        <h3>Escolha o pacote</h3>
        <p>Veja a lista aqui no site e decida a quantidade de {recurso} que você quer no {jogo}.</p>
      </div>
      <div class="passo">
        <h3>Me chame no WhatsApp</h3>
        <p>Você manda o número do pacote, eu confirmo e te passo o Pix. Falo pessoalmente com cada cliente.</p>
      </div>
      <div class="passo">
        <h3>Receba na sua conta</h3>
        <p>Pix confirmado, eu adiciono na sua conta. Você abre o jogo e já está lá.</p>
      </div>
    </div>
  </div>
</section>
'''


def depoimentos(jogo=None):
    cards = "\n".join(
        f'      <figure class="dep" data-vazio="depoimento {i}">'
        f'<img src="img/depoimento-{i}.jpg" alt="Depoimento de cliente do Edu Hacks número {i}" loading="lazy" width="320" height="569">'
        f'</figure>'
        for i in range(1, 11)
    )
    href, msg = wpp("Olá! Vi os depoimentos no site e quero comprar um pacote.", jogo)
    return f'''<section class="sec" id="depoimentos">
  <div class="wrap">
    <div class="center" style="margin-bottom:34px">
      <span class="olho">Quem já comprou</span>
      <h2>+50 mil clientes atendidos</h2>
      <p class="lead">Prints reais de conversas de clientes, sem edição.</p>
    </div>
    <div class="deps rev">
{cards}
    </div>
    <p class="center" style="margin-top:30px">
      <a class="btn btn-wpp btn-g" href="{href}" data-msg="{msg}" target="_blank" rel="noopener">{SVG_WPP} Quero ser o próximo</a>
    </p>
  </div>
</section>
'''


def cta_final(titulo, texto, msg, jogo=None):
    href, m = wpp(msg, jogo)
    return f'''<section class="sec">
  <div class="wrap">
    <div class="cta-final rev">
      <h2>{titulo}</h2>
      <p>{texto}</p>
      <p style="margin:24px 0 0">
        <a class="btn btn-wpp btn-g" href="{href}" data-msg="{m}" target="_blank" rel="noopener">{SVG_WPP} Falar no WhatsApp agora</a>
      </p>
      <p class="micro" style="margin-top:14px">Atendimento direto comigo, sem robô. Pagamento por Pix.</p>
    </div>
  </div>
</section>
'''


def redes():
    return f'''<section class="sec sec-alt" id="redes">
  <div class="wrap center">
    <span class="olho">Me acompanhe</span>
    <h2 style="margin-bottom:22px">Redes do Edu Hacks</h2>
    <div class="redes rev">
      <a class="rede" href="{YT}" target="_blank" rel="noopener">{SVG_YT} Canal no YouTube</a>
      <a class="rede" href="{FB}" target="_blank" rel="noopener">{SVG_FB} Página no Facebook</a>
    </div>
  </div>
</section>
'''


def rodape(jogo=None):
    href, msg = wpp("Olá! Vim pelo site.", jogo)
    return f'''<footer>
  <div class="wrap">
    <div class="rodape-grid">
      <div>
        <a class="logo" href="index.html" style="font-size:24px">EDU <b>HACKS</b></a>
        <p style="margin-top:12px;max-width:34ch">Notas, moedas, diamantes e níveis para os maiores jogos mobile. Vendendo online desde 2013, com atendimento pessoal no WhatsApp.</p>
      </div>
      <div>
        <h4>Jogos</h4>
        <ul>
          <li><a href="township-hack.html">Township</a></li>
          <li><a href="royal-match.html">Royal Match</a></li>
          <li><a href="gardenscapes.html">Gardenscapes</a></li>
          <li><a href="homescapes.html">Homescapes</a></li>
        </ul>
      </div>
      <div>
        <h4>Site</h4>
        <ul>
          <li><a href="index.html">Início</a></li>
          <li><a href="noticias.html">Notícias</a></li>
          <li><a href="privacidade.html">Política de Privacidade</a></li>
          <li><a href="termos.html">Termos de Uso</a></li>
          <li><a href="{href}" data-msg="{msg}" target="_blank" rel="noopener">Contato</a></li>
        </ul>
      </div>
    </div>
    <div class="disc">
      <p>© 2026 Edu Hacks — Todos os direitos reservados.</p>
      <p>O Edu Hacks é um serviço independente e <strong>não tem qualquer vínculo, parceria ou afiliação</strong> com a Playrix, a Dream Games ou com qualquer outra desenvolvedora dos jogos citados. Township, Gardenscapes, Homescapes e Royal Match são marcas de seus respectivos proprietários, usadas aqui apenas para identificar o jogo a que cada pacote se refere.</p>
    </div>
  </div>
</footer>
'''


def fim(jogo=None):
    href, msg = wpp("Olá! Quero comprar um pacote.", jogo)
    return f'''<a class="flutua" href="{href}" data-msg="{msg}" target="_blank" rel="noopener">{SVG_WPP} Falar no WhatsApp</a>
<script src="assets/app.js"></script>
</body>
</html>
'''
