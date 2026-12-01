# -*- coding: utf-8 -*-
"""Motor de notícias do site Edu Hacks.

TUDO que muda está em noticias.json. Este arquivo só sabe montar o HTML.
Para publicar uma notícia nova: adicione um registro no JSON e rode
    python3 gerar_noticias.py
que ele reconstrói o hub, os índices por jogo, as páginas de post e o sitemap.
"""
import sys
sys.path.insert(0, '/home/claude/gen')
from base import (head, topbar, rodape, fim, wpp, link_wpp, USE_WPP, DOMINIO, WPP_FALLBACK)

JOGOS = {
 "township": dict(chave="township", nome="Township", cor="var(--t-township)", hex="#7ED321", emoji="🚜",
                  pagina="township-hack.html", recurso="notas e moedas",
                  indice="noticias-township.html",
                  desc="Atualizações, eventos, dicas de evolução, farm e layout do Township."),
 "royal-match": dict(chave="royal-match", nome="Royal Match", cor="var(--t-royal)", hex="#6C7BFF", emoji="👑",
                     pagina="royal-match.html", recurso="moedas",
                     indice="noticias-royal-match.html",
                     desc="Atualizações, novos níveis e eventos do Royal Match."),
 "gardenscapes": dict(chave="gardenscapes", nome="Gardenscapes", cor="var(--t-garden)", hex="#2FC48D", emoji="🌻",
                      pagina="gardenscapes.html", recurso="moedas e estrelas",
                      indice="noticias-gardenscapes.html",
                      desc="Atualizações, expedições e coleções do Gardenscapes."),
 "homescapes": dict(chave="homescapes", nome="Homescapes", cor="var(--t-home)", hex="#FF9A3C", emoji="🛋️",
                    pagina="homescapes.html", recurso="moedas e estrelas",
                    indice="noticias-homescapes.html",
                    desc="Atualizações, eventos e histórias do Homescapes."),
}

MESES = ["jan","fev","mar","abr","mai","jun","jul","ago","set","out","nov","dez"]


def data_br(iso):
    a, m, d = iso.split("-")
    return f"{int(d)} de {MESES[int(m)-1]}. de {a}"


def capa(post, jogo, alta=False):
    """Capa da notícia: imagem própria do Eduardo se existir, senão uma arte gerada."""
    if post.get("imagem"):
        return (f'<img src="img/noticias/{post["imagem"]}" alt="{post["titulo"]}" '
                f'loading="lazy" width="{"1200" if alta else "640"}" height="{"630" if alta else "360"}">')
    ic = post.get("icone") or jogo["emoji"]
    h = jogo["hex"]
    uid = post['slug'][:8].replace('-', '')
    # composição centralizada: continua legível mesmo quando o card corta as laterais
    return f'''<svg class="capa-arte" viewBox="0 0 640 360" role="img" aria-label="{post['titulo']}" preserveAspectRatio="xMidYMid slice">
  <defs>
    <linearGradient id="g{uid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{h}" stop-opacity=".5"/>
      <stop offset="65%" stop-color="#0A0A0A" stop-opacity=".96"/>
    </linearGradient>
  </defs>
  <rect width="640" height="360" fill="#111113"/>
  <rect width="640" height="360" fill="url(#g{uid})"/>
  <circle cx="320" cy="150" r="118" fill="{h}" opacity=".12"/>
  <circle cx="320" cy="150" r="74" fill="#0A0A0A" opacity=".35"/>
  <text x="320" y="186" font-size="92" text-anchor="middle">{ic}</text>
  <text x="320" y="268" font-family="Oswald,sans-serif" font-size="27" fill="#D4AF37"
        letter-spacing="4" text-anchor="middle">{jogo['nome'].upper()}</text>
  <text x="320" y="304" font-family="Oswald,sans-serif" font-size="19" fill="#eaeae6"
        letter-spacing="2" text-anchor="middle" opacity=".8">{post.get('etiqueta','NOTÍCIA')}</text>
</svg>'''


def bloco_cta(jogo, titulo=None, texto=None):
    """Chamada de venda — entra em 100% das notícias, sem exceção."""
    msg = (f"Olá! Vi a notícia no site e quero um pacote de {jogo['recurso']} do {jogo['nome']}.")
    t = titulo or f"Quer entrar nesse evento com tudo em mãos?"
    tx = texto or (f"Evento bom é evento que você consegue terminar. Trabalho com pacotes de "
                   f"{jogo['recurso']} do {jogo['nome']} a partir de <strong>R$ 40</strong>, "
                   f"entregues direto na sua conta no mesmo dia — até 100x mais barato que comprar "
                   f"dentro do jogo e sem risco de ban.")
    return f'''  <aside class="cta-post" style="--cor:{jogo['cor']}">
    <h3>{t}</h3>
    <p>{tx}</p>
    <p class="cta-post-btns">
      <a class="btn btn-wpp" href="{link_wpp(jogo['chave'])}" data-msg="{msg}" target="_blank" rel="noopener">{USE_WPP} Falar no WhatsApp</a>
      <a class="btn btn-linha" href="{jogo['pagina']}">Ver a lista de pacotes</a>
    </p>
  </aside>'''


