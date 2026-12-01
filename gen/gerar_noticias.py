# -*- coding: utf-8 -*-
"""Reconstrói TODA a área de notícias a partir de noticias.json.

    python3 gerar_noticias.py

Gera: noticias.html, noticias-<jogo>.html, post-<slug>.html e sitemap.xml
"""
import io, json, os, sys, glob
sys.path.insert(0, '/home/claude/gen')
from noticias_base import JOGOS, pagina_hub, pagina_indice, pagina_post

SITE = '/home/claude/site'
DOM = "https://edupacotes.com.br"

posts = json.load(io.open(os.path.join(SITE, 'noticias.json'), encoding='utf-8'))
posts.sort(key=lambda p: (p['data'], p['slug']), reverse=True)

# limpa posts antigos que saíram do JSON
slugs = {p['slug'] for p in posts}
for velho in glob.glob(os.path.join(SITE, 'post-*.html')):
    if os.path.basename(velho)[5:-5] not in slugs:
        os.remove(velho); print('removido (não está mais no JSON):', os.path.basename(velho))

# hub + índices
io.open(os.path.join(SITE, 'noticias.html'), 'w', encoding='utf-8').write(pagina_hub(posts))
for chave, j in JOGOS.items():
    io.open(os.path.join(SITE, j['indice']), 'w', encoding='utf-8').write(pagina_indice(chave, posts))

# páginas de post, com navegação entre vizinhos do mesmo jogo
for chave in JOGOS:
    meus = [p for p in posts if p['jogo'] == chave]
    for i, p in enumerate(meus):
        prox = meus[i-1] if i > 0 else None          # mais recente
        ant = meus[i+1] if i+1 < len(meus) else None  # mais antiga
        io.open(os.path.join(SITE, f"post-{p['slug']}.html"), 'w', encoding='utf-8').write(
            pagina_post(p, anterior=ant, proximo=prox))

# sitemap
fixas = [("", "1.0", "weekly"), ("township-hack.html", "0.9", "weekly"),
         ("township-notas.html", "0.85", "monthly"),
         ("township-dinheiro-infinito.html", "0.85", "monthly"),
         ("royal-match.html", "0.8", "monthly"), ("gardenscapes.html", "0.8", "monthly"),
         ("homescapes.html", "0.8", "monthly"), ("noticias.html", "0.8", "daily"),
         ("privacidade.html", "0.2", "yearly"), ("termos.html", "0.2", "yearly")]
hoje = max([p['data'] for p in posts] + ["2026-11-30"])
u = ['<?xml version="1.0" encoding="UTF-8"?>',
     '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for caminho, pri, freq in fixas:
    u.append(f'  <url><loc>{DOM}/{caminho}</loc><lastmod>{hoje}</lastmod>'
             f'<changefreq>{freq}</changefreq><priority>{pri}</priority></url>')
for j in JOGOS.values():
    ult = max([p['data'] for p in posts if p['jogo'] == [k for k,v in JOGOS.items() if v is j][0]] or [hoje])
    u.append(f'  <url><loc>{DOM}/{j["indice"]}</loc><lastmod>{ult}</lastmod>'
             f'<changefreq>daily</changefreq><priority>0.7</priority></url>')
for p in posts:
    u.append(f'  <url><loc>{DOM}/post-{p["slug"]}.html</loc><lastmod>'
             f'{p.get("atualizado", p["data"])}</lastmod><changefreq>monthly</changefreq>'
             f'<priority>0.6</priority></url>')
u.append('</urlset>')
io.open(os.path.join(SITE, 'sitemap.xml'), 'w', encoding='utf-8').write("\n".join(u) + "\n")

print(f"{len(posts)} notícias | {len(JOGOS)} índices | hub + sitemap reconstruídos")
for chave, j in JOGOS.items():
    print(f"  {j['nome']:14} {len([p for p in posts if p['jogo']==chave])} post(s)")