def pagina_post(post, anterior=None, proximo=None):
    j = JOGOS[post["jogo"]]
    corpo = post["corpo"]
    # a CTA entra no meio do texto (depois do 2º <h3>) e sempre no fim
    marcas = corpo.split("<h3>")
    if len(marcas) > 3:
        corpo = "<h3>".join(marcas[:3]) + bloco_cta(j) + "\n<h3>" + "<h3>".join(marcas[3:])
    corpo += "\n" + bloco_cta(j, "Escolheu? É rápido.",
        f"Me chame no WhatsApp com o pacote que você quer de {j['nome']}. Pix confirmado, "
        f"eu adiciono na sua conta e você volta pro jogo — normalmente em poucos minutos.")

    nav = []
    if proximo:
        nav.append(f'<a class="vizinho" href="post-{proximo["slug"]}.html"><span>&larr; Mais recente</span>{proximo["titulo"]}</a>')
    if anterior:
        nav.append(f'<a class="vizinho dir" href="post-{anterior["slug"]}.html"><span>Mais antiga &rarr;</span>{anterior["titulo"]}</a>')

    import json as _j
    art = {"@context":"https://schema.org","@type":"NewsArticle",
           "headline": post["titulo"][:110],
           "datePublished": post["data"], "dateModified": post.get("atualizado", post["data"]),
           "inLanguage":"pt-BR",
           "description": post["resumo"][:300],
           "author":{"@type":"Person","name":"Eduardo — Edu Hacks"},
           "publisher":{"@type":"Organization","name":"Edu Hacks","url":DOMINIO+"/"},
           "mainEntityOfPage":{"@type":"WebPage","@id":f"{DOMINIO}/post-{post['slug']}.html"},
           "about":{"@type":"VideoGame","name":j["nome"]}}
    trilha = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Início","item":DOMINIO+"/"},
        {"@type":"ListItem","position":2,"name":"Notícias","item":DOMINIO+"/noticias.html"},
        {"@type":"ListItem","position":3,"name":j["nome"],"item":f"{DOMINIO}/{j['indice']}"},
        {"@type":"ListItem","position":4,"name":post["titulo"],"item":f"{DOMINIO}/post-{post['slug']}.html"}]}
    jl = "\n".join('<script type="application/ld+json">' + _j.dumps(d, ensure_ascii=False, separators=(',',':')) + '</script>'
                   for d in (art, trilha))

    h = head(post["titulo"] + " | Edu Hacks", post["resumo"][:158],
             f"post-{post['slug']}.html", jl, og_tipo="article")
    h += topbar("noticias", post["jogo"])
    h += f'''<article class="sec artigo">
  <div class="wrap" style="max-width:820px">
    <p class="migalha"><a href="noticias.html">Notícias</a> <span>›</span> <a href="{j['indice']}">{j['nome']}</a></p>
    <span class="olho" style="color:{j['cor']};border-color:{j['cor']}">{j['emoji']} {post.get('etiqueta','Notícia')}</span>
    <h1>{post['titulo']}</h1>
    <p class="meta-post"><time datetime="{post['data']}">{data_br(post['data'])}</time> · {j['nome']}</p>
    <figure class="capa-post">{capa(post, j, alta=True)}</figure>
    <p class="chamada">{post['resumo']}</p>
{corpo}
    <p class="fonte">{post.get('fonte','')}</p>
    <div class="vizinhos">{''.join(nav)}</div>
    <p style="margin-top:26px"><a href="{j['indice']}">&larr; Ver todas as notícias de {j['nome']}</a></p>
  </div>
</article>
'''
    h += rodape(post["jogo"]) + fim(post["jogo"])
    return h


def cartao(post):
    j = JOGOS[post["jogo"]]
    return f'''      <article class="post-card" style="--cor:{j['cor']}">
        <a class="post-capa" href="post-{post['slug']}.html" aria-hidden="true" tabindex="-1">{capa(post, j)}</a>
        <div class="post-texto">
          <p class="post-meta"><span class="etiq">{post.get('etiqueta','Notícia')}</span>
            <time datetime="{post['data']}">{data_br(post['data'])}</time></p>
          <h3><a href="post-{post['slug']}.html">{post['titulo']}</a></h3>
          <p class="post-resumo">{post['resumo']}</p>
          <a class="ler-mais" href="post-{post['slug']}.html">Ler mais</a>
        </div>
      </article>'''


def pagina_indice(chave, posts):
    j = JOGOS[chave]
    meus = [p for p in posts if p["jogo"] == chave]
    import json as _j
    lista = {"@context":"https://schema.org","@type":"ItemList","name":f"Notícias de {j['nome']}",
             "itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{DOMINIO}/post-{p['slug']}.html",
                                 "name":p["titulo"]} for i,p in enumerate(meus[:20])]}
    jl = '<script type="application/ld+json">' + _j.dumps(lista, ensure_ascii=False, separators=(',',':')) + '</script>'

    cartoes = "\n".join(cartao(p) for p in meus) if meus else (
        '      <p class="lead center">Ainda não tem notícia publicada deste jogo. '
        'Volte em breve — eu acompanho as atualizações todo dia.</p>')

    h = head(f"Notícias de {j['nome']} — atualizações, eventos e dicas | Edu Hacks",
             f"Todas as atualizações e eventos de {j['nome']}, explicados em português e no dia em que saem. {j['desc']}",
             j["indice"], jl)
    h += topbar("noticias", chave)
    h += f'''<section class="sec">
  <div class="wrap">
    <p class="migalha"><a href="noticias.html">Notícias</a> <span>›</span> {j['nome']}</p>
    <div class="center" style="margin-bottom:30px">
      <span class="olho" style="color:{j['cor']};border-color:{j['cor']}">{j['emoji']} {j['nome']}</span>
      <h1>Notícias de {j['nome']}</h1>
      <p class="lead">{j['desc']} Da mais recente para a mais antiga.</p>
    </div>
    <nav class="abas-jogos" aria-label="Escolher jogo">
{abas(chave)}
    </nav>
    <div class="post-lista rev">
{cartoes}
    </div>
  </div>
</section>
'''
    h += bloco_cta_secao(j)
    h += rodape(chave) + fim(chave)
    return h


def abas(ativo=""):
    out = []
    for k, j in JOGOS.items():
        cls = "aba ativa" if k == ativo else "aba"
        out.append(f'      <a class="{cls}" href="{j["indice"]}" style="--cor:{j["cor"]}">'
                   f'<span aria-hidden="true">{j["emoji"]}</span> {j["nome"]}</a>')
    return "\n".join(out)


def bloco_cta_secao(j):
    msg = f"Olá! Quero um pacote de {j['recurso']} do {j['nome']}."
    return f'''<section class="sec sec-alt">
  <div class="wrap">
    <div class="cta-final rev">
      <h2>Acompanhar o evento é bom. Terminar o evento é melhor.</h2>
      <p>Pacotes de {j['recurso']} do {j['nome']} a partir de R$ 40, na sua conta no mesmo dia.</p>
      <p style="margin:24px 0 0">
        <a class="btn btn-wpp btn-g" href="{link_wpp(j['chave'])}" data-msg="{msg}" target="_blank" rel="noopener">{USE_WPP} Falar no WhatsApp</a>
        <a class="btn btn-linha btn-g" href="{j['pagina']}">Ver pacotes de {j['nome']}</a>
      </p>
    </div>
  </div>
</section>
'''


def pagina_hub(posts):
    cards = []
    for k, j in JOGOS.items():
        meus = [p for p in posts if p["jogo"] == k]
        ultimo = meus[0] if meus else None
        linha = (f'<span class="hub-ultima">Última: {ultimo["titulo"]}</span>'
                 if ultimo else '<span class="hub-ultima">Em breve</span>')
        qtd = f'{len(meus)} notícia' + ('s' if len(meus) != 1 else '')
        cards.append(f'''      <a class="jogo" href="{j['indice']}" style="--cor:{j['cor']}">
        <span class="jogo-top">
          <span class="jogo-ic" aria-hidden="true">{j['emoji']}</span>
          <h3>{j['nome']}</h3>
          <span class="de">{qtd}</span>
        </span>
        <p class="o-que">{j['desc']}</p>
        {linha}
        <span class="acao">Ver notícias</span>
      </a>''')

    recentes = "\n".join(cartao(p) for p in posts[:4])
    h = head("Notícias dos jogos — Township, Royal Match, Gardenscapes e Homescapes | Edu Hacks",
             "Toda atualização de Township, Royal Match, Gardenscapes e Homescapes explicada em português, no dia em que sai. Mais dicas semanais de Township.",
             "noticias.html")
    h += topbar("noticias")
    h += f'''<section class="sec">
  <div class="wrap">
    <div class="center" style="margin-bottom:34px">
      <span class="olho">Atualizado todo dia</span>
      <h1>Notícias dos jogos</h1>
      <p class="lead">Toda vez que sai atualização, evento ou temporada nova, eu explico aqui em português — sem precisar caçar em site gringo. Escolha o seu jogo.</p>
    </div>
    <div class="jogos rev">
{chr(10).join(cards)}
    </div>
  </div>
</section>

<section class="sec sec-alt">
  <div class="wrap">
    <div class="center" style="margin-bottom:28px">
      <span class="olho">Últimas de todos os jogos</span>
      <h2>Saiu agora</h2>
    </div>
    <div class="post-lista rev">
{recentes}
    </div>
  </div>
</section>
'''
    h += rodape() + fim()
    return h
